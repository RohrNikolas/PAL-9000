"""Checklist selection, PDF import, read-only viewing, and file actions."""

# Function overview
# +-------------------------------------------+----------------------------------------------------------------------+
# | Function                                  | Purpose                                                              |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage.__init__(...)              | Initialize this component and its state.                             |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._register_drop_target(...) | Register drop target.                                                |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._menu_items(...)           | Manage items.                                                        |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._refresh_catalog(...)      | Refresh catalog.                                                     |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._select_record(...)        | Select record.                                                       |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._show_empty(...)           | Show empty.                                                          |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._choose_pdfs(...)          | Choose pdfs.                                                         |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._handle_drop(...)          | Handle drop.                                                         |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._add_for_flight(...)       | Add for flight.                                                      |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._import_pdfs(...)          | Import pdfs.                                                         |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._download_selected(...)    | Manage selected.                                                     |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage._delete_selected(...)      | Delete selected.                                                     |
# +-------------------------------------------+----------------------------------------------------------------------+
# | ChecklistsPage.select_destination(...)    | Select destination.                                                  |
# +-------------------------------------------+----------------------------------------------------------------------+






from pathlib import Path
import shutil

import customtkinter as ctk

try:
    from tkinterdnd2 import DND_FILES
except ImportError:
    DND_FILES = None

from pal9000.support.core import CascadingSelector, MenuItem
from pal9000.support.stores import ChecklistStore
from pal9000.dialogs.common import ask_yes_no, choose_files, choose_save_path, show_message
from pal9000.dialogs.checklist_destination import choose_checklist_destination
from pal9000.support.stores import FleetStore
from pal9000.support.core import PDFViewer
from pal9000.support.core import (
    BORDER, FONT_BODY, FONT_DISPLAY, FONT_SIZES, MUTED, PAGE_GUTTER,
    SPACE_2, SPACE_3, SPACE_4, TEXT, UploadDropZone,
)


SELECT_PROMPT = "Select Checklist"


class ChecklistsPage(ctk.CTkFrame):
    """Manage checklist selection, PDF import, viewing, and file actions."""

    # Purpose: Initialize this component and its state.
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.store = ChecklistStore()
        self.fleet_store = FleetStore()
        self.records_by_id = {}
        self.selected_record = None
        self.pending_destination = (None, None)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        self.title_label = ctk.CTkLabel(
            self, text="Checklists", font=(FONT_DISPLAY, FONT_SIZES["page_title"], "bold"), text_color=TEXT
        )
        self.title_label.grid(row=0, column=0, padx=PAGE_GUTTER, pady=(SPACE_4, SPACE_3), sticky="w")
        ctk.CTkFrame(self, height=1, fg_color=BORDER).grid(
            row=1, column=0, padx=PAGE_GUTTER, sticky="ew"
        )

        self.toolbar = ctk.CTkFrame(self, fg_color="transparent")
        self.toolbar.grid(row=2, column=0, padx=PAGE_GUTTER, pady=(SPACE_3, SPACE_3), sticky="ew")
        self.toolbar.grid_columnconfigure(0, weight=1)
        self.selector = CascadingSelector(
            self.toolbar, SELECT_PROMPT, self._menu_items, width=166
        )
        self.selector.grid(row=0, column=0, sticky="w")
        self.body = ctk.CTkFrame(self, fg_color="transparent")
        self.body.grid(row=3, column=0, padx=PAGE_GUTTER, pady=(0, SPACE_4), sticky="nsew")
        self.body.grid_columnconfigure(0, weight=1)
        self.body.grid_rowconfigure(0, weight=1)
        self.viewer = PDFViewer(
            self.body,
            on_delete=self._delete_selected,
            on_download=self._download_selected,
            fg_color="transparent",
        )
        self.viewer._set_actions_enabled(False)
        self.empty_state = ctk.CTkFrame(self.body, fg_color="transparent")
        self.empty_state.grid_columnconfigure(0, weight=1)
        self.drop_area = UploadDropZone(
            self.empty_state,
            "Click to choose PDF checklists, or drop them here.",
            self._choose_pdfs,
            height=91,
        )
        self.drop_area.grid(row=0, column=0, sticky="ew")
        self.association_note = ctk.CTkLabel(
            self.empty_state,
            text=("(When adding a new pdf file, you will have to associate it with a "
                  "rocket and flight to call it and keep the overview)"),
            font=(FONT_BODY, FONT_SIZES["supporting"]),
            text_color=MUTED,
            justify="center",
            wraplength=500,
        )
        self.association_note.grid(row=1, column=0, padx=SPACE_4, pady=(SPACE_4, 0))
        self.viewer.grid(row=0, column=0, sticky="nsew")
        self.empty_state.grid(row=1, column=0, sticky="ew", pady=(SPACE_3, 0))

        self._register_drop_target()
        self._refresh_catalog()

    # Purpose: Register drop target.
    def _register_drop_target(self):
        root = self.winfo_toplevel()
        if DND_FILES is None or not getattr(root, "drag_and_drop_available", False):
            return
        for widget in (self.drop_area, self.drop_area.label):
            try:
                widget.drop_target_register(DND_FILES)
                widget.dnd_bind("<<Drop>>", self._handle_drop)
            except Exception:
                pass

    # Purpose: Manage items.
    def _menu_items(self):
        rockets = self.fleet_store.rockets()
        items = []
        for rocket in rockets:
            flight_items = []
            for flight in rocket.get("flights", []):
                records = [
                    r for r in self.store.list_checklists()
                    if (r.get("rocket_id") == rocket["id"] and r.get("flight_id") == flight["id"])
                    or (not r.get("rocket_id") and r.get("rocket") == rocket["name"]
                        and r.get("flight") == flight["name"])
                ]
                checklist_items = [
                    MenuItem(
                        r.get("file_name", "Checklist.pdf"),
                        command=lambda record=r: self._select_record(record),
                    ) for r in records
                ]
                if records:
                    checklist_items.append(MenuItem("", separator=True))
                checklist_items.append(MenuItem(
                    "Add Checklist PDF…",
                    command=lambda r=rocket, f=flight: self._add_for_flight(r, f),
                ))
                flight_items.append(MenuItem(flight["name"], children=checklist_items))
            items.append(MenuItem(rocket["name"], children=flight_items))
        return items

    # Purpose: Refresh catalog.
    def _refresh_catalog(self, selected_id: str | None = None):
        try:
            records = self.store.list_checklists()
        except Exception as error:
            show_message(self.winfo_toplevel(), "Checklist catalog could not be read", str(error), kind="error")
            records = []
        self.records_by_id = {record["id"]: record for record in records}
        if selected_id and selected_id in self.records_by_id:
            self._select_record(self.records_by_id[selected_id])
        else:
            self._show_empty()

    # Purpose: Select record.
    def _select_record(self, record: dict):
        self.selected_record = record
        self.selector.set_title(SELECT_PROMPT)
        self.viewer.grid(row=0, column=0, sticky="nsew")
        path = self.store.resolve_file(record)
        if not path.is_file():
            self.viewer.show_message(f"Could not find this checklist PDF.\n{path}")
            self.viewer._set_actions_enabled(False)
            return
        self.viewer._set_actions_enabled(True)
        self.viewer.load_pdf(path)

    # Purpose: Show empty.
    def _show_empty(self):
        self.selected_record = None
        self.selector.set_title(SELECT_PROMPT)
        self.viewer.grid(row=0, column=0, sticky="nsew")
        self.viewer.show_message("Choose a checklist from the menu to preview it.")
        self.empty_state.grid(row=1, column=0, sticky="ew", pady=(SPACE_3, 0))
        self.viewer._set_actions_enabled(False)

    # Purpose: Choose pdfs.
    def _choose_pdfs(self):
        paths = choose_files(self.winfo_toplevel(), "Choose Checklist PDF", (".pdf",), multiple=True)
        if paths:
            self._import_pdfs(paths)

    # Purpose: Handle drop.
    def _handle_drop(self, event):
        try:
            paths = [Path(path) for path in self.tk.splitlist(event.data)]
        except Exception:
            paths = [Path(event.data)]
        pdfs = [path for path in paths if path.suffix.lower() == ".pdf"]
        if not pdfs:
            show_message(self.winfo_toplevel(), "Unsupported file", "Checklists must be PDF files.", kind="error")
        else:
            self._import_pdfs(pdfs)
        return "copy"

    # Purpose: Add for flight.
    def _add_for_flight(self, rocket: dict, flight: dict):
        self.pending_destination = (rocket["id"], flight["id"])
        self._choose_pdfs()

    # Purpose: Import pdfs.
    def _import_pdfs(self, paths):
        try:
            for path in paths:
                if Path(path).suffix.lower() != ".pdf":
                    raise ValueError("Checklists must be PDF files.")
            destination = choose_checklist_destination(
                self.winfo_toplevel(), self.fleet_store, *self.pending_destination
            )
            if destination is None:
                return
            rocket_id, flight_id, rocket_name, flight_name = destination
            imported = []
            for path in paths:
                imported.append(self.store.add_checklist(
                    path, rocket_id, flight_id, rocket_name, flight_name
                ))
            self._refresh_catalog(imported[0]["id"] if imported else None)
        except Exception as error:
            show_message(self.winfo_toplevel(), "Checklist could not be imported", str(error), kind="error")

    # Purpose: Manage selected.
    def _download_selected(self):
        if not self.selected_record:
            return
        try:
            source = self.store.resolve_file(self.selected_record)
            target = choose_save_path(
                self.winfo_toplevel(),
                "Save checklist PDF",
                self.selected_record.get("file_name", "checklist.pdf"),
                source.suffix or ".pdf",
            )
            if target:
                shutil.copy2(source, target)
                show_message(
                    self.winfo_toplevel(), "Download complete",
                    f"Checklist saved to:\n{target}",
                )
        except Exception as error:
            show_message(self.winfo_toplevel(), "Download failed", str(error), kind="error")

    # Purpose: Delete selected.
    def _delete_selected(self):
        if not self.selected_record:
            return
        name = self.selected_record.get("file_name", "this checklist")
        if not ask_yes_no(
            self.winfo_toplevel(), "Delete checklist",
            f"Remove {name} from PAL 9000 and delete its stored copy?\n"
            "The original file you imported will not be affected.",
            yes_text="Delete",
        ):
            return
        try:
            self.store.delete_checklist(self.selected_record["id"])
            self._refresh_catalog()
        except Exception as error:
            show_message(self.winfo_toplevel(), "Checklist could not be deleted", str(error), kind="error")

    # Purpose: Select destination.
    def select_destination(self, rocket_id: str, flight_id: str):
        self.pending_destination = (rocket_id, flight_id)
