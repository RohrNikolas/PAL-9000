"""Rocket and flight media browser for images and MP4 videos."""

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
        self.scope = "all"
        self.scope_rocket = None
        self.scope_flight = None
        self.media_filter = "Both"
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
        self.selector = CascadingSelector(self.toolbar, "All Media", self._menu_items, width=230)
        self.selector.grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(self.toolbar, text="Show", text_color=MUTED).grid(
            row=0, column=1, padx=(16, 8), sticky="w")
        self.type_filter = ctk.CTkSegmentedButton(
            self.toolbar, values=["Images", "Videos", "Both"],
            command=self._set_media_filter,
        )
        self.type_filter.grid(row=0, column=2, sticky="w")
        self.type_filter.set(self.media_filter)
        self.body = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.body.grid(row=3, column=0, padx=PAGE_GUTTER, pady=(0, 10), sticky="nsew")
        self.body.grid_columnconfigure(0, weight=1)
        self._render_collection()

    # Purpose: Manage items.
    def _menu_items(self):
        nodes = [
            MenuItem("All Media", command=lambda: self._select_collection("all")),
        ]
        rockets = self.fleet.rockets()
        if rockets:
            nodes.append(MenuItem("", separator=True))
        for rocket in rockets:
            flights = [
                MenuItem(
                    flight["name"],
                    command=lambda r=rocket, f=flight: self._select_collection("flight", r, f),
                )
                for flight in rocket.get("flights", [])
            ]
            nodes.append(MenuItem(
                rocket["name"], command=lambda r=rocket: self._select_collection("rocket", r),
                children=flights, select_on_click=True,
            ))
        return nodes

    def _select_collection(self, scope, rocket=None, flight=None):
        self.scope, self.scope_rocket, self.scope_flight = scope, rocket, flight
        self.selector.set_title(self._collection_title(scope, rocket, flight))
        self.selected_ids.clear()
        self._render_collection(preserve_viewer=True)

    @staticmethod
    def _collection_title(scope, rocket=None, flight=None):
        if scope == "all":
            return "All Media"
        if scope == "rocket" and rocket is not None:
            return rocket["name"]
        if scope == "flight" and rocket is not None and flight is not None:
            return f"{rocket['name']} / {flight['name']}"
        raise ValueError(f"Invalid media collection selection: {scope}")

    def _set_media_filter(self, media_type):
        if media_type not in {"Images", "Videos", "Both"}:
            return
        self.media_filter = media_type
        self._render_collection(preserve_viewer=True)

    def _collection_records(self):
        return self.store.list_collection(
            self.scope,
            self.scope_rocket.get("id") if self.scope_rocket else None,
            self.scope_flight.get("id") if self.scope_flight else None,
            self.media_filter,
        )

    def _render_collection(self, preserve_viewer=False):
        current_record = None
        viewer_was_open = False
        old_gallery = getattr(self, "gallery", None)
        if old_gallery is not None and old_gallery.winfo_exists():
            viewer = getattr(old_gallery, "viewer", None)
            if viewer is not None and viewer.winfo_exists():
                viewer_was_open = preserve_viewer
                if preserve_viewer and viewer.records:
                    current_record = viewer.records[viewer.index]
        for child in self.body.winfo_children(): child.destroy()
        records = self._collection_records()
        visible_ids = {record.get("id") for record in records}
        self.selected_ids.intersection_update(visible_ids)
        self.gallery = None
        if not records:
            ctk.CTkLabel(self.body, text="No media in this collection yet.", text_color=MUTED).grid(
                row=0, column=0, padx=8, pady=12, sticky="w"
            )
        else:
            self.gallery = MasonryGallery(
                self.body, records, self.store.resolve_file,
                self.selected_ids, self._toggle,
            )
            self.gallery.grid(row=0, column=0, sticky="ew")
        if self.scope != "all":
            if self.scope == "flight":
                text = f"Click to add {self._filter_description()} to {self.scope_flight['name']}, or drop them here."
            elif self.scope == "rocket":
                text = f"Click or drop files to add {self._filter_description()} to a flight for {self.scope_rocket['name']}."
            else:
                text = f"Click to import unassigned {self._filter_description()}, or drop them here."
            self.drop = UploadDropZone(self.body, text, self._choose_for_scope, height=86)
            self.drop.grid(row=1, column=0, pady=(10, 5), sticky="ew")
            self._register_drop(self.drop, set(self._allowed_extensions()), self._import_for_scope)
        self.actions = ctk.CTkFrame(self.body, fg_color=SURFACE, corner_radius=8)
        self.actions.grid(row=2 if self.scope != "all" else 1, column=0, pady=8, sticky="e")
        self._update_actions()
        if viewer_was_open and records:
            selected = next((item for item in records if current_record and item.get("id") == current_record.get("id")), records[0])
            self.gallery._open_viewer(selected)

    def _filter_description(self):
        return {"Images": "images", "Videos": "videos", "Both": "media"}[self.media_filter]

    def _allowed_extensions(self):
        if self.media_filter == "Images": return (".jpg", ".jpeg", ".png", ".webp")
        if self.media_filter == "Videos": return (".mp4",)
        return (".jpg", ".jpeg", ".png", ".webp", ".mp4")

    def _choose_for_scope(self):
        if self.scope == "rocket":
            from pal9000.dialogs.checklist_destination import choose_flight_for_rocket
            flight = choose_flight_for_rocket(self.winfo_toplevel(), self.scope_rocket)
            if flight:
                self._choose_files(self.scope_rocket, flight)
        else:
            self._choose_files(self.scope_rocket, self.scope_flight)

    def _choose_files(self, rocket=None, flight=None):
        paths = choose_files(
            self.winfo_toplevel(), "Add Media", self._allowed_extensions(), multiple=True,
        )
        if paths:
            if self.scope == "rocket" and flight is None:
                return
            self._import(paths, rocket, flight)

    def _import_for_scope(self, paths):
        if self.scope == "rocket":
            from pal9000.dialogs.checklist_destination import choose_flight_for_rocket
            flight = choose_flight_for_rocket(self.winfo_toplevel(), self.scope_rocket)
            if flight:
                self._import(paths, self.scope_rocket, flight)
        else:
            self._import(paths, self.scope_rocket, self.scope_flight)

    # Purpose: Keep legacy in-page callers routed through the unified collection state.
    def _show(self, rocket, flight, kind):
        self.media_filter = kind if kind in {"Images", "Videos"} else "Both"
        self.type_filter.set(self.media_filter)
        self._select_collection("flight", rocket, flight)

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

    # Purpose: Import files into the selected flight or unassigned collection.
    def _import(self, paths, rocket=None, flight=None):
        try:
            self.store.add_files(
                paths,
                rocket["id"] if rocket else None,
                flight["id"] if flight else None,
            )
            self.selected_ids.clear()
            self._render_collection(preserve_viewer=True)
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
            self.selected_ids.clear()
            self._render_collection(preserve_viewer=True)
        except Exception as error: show_message(self.winfo_toplevel(), "Delete failed", str(error), kind="error")

    # Purpose: Refresh refresh.
    def refresh(self):
        if self.scope in {"rocket", "flight"} and self.scope_rocket:
            rocket = self.fleet.get_rocket(self.scope_rocket["id"])
            if rocket is None:
                self.scope, self.scope_rocket, self.scope_flight = "all", None, None
                self.selector.set_title("All Media")
            else:
                self.scope_rocket = rocket
                if self.scope == "flight":
                    flight = next((f for f in rocket.get("flights", [])
                                   if f["id"] == self.scope_flight.get("id")), None)
                    if flight is None:
                        self.scope, self.scope_flight = "rocket", None
                        self.selector.set_title(rocket["name"])
                    else:
                        self.scope_flight = flight
                        self.selector.set_title(f"{rocket['name']} / {flight['name']}")
                else:
                    self.selector.set_title(rocket["name"])
        self._render_collection(preserve_viewer=True)


