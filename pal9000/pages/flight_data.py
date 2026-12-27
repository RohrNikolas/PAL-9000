"""Flight Data library selector and configurable chart view."""

# Function overview
# +---------------------------------+----------------------------------------------------------------------+
# | Function                        | Purpose                                                              |
# +---------------------------------+----------------------------------------------------------------------+
# | FlightDataPage.__init__(...)    | Initialize this component and its state.                             |
# +---------------------------------+----------------------------------------------------------------------+
# | FlightDataPage._menu_items(...) | Manage items.                                                        |
# +---------------------------------+----------------------------------------------------------------------+
# | FlightDataPage._choose_csv(...) | Choose csv.                                                          |
# +---------------------------------+----------------------------------------------------------------------+
# | FlightDataPage._show(...)       | Show show.                                                           |
# +---------------------------------+----------------------------------------------------------------------+
# | FlightDataPage.refresh(...)     | Refresh refresh.                                                     |
# +---------------------------------+----------------------------------------------------------------------+






from pathlib import Path

import customtkinter as ctk

try:
    from tkinterdnd2 import DND_FILES
except ImportError:
    DND_FILES = None

from pal9000.support.core import CascadingSelector, MenuItem
from pal9000.dialogs.common import choose_files, show_message
from pal9000.support.stores import FlightDataStore
from pal9000.support.stores import FleetStore
from pal9000.support.core import DatasetPlots
from pal9000.support.core import (
    BLUE, BLUE_HOVER, BORDER, FONT_DISPLAY, FONT_SIZES, MUTED, PAGE_GUTTER,
    TEXT, UploadDropZone, icon_image,
)


class FlightDataPage(ctk.CTkFrame):
    # Purpose: Initialize this component and its state.
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.fleet = FleetStore()
        self.store = FlightDataStore()
        self.selected = None
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.header = ctk.CTkFrame(self, fg_color="transparent", height=48)
        self.header.grid(row=0, column=0, padx=PAGE_GUTTER, pady=(16, 8), sticky="ew")
        self.header.grid_propagate(False)
        self.header.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self.header, text="Flight Data", font=(FONT_DISPLAY, FONT_SIZES["page_title"], "bold"), text_color=TEXT).grid(row=0, column=0, sticky="w")
        self.add_button = ctk.CTkButton(self.header, text="", image=icon_image("plus", 22),
                                        width=36, height=36, corner_radius=6, fg_color=BLUE,
                                        hover_color=BLUE_HOVER, command=self._choose_csv)
        self.add_button.grid(row=0, column=1, sticky="e")
        ctk.CTkFrame(self, height=1, fg_color=BORDER).grid(row=1, column=0, padx=PAGE_GUTTER, sticky="ew")
        self.toolbar = ctk.CTkFrame(self, fg_color="transparent")
        self.toolbar.grid(row=2, column=0, padx=PAGE_GUTTER, pady=(12, 0), sticky="new")
        self.selector = CascadingSelector(self.toolbar, "Select Flight Data", self._menu_items, width=190)
        self.selector.grid(row=0, column=0, sticky="w")
        self.body = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.body.grid(row=3, column=0, padx=PAGE_GUTTER, pady=(10, 12), sticky="nsew")
        self.body.grid_columnconfigure(0, weight=1)
        self.empty = ctk.CTkLabel(self.body, text="Choose a rocket and flight to view its CSV data.", text_color=MUTED)
        self.empty.grid(row=0, column=0, padx=10, pady=20, sticky="w")

    # Purpose: Manage items.
    def _menu_items(self):
        result = []
        for rocket in self.fleet.rockets():
            flights = []
            for flight in rocket.get("flights", []):
                files = self.store.list_files(rocket["id"], flight["id"])
                children = [MenuItem(d["file_name"], command=lambda r=rocket, f=flight, d=d: self._show(r, f, d)) for d in files]
                if files:
                    children.append(MenuItem("", separator=True))
                children.append(MenuItem("Add CSV…", command=lambda r=rocket, f=flight: self._choose_csv(r, f)))
                flights.append(MenuItem(flight["name"], children=children))
            result.append(MenuItem(rocket["name"], children=flights))
        return result

    # Purpose: Choose csv.
    def _choose_csv(self, rocket=None, flight=None):
        if rocket is None or flight is None:
            choices = [(r, f) for r in self.fleet.rockets() for f in r.get("flights", [])]
            if not choices:
                show_message(self.winfo_toplevel(), "No flight available", "Add a rocket and flight in Fleet before importing CSV data.")
                return
            from pal9000.dialogs.checklist_destination import choose_checklist_destination
            selected = choose_checklist_destination(
                self.winfo_toplevel(), self.fleet, purpose="CSV data"
            )
            if not selected: return
            rocket_id, flight_id, _, _ = selected
            rocket = self.fleet.get_rocket(rocket_id)
            flight = next((f for f in rocket["flights"] if f["id"] == flight_id), None)
        paths = choose_files(self.winfo_toplevel(), "Choose Flight Data CSV", (".csv",), multiple=True)
        if not paths: return
        try:
            records = self.store.add_files(paths, rocket["id"], flight["id"])
            if records: self._show(rocket, flight, records[0])
        except Exception as error: show_message(self.winfo_toplevel(), "CSV import failed", str(error), kind="error")

    # Purpose: Show show.
    def _show(self, rocket, flight, record):
        plot_holder = ctk.CTkFrame(self.body, fg_color="transparent")
        plot_holder.grid_columnconfigure(0, weight=1)
        try:
            plots = DatasetPlots(plot_holder, record, self.store.read_rows(record), on_remove=lambda: self._remove_view(record))
            plots.grid(row=0, column=0, sticky="ew")
        except Exception as error:
            plot_holder.destroy()
            show_message(self.winfo_toplevel(), "Could not read CSV", str(error), kind="error")
            return

        for child in self.body.winfo_children():
            if child is not plot_holder:
                child.destroy()
        self.selected = (rocket, flight, record)
        title = ctk.CTkLabel(self.body, text=f"{rocket['name']}  /  {flight['name']}",
                             font=("Aptos", 16, "bold"), text_color=TEXT, anchor="w")
        title.grid(row=0, column=0, padx=2, pady=(3, 10), sticky="ew")
        plot_holder.grid(row=1, column=0, sticky="ew")

    def _remove_view(self, record):
        # DatasetPlots calls this only after the existing confirmation dialog
        # accepts. Remove the registry entry first so startup cannot restore it.
        try:
            self.store.delete_dataset(record.get("id"))
        except Exception as error:
            show_message(self.winfo_toplevel(), "Dataset not removed", str(error), kind="error")
            return
        if self.selected and self.selected[2].get("id") == record.get("id"):
            self.selected = None
            for child in self.body.winfo_children(): child.destroy()
            self.empty = ctk.CTkLabel(self.body, text="Dataset removed from this view. The CSV remains stored.", text_color=MUTED)
            self.empty.grid(row=0,column=0,padx=10,pady=20,sticky="w")

    # Purpose: Refresh refresh.
    def refresh(self):
        if self.selected:
            rocket = self.fleet.get_rocket(self.selected[0]["id"])
            if rocket:
                flight = next((f for f in rocket["flights"] if f["id"] == self.selected[1]["id"]), None)
                record = next((r for r in self.store.list_files(rocket["id"], flight["id"])
                               if r["id"] == self.selected[2]["id"]), None) if flight else None
                if flight and record: self._show(rocket, flight, record)

