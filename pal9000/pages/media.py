"""Rocket and flight media browser for JPG images and MP4 videos."""

# Function overview
# +--------------------------------------+----------------------------------------------------------------------+
# | Function                             | Purpose                                                              |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage.__init__(...)              | Set up the media browser and its state.                              |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._menu_items(...)           | Build the rocket, flight, and media-type selector.                  |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._show(...)                 | Display a media gallery and its upload area.                         |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._toggle(...)               | Update selection for one media record.                               |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._update_actions(...)       | Show download/delete actions for selected media.                     |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._choose_files(...)         | Open the file picker for the chosen media type.                      |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._import(...)               | Copy selected files into the chosen flight's media store.            |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._register_drop(...)        | Accept supported files dropped onto an upload area.                  |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._register_drop.handle(...) | Filter and import files from a drag-and-drop event.                  |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._download_selected(...)    | Copy selected media to a user-chosen folder.                         |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage._delete_selected(...)      | Confirm and delete selected managed media copies.                    |
# +--------------------------------------+----------------------------------------------------------------------+
# | MediaPage.refresh(...)               | Refresh the current gallery after other app actions.                 |
# +--------------------------------------+----------------------------------------------------------------------+






from pathlib import Path
import shutil

import customtkinter as ctk

try:
    from tkinterdnd2 import DND_FILES
except ImportError:
    DND_FILES = None

from pal9000.support.core import CascadingSelector, MenuItem
from pal9000.dialogs.common import (
    ask_yes_no, choose_files, choose_folder, choose_save_path, show_message,
)
from pal9000.support.stores import FleetStore
from pal9000.support.stores import MediaStore
from pal9000.support.core import (
    BORDER, FONT_DISPLAY, FONT_SIZES, MUTED, PAGE_GUTTER, SURFACE, TEXT,
    UploadDropZone, MasonryGallery, icon_image,
)


class MediaPage(ctk.CTkFrame):
    # Purpose: Initialize this component and its state.
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.fleet = FleetStore()
        self.store = MediaStore()
        self.selected_ids = set()
        self.context = None
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.header = ctk.CTkFrame(self, fg_color="transparent", height=48)
        self.header.grid(row=0, column=0, padx=PAGE_GUTTER, pady=(16, 8), sticky="ew")
        self.header.grid_propagate(False)
        self.header.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self.header, text="Media", font=(FONT_DISPLAY, FONT_SIZES["page_title"], "bold"), text_color=TEXT).grid(
            row=0, column=0, sticky="w")
        ctk.CTkFrame(self, height=1, fg_color=BORDER).grid(row=1, column=0, padx=PAGE_GUTTER, sticky="ew")
        self.toolbar = ctk.CTkFrame(self, fg_color="transparent")
        self.toolbar.grid(row=2, column=0, padx=PAGE_GUTTER, pady=(12, 10), sticky="ew")
        self.selector = CascadingSelector(self.toolbar, "Select Media", self._menu_items, width=190)
        self.selector.grid(row=0, column=0, sticky="w")
        self.body = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.body.grid(row=3, column=0, padx=PAGE_GUTTER, pady=(0, 10), sticky="nsew")
        self.body.grid_columnconfigure(0, weight=1)
        self.empty = ctk.CTkLabel(self.body, text="Choose a rocket, flight, and media type to browse its files.", text_color=MUTED)
        self.empty.grid(row=0, column=0, padx=8, pady=12, sticky="w")

    # Purpose: Manage items.
    def _menu_items(self):
        nodes = []
        for rocket in self.fleet.rockets():
            flights = []
            for flight in rocket.get("flights", []):
                categories = []
                for kind, label in (("Images", "Pictures"), ("Videos", "Videos")):
                    categories.append(MenuItem(label, command=lambda r=rocket, f=flight, k=kind: self._show(r, f, k)))
                flights.append(MenuItem(flight["name"], children=categories))
            nodes.append(MenuItem(rocket["name"], children=flights))
        return nodes or [MenuItem("No rockets available", enabled=False)]

    # Purpose: Show show.
    def _show(self, rocket, flight, kind):
        self.context = (rocket, flight, kind)
        self.selected_ids.clear()
        for child in self.body.winfo_children(): child.destroy()
        records = self.store.list_media(rocket["id"], flight["id"], kind)
        if not records:
            ctk.CTkLabel(self.body, text="No files in this section yet.", text_color=MUTED).grid(
                row=0, column=0, padx=6, pady=10, sticky="w"
            )
        else:
            self.gallery = MasonryGallery(
                self.body, records, self.store.resolve_file, self.selected_ids, self._toggle
            )
            self.gallery.grid(row=0, column=0, sticky="ew")
        self.drop = UploadDropZone(self.body, f"Click to choose {('JPG images' if kind == 'Images' else 'MP4 videos')}, or drop them here.",
                                   lambda: self._choose_files(rocket, flight, kind), height=86)
        self.drop.grid(row=1, column=0, pady=(10, 5), sticky="ew")
        extensions = {".jpg"} if kind == "Images" else {".mp4"}
        self._register_drop(self.drop, extensions, lambda paths: self._import(paths, rocket, flight, kind))
        self.actions = ctk.CTkFrame(self.body, fg_color=SURFACE, corner_radius=8)
        self.actions.grid(row=2, column=0, pady=8, sticky="e")
        self._update_actions()

    # Purpose: Toggle toggle.
    def _toggle(self, record, variable):
        if variable.get(): self.selected_ids.add(record["id"])
        else: self.selected_ids.discard(record["id"])
        self._update_actions()

    # Purpose: Update actions.
    def _update_actions(self):
        if not hasattr(self, "actions") or not self.actions.winfo_exists(): return
        for child in self.actions.winfo_children(): child.destroy()
        if not self.selected_ids:
            self.actions.grid_remove()
            return
        self.actions.grid()
        ctk.CTkLabel(self.actions, text=f"{len(self.selected_ids)} Selected", text_color=TEXT).grid(row=0, column=0, padx=10, pady=6)
        ctk.CTkButton(self.actions, text="Download", image=icon_image("download", 16), compound="left",
                      width=102, command=self._download_selected).grid(row=0, column=1, padx=4, pady=4)
        ctk.CTkButton(self.actions, text="Delete", image=icon_image("trash", 16), compound="left",
                      width=92, command=self._delete_selected).grid(row=0, column=2, padx=(4, 8), pady=4)

    # Purpose: Choose files.
    def _choose_files(self, rocket, flight, kind):
        extensions = (".jpg", ".mp4") if kind is None else ((".jpg",) if kind == "Images" else (".mp4",))
        paths = choose_files(self.winfo_toplevel(), "Add Media", extensions, multiple=True)
        if paths: self._import(paths, rocket, flight, kind)

    # Purpose: Import import.
    def _import(self, paths, rocket, flight, kind):
        try:
            records = self.store.add_files(paths, rocket["id"], flight["id"])
            if kind is None and records: kind = records[0]["kind"]
            self._show(rocket, flight, kind or "Images")
        except Exception as error: show_message(self.winfo_toplevel(), "Media import failed", str(error), kind="error")

    # Purpose: Register drop.
    def _register_drop(self, zone, extensions, callback):
        root = self.winfo_toplevel()
        if DND_FILES is None or not getattr(root, "drag_and_drop_available", False): return
        # Purpose: Handle handle.
        def handle(event):
            try: paths = [Path(p) for p in self.tk.splitlist(event.data)]
            except Exception: paths = [Path(event.data)]
            matches = [p for p in paths if p.suffix.lower() in extensions]
            if matches: callback(matches)
            else: show_message(root, "Unsupported file", f"Accepted: {', '.join(sorted(extensions))}", kind="error")
            return "copy"
        for widget in (zone, zone.label):
            try: widget.drop_target_register(DND_FILES); widget.dnd_bind("<<Drop>>", handle)
            except Exception: pass

    # Purpose: Manage selected.
    def _download_selected(self):
        if not self.selected_ids:
            return
        try:
            files = {r["id"]: r for r in self.store.list_media()}
            selected = [files[item_id] for item_id in self.selected_ids]
            if len(selected) == 1:
                record = selected[0]
                source = self.store.resolve_file(record)
                target = choose_save_path(
                    self.winfo_toplevel(), "Save media file",
                    record["file_name"], source.suffix,
                )
                if target:
                    shutil.copy2(source, target)
                return

            folder = choose_folder(self.winfo_toplevel(), "Choose media download folder")
            if not folder:
                return
            for record in selected:
                source = self.store.resolve_file(record)
                file_name = record.get("file_name") or f"{record['id']}{source.suffix}"
                target = Path(folder) / file_name
                suffix = 2
                while target.exists():
                    target = Path(folder) / (
                        f"{Path(file_name).stem} ({suffix}){Path(file_name).suffix}"
                    )
                    suffix += 1
                shutil.copy2(source, target)
        except Exception as error: show_message(self.winfo_toplevel(), "Download failed", str(error), kind="error")

    # Purpose: Delete selected.
    def _delete_selected(self):
        if not ask_yes_no(self.winfo_toplevel(), "Delete selected media", f"Delete {len(self.selected_ids)} selected file(s)?", yes_text="Delete"): return
        try:
            self.store.delete_items(self.selected_ids)
            if self.context: self._show(*self.context)
        except Exception as error: show_message(self.winfo_toplevel(), "Delete failed", str(error), kind="error")

    # Purpose: Refresh refresh.
    def refresh(self):
        if self.context:
            rocket = self.fleet.get_rocket(self.context[0]["id"])
            if rocket:
                flight = next((f for f in rocket["flights"] if f["id"] == self.context[1]["id"]), None)
                if flight: self._show(rocket, flight, self.context[2])


