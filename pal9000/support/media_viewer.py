"""Inline media viewer and metadata panel used by media galleries."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
import queue
import threading

import customtkinter as ctk
import tkinter as tk
from PIL import Image, ImageOps, ImageTk

from pal9000.support.core import (
    BACKGROUND, BORDER, BLUE, BLUE_HOVER, FONT_BODY, FONT_SIZES, MUTED,
    SPACE_1, SPACE_2, SPACE_3, SPACE_4, SURFACE, TEXT, theme_color,
)


def fit_image_size(source_size: tuple[int, int], area_size: tuple[int, int], *, allow_upscale=False) -> tuple[int, int]:
    """Return centered contain dimensions, preserving ratio without cropping."""
    source_width, source_height = source_size
    area_width, area_height = area_size
    if min(source_width, source_height, area_width, area_height) <= 0:
        return (0, 0)
    scale = min(area_width / source_width, area_height / source_height)
    if not allow_upscale:
        scale = min(1.0, scale)
    return max(1, round(source_width * scale)), max(1, round(source_height * scale))


def _file_metadata(path: Path, record: dict, fleet: list[dict]) -> list[tuple[str, str, str]]:
    """Extract local metadata; failures for one field do not hide other fields."""
    groups: list[tuple[str, str, str]] = []
    try:
        stat = path.stat()
        size = f"{stat.st_size / (1024 * 1024):.2f} MB" if stat.st_size >= 1024 * 1024 else f"{stat.st_size / 1024:.1f} KB"
        created = datetime.fromtimestamp(stat.st_ctime).strftime("%Y-%m-%d %H:%M")
        modified = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M")
    except OSError:
        stat, size, created, modified = None, "Not available", "Not available", "Not available"
    basic = [("File", path.name), ("Path", str(path)), ("Format", path.suffix.lstrip(".").upper()),
             ("Size", size), ("Created", created), ("Modified", modified)]
    properties = []
    camera = []
    if record.get("kind") == "Images":
        try:
            with Image.open(path) as image:
                width, height = image.size
                properties.extend((("Resolution", f"{width} × {height} px"),
                                   ("Aspect ratio", f"{width / height:.3f}:1")))
                exif = image.getexif()
                try: exif = exif.get_ifd(34665) | dict(exif)
                except Exception: pass
                tags = {"Date taken": 36867, "Camera make": 271, "Camera model": 272,
                        "Lens": 42036, "Exposure": 33434, "Aperture": 33437,
                        "ISO": 34855, "Focal length": 37386}
                for label, tag in tags.items():
                    value = exif.get(tag)
                    if value is not None:
                        if label == "Exposure": value = f"{value} s" if float(value) >= 1 else f"1/{round(1/float(value))} s"
                        elif label == "Aperture": value = f"f/{float(value):g}"
                        elif label == "Focal length": value = f"{float(value):g} mm"
                        camera.append((label, str(value)))
        except Exception:
            properties.append(("Resolution", "Not available"))
    else:
        try:
            import av
            with av.open(str(path)) as container:
                video = next((stream for stream in container.streams if stream.type == "video"), None)
                audio = next((stream for stream in container.streams if stream.type == "audio"), None)
                duration = float(container.duration / av.time_base) if container.duration else 0
                if video:
                    width, height = video.codec_context.width, video.codec_context.height
                    properties.extend((("Resolution", f"{width} × {height} px"),
                                       ("Aspect ratio", f"{width / height:.3f}:1" if height else "Not available"),
                                       ("Frame rate", f"{float(video.average_rate):.2f} FPS" if video.average_rate else "Not available"),
                                       ("Video codec", video.codec_context.name or "Not available")))
                properties.append(("Duration", f"{int(duration // 60)}:{int(duration % 60):02d}" if duration else "Not available"))
                if container.bit_rate: properties.append(("Bitrate", f"{container.bit_rate / 1000:.0f} kb/s"))
                if audio:
                    properties.extend((("Audio codec", audio.codec_context.name or "Not available"),
                                       ("Sample rate", f"{audio.codec_context.sample_rate} Hz" if audio.codec_context.sample_rate else "Not available"),
                                       ("Channels", str(audio.codec_context.channels or "Not available"))))
        except Exception:
            properties.append(("Video properties", "Metadata unavailable (PyAV could not read this file)"))
    rocket = next((item for item in fleet if item.get("id") == record.get("rocket_id")), None)
    flight = next((item for item in (rocket or {}).get("flights", []) if item.get("id") == record.get("flight_id")), None)
    groups.extend((("File information", basic), ("Media properties", properties)))
    if camera: groups.append(("Camera information", camera))
    if rocket or flight:
        association = []
        if rocket: association.append(("Rocket", rocket.get("name", "")))
        if flight:
            association.append(("Flight", flight.get("name", "")))
            if flight.get("created_at"): association.append(("Flight date", flight["created_at"][:10]))
        association.append(("Media category", record.get("kind", "")))
        groups.append(("Rocket and flight", association))
    return [(title, label, value) for title, entries in groups for label, value in entries if value]


class MediaViewer(ctk.CTkFrame):
    """Inline viewer with synchronized navigation, video playback and metadata."""

    def __init__(self, master, records, resolve_file, fleet_provider, on_select=None):
        super().__init__(master, fg_color=BACKGROUND, corner_radius=8)
        self.configure(height=640)
        self.grid_propagate(False)
        self.records = list(records)
        self.resolve_file = resolve_file
        self.fleet_provider = fleet_provider
        self.on_select = on_select
        self.index = 0
        self._photo = None
        self._image_item = None
        self._message_item = None
        self._source_image = None
        self._image_generation = 0
        self._resize_job = None
        self._last_render_size = (0, 0)
        self._metadata_cache = {}
        self._video_thread = None
        self._video_stop = threading.Event()
        self._playback_generation = 0
        self._frames = queue.Queue(maxsize=2)
        self._playing = threading.Event()
        self._metadata_thread = None
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(1, minsize=440, weight=1)
        self.top = ctk.CTkFrame(self, fg_color="transparent")
        self.top.grid(row=0, column=0, sticky="ew", padx=SPACE_2, pady=SPACE_2)
        self.top.grid_columnconfigure(0, weight=1)
        self.name = ctk.CTkLabel(self.top, text="", text_color=TEXT, anchor="w", font=(FONT_BODY, FONT_SIZES["body"]))
        self.name.grid(row=0, column=0, sticky="ew", padx=SPACE_2)
        ctk.CTkButton(self.top, text="×", width=36, height=36, command=self.close,
                      fg_color=SURFACE, hover_color=BLUE_HOVER).grid(row=0, column=1, padx=4)
        self.media_area = ctk.CTkFrame(self, fg_color=BACKGROUND, corner_radius=0)
        self.media_area.grid(row=1, column=0, sticky="nsew", padx=SPACE_2)
        self.media_area.grid_rowconfigure(0, weight=1)
        self.media_area.grid_columnconfigure(0, weight=1)
        self.canvas = tk.Canvas(
            self.media_area, background=theme_color(BACKGROUND),
            highlightthickness=0, borderwidth=0,
        )
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.canvas.bind("<Configure>", self._schedule_image_render, add="+")
        self.transport = ctk.CTkFrame(self, fg_color="transparent")
        self.transport.grid(row=2, column=0, sticky="ew", padx=SPACE_4, pady=SPACE_2)
        self.transport.grid_columnconfigure(1, weight=1)
        self.play_button = ctk.CTkButton(self.transport, text="Play", width=72, command=self.toggle_playback)
        self.play_button.grid(row=0, column=0, padx=(0, SPACE_2))
        self.position = ctk.CTkSlider(self.transport, from_=0, to=1)
        self.position.bind("<ButtonRelease-1>", lambda _event: self._seek(self.position.get()))
        self.position.grid(row=0, column=1, sticky="ew", padx=SPACE_2)
        self.time_label = ctk.CTkLabel(self.transport, text="", text_color=MUTED, width=100)
        self.time_label.grid(row=0, column=2)
        self.info = ctk.CTkScrollableFrame(self, width=300, fg_color=SURFACE, corner_radius=8)
        self.info.grid_columnconfigure(0, weight=1)
        self.info_open = False
        self._info_title = ctk.CTkLabel(self.info, text="Media information", text_color=TEXT,
                                        font=(FONT_BODY, FONT_SIZES["section_title"], "bold"))
        self._info_title.grid(row=0, column=0, padx=SPACE_3, pady=SPACE_3, sticky="w")
        self._info_close = ctk.CTkButton(self.info, text="×", width=32, height=32, command=self.toggle_info)
        self._info_close.grid(row=0, column=1, padx=SPACE_2, pady=SPACE_2)
        self.bind("<Configure>", self._resize, add="+")
        for widget in (self, self.top, self.name, *self.top.winfo_children(), self.canvas,
                       self.transport, self.play_button,
                       self.position, self.time_label, self._info_close):
            widget.bind("<Left>", lambda _e: self.navigate(-1), add="+")
            widget.bind("<Right>", lambda _e: self.navigate(1), add="+")
            widget.bind("<i>", lambda _e: self.toggle_info(), add="+")
        self.focus_set()
        self.show(0)

    def _stop_video(self):
        self._playback_generation += 1
        self._video_stop.set()
        self._playing.clear()
        if self._video_thread and self._video_thread.is_alive(): self._video_thread.join(timeout=0.15)
        self._video_thread = None

    def show(self, index):
        self._stop_video()
        self.index = index % len(self.records)
        record = self.records[self.index]
        if self.on_select: self.on_select(record)
        path = self.resolve_file(record)
        self.name.configure(text=record.get("file_name", path.name))
        self._photo = None
        self._source_image = None
        if record.get("kind") == "Images":
            self.transport.grid_remove()
            self._show_message("Loading image…")
            self._image_generation += 1
            generation = self._image_generation
            def load_image():
                try:
                    with Image.open(path) as image: source = ImageOps.exif_transpose(image).convert("RGB")
                    self.after(0, lambda: self._image_loaded(generation, source))
                except Exception:
                    try: self.after(0, lambda: self._image_failed(generation))
                    except Exception: pass
            threading.Thread(target=load_image, daemon=True).start()
        else:
            self.transport.grid()
            self.play_button.configure(text="Pause")
            self._show_message("Preparing video…")
            self._start_video(path, 0)
        self._refresh_info(record, path)

    def _render_image(self, image):
        width = self.canvas.winfo_width() - 24
        height = self.canvas.winfo_height() - 24
        if width < 32 or height < 32:
            self.after(80, self._schedule_image_render)
            return
        if (width, height) == self._last_render_size and self._photo is not None:
            return
        self._last_render_size = (width, height)
        preview_size = fit_image_size(image.size, (width, height))
        preview = image if preview_size == image.size else image.resize(preview_size, Image.Resampling.LANCZOS)
        self._show_image(preview)

    def _show_image(self, image):
        self._photo = ImageTk.PhotoImage(image, master=self.canvas)
        center = (self.canvas.winfo_width() // 2, self.canvas.winfo_height() // 2)
        if self._image_item is None:
            self._image_item = self.canvas.create_image(*center, image=self._photo, anchor="center")
        else:
            self.canvas.coords(self._image_item, *center)
            self.canvas.itemconfigure(self._image_item, image=self._photo)
        if self._message_item is not None:
            self.canvas.delete(self._message_item)
            self._message_item = None

    def _show_message(self, message):
        if self._image_item is not None:
            self.canvas.delete(self._image_item)
            self._image_item = None
        self._photo = None
        if self._message_item is None:
            self._message_item = self.canvas.create_text(
                self.canvas.winfo_width() // 2, self.canvas.winfo_height() // 2,
                text=message, fill=theme_color(MUTED), width=max(160, self.canvas.winfo_width() - 32),
                justify="center", font=(FONT_BODY, FONT_SIZES["body"]),
            )
        else:
            self.canvas.itemconfigure(self._message_item, text=message)
            self.canvas.coords(self._message_item, self.canvas.winfo_width() // 2,
                               self.canvas.winfo_height() // 2)

    def _image_loaded(self, generation, image):
        if not self.winfo_exists() or generation != self._image_generation: return
        self._source_image = image
        self._render_image(image)

    def _image_failed(self, generation):
        if self.winfo_exists() and generation == self._image_generation:
            self._show_message("This image is missing or cannot be displayed.")

    def _resize(self, _event=None):
        self._schedule_image_render()

    def _schedule_image_render(self, _event=None):
        if not self.winfo_exists():
            return
        if self._source_image is None:
            if self._message_item is not None:
                self.canvas.coords(self._message_item, self.canvas.winfo_width() // 2,
                                   self.canvas.winfo_height() // 2)
            return
        if self._resize_job is not None:
            try: self.after_cancel(self._resize_job)
            except Exception: pass
        self._resize_job = self.after(80, self._render_current_image)

    def _render_current_image(self):
        self._resize_job = None
        if self._source_image is not None and self.winfo_exists():
            self._render_image(self._source_image)

    def navigate(self, step):
        if self.records: self.show(self.index + step)

    def close(self):
        self.destroy()

    def destroy(self):
        try: self._stop_video()
        except Exception: pass
        super().destroy()

    def toggle_info(self):
        self.info_open = not self.info_open
        if self.info_open:
            self.info.place(relx=1, x=-8, rely=0.12, relheight=0.78, anchor="ne", width=300)
            self.info.lift()
        else:
            self.info.place_forget()

    def _refresh_info(self, record, path):
        try: modified_ns = path.stat().st_mtime_ns
        except OSError: modified_ns = None
        key = (str(path), modified_ns)
        for child in self.info.winfo_children():
            if child not in (self._info_title, self._info_close): child.destroy()
        if key in self._metadata_cache:
            self._render_info(self._metadata_cache[key]); return
        self._render_info([("Metadata", "Status", "Loading…")])
        def work():
            try: details = _file_metadata(path, record, self.fleet_provider())
            except Exception: details = [("Metadata", "Status", "Not available")]
            try: self.after(0, lambda: self._metadata_done(key, details))
            except Exception: pass
        self._metadata_thread = threading.Thread(target=work, daemon=True); self._metadata_thread.start()

    def _metadata_done(self, key, details):
        if not self.winfo_exists(): return
        self._metadata_cache[key] = details
        self._render_info(details)

    def _render_info(self, details):
        row = 1; last = None
        for group, label, value in details:
            if group != last:
                ctk.CTkLabel(self.info, text=group, text_color=TEXT, font=(FONT_BODY, FONT_SIZES["body"], "bold")).grid(row=row, column=0, columnspan=2, padx=SPACE_3, pady=(SPACE_3, SPACE_1), sticky="w"); row += 1; last = group
            ctk.CTkLabel(self.info, text=label, text_color=MUTED, anchor="w").grid(row=row, column=0, columnspan=2, padx=SPACE_3, pady=(SPACE_1, 0), sticky="ew"); row += 1
            ctk.CTkLabel(self.info, text=value, text_color=TEXT, anchor="w", justify="left", wraplength=260).grid(row=row, column=0, columnspan=2, padx=SPACE_3, pady=(0, SPACE_2), sticky="ew"); row += 1

    def _start_video(self, path, seek):
        self._playback_generation += 1
        generation = self._playback_generation
        self._video_stop = threading.Event()
        stop_event = self._video_stop
        self._playing.set()
        while not self._frames.empty():
            try: self._frames.get_nowait()
            except queue.Empty: break
        def worker():
            try:
                import av
                with av.open(str(path)) as container:
                    stream = next(s for s in container.streams if s.type == "video")
                    duration = float(container.duration / av.time_base) if container.duration else 0
                    if seek and stream.time_base: container.seek(int(seek / float(stream.time_base)), stream=stream, backward=True)
                    self.after(0, lambda: self._set_duration(duration, generation))
                    for frame in container.decode(stream):
                        while not self._playing.wait(0.05) and not stop_event.is_set(): pass
                        if stop_event.is_set(): break
                        image = frame.to_image().convert("RGB")
                        try: self._frames.put((image, float(frame.time or 0)), timeout=0.2)
                        except queue.Full: pass
            except Exception:
                try: self.after(0, lambda: self._video_failed(generation))
                except Exception: pass
        self._video_thread = threading.Thread(target=worker, daemon=True); self._video_thread.start()
        self._poll_video(generation)

    def _poll_video(self, generation):
        if not self.winfo_exists() or generation != self._playback_generation: return
        try:
            image, seconds = self._frames.get_nowait()
            width, height = max(1, self.canvas.winfo_width()-24), max(1, self.canvas.winfo_height()-24)
            preview_size = fit_image_size(image.size, (width, height), allow_upscale=True)
            preview = image if preview_size == image.size else image.resize(preview_size, Image.Resampling.LANCZOS)
            self._show_image(preview)
            self.position.set(seconds); self.time_label.configure(text=f"{int(seconds//60)}:{int(seconds%60):02d} / {getattr(self, '_duration', 0)//60:.0f}:{int(getattr(self, '_duration', 0)%60):02d}")
        except queue.Empty: pass
        if self._video_thread and not self._video_thread.is_alive() and self._frames.empty():
            self.play_button.configure(text="Play")
            return
        self.after(30, lambda: self._poll_video(generation))

    def _set_duration(self, duration, generation):
        if not self.winfo_exists() or generation != self._playback_generation: return
        self._duration = duration; self.position.configure(to=max(1, duration))

    def _video_failed(self, generation):
        if self.winfo_exists() and generation == self._playback_generation:
            self._playing.clear()
            self.play_button.configure(text="Play")
            self._show_message("Video playback is unavailable. Install the app requirements and check that the MP4 is valid.")

    def toggle_playback(self):
        if self._playing.is_set():
            self._playing.clear(); self.play_button.configure(text="Play")
        else:
            self._playing.set(); self.play_button.configure(text="Pause")

    def _seek(self, value):
        if self.records[self.index].get("kind") != "Videos": return
        self._stop_video(); self.play_button.configure(text="Pause"); self._start_video(self.resolve_file(self.records[self.index]), float(value))
