"""Choose a rocket, flight and name for a telemetry recording."""

import customtkinter as ctk
from pal9000.support.windows import ThemedToplevel

from pal9000.dialogs.common import ask_form, show_message
from pal9000.support.core import CascadingSelector, MenuItem, PAGE_GUTTER


class TelemetryDestinationDialog(ThemedToplevel):
    def __init__(self, parent, fleet):
        super().__init__(parent)
        self.title("Telemetry destination")
        self.transient(parent)
        self.fleet = fleet
        self.result = None
        self.rocket = None
        self.flight = None
        self.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self, text="Choose where to save the recording", font=("Aptos", 18, "bold")).grid(
            row=0, column=0, columnspan=2, padx=PAGE_GUTTER, pady=(24, 14), sticky="w")
        ctk.CTkLabel(self, text="Rocket").grid(row=1, column=0, padx=PAGE_GUTTER, sticky="w")
        self.rocket_selector = CascadingSelector(self, "Select a rocket", self._rockets, width=360)
        self.rocket_selector.grid(row=2, column=0, columnspan=2, padx=PAGE_GUTTER, pady=(2, 10), sticky="ew")
        ctk.CTkLabel(self, text="Flight").grid(row=3, column=0, padx=PAGE_GUTTER, sticky="w")
        self.flight_selector = CascadingSelector(self, "Select a flight", self._flights, width=240)
        self.flight_selector.grid(row=4, column=0, padx=(PAGE_GUTTER, 8), pady=(2, 10), sticky="ew")
        ctk.CTkButton(self, text="New flight", width=110, command=self._new_flight).grid(
            row=4, column=1, padx=(0, PAGE_GUTTER), pady=(2, 10))
        ctk.CTkLabel(self, text="Dataset name").grid(row=5, column=0, padx=PAGE_GUTTER, sticky="w")
        self.name = ctk.CTkEntry(self, placeholder_text="Telemetry recording")
        self.name.grid(row=6, column=0, columnspan=2, padx=PAGE_GUTTER, pady=(2, 12), sticky="ew")
        buttons = ctk.CTkFrame(self, fg_color="transparent")
        buttons.grid(row=7, column=0, columnspan=2, padx=PAGE_GUTTER, pady=(0, 24), sticky="e")
        ctk.CTkButton(buttons, text="Cancel", command=self.destroy).pack(side="left", padx=(0, 8))
        ctk.CTkButton(buttons, text="Choose", command=self._choose).pack(side="left")
        self.bind("<Escape>", lambda _event: self.destroy())
        self.grab_set()
        self.center_on_screen()

    def _rockets(self):
        return [MenuItem(r["name"], command=lambda r=r: self._select_rocket(r))
                for r in self.fleet.rockets()] or [MenuItem("No rockets in Fleet", enabled=False)]

    def _select_rocket(self, rocket):
        self.rocket, self.flight = rocket, None
        self.rocket_selector.set_title(rocket["name"])
        self.flight_selector.set_title("Select a flight")

    def _flights(self):
        flights = self.fleet.flights(self.rocket["id"]) if self.rocket else []
        return [MenuItem(f["name"], command=lambda f=f: self._select_flight(f))
                for f in flights] or [MenuItem("No flights available", enabled=False)]

    def _select_flight(self, flight):
        self.flight = flight
        self.flight_selector.set_title(flight["name"])

    def _new_flight(self):
        if not self.rocket:
            show_message(self, "Choose a rocket", "Select a rocket before creating a flight.")
            return
        values = ask_form(self, "New flight", (("name", "Flight name"), ("location", "Launch location")))
        if values is None:
            return
        try:
            self._select_flight(self.fleet.add_flight(self.rocket["id"], values["name"], values["location"]))
        except ValueError as error:
            show_message(self, "Could not add flight", str(error), kind="error")

    def _choose(self):
        name = self.name.get().strip()
        if not self.rocket or not self.flight or not name:
            show_message(self, "Choose destination", "Select a rocket and flight, and enter a dataset name.")
            return
        self.result = (self.rocket, self.flight, name)
        self.destroy()


def choose_telemetry_destination(parent, fleet):
    dialog = TelemetryDestinationDialog(parent, fleet)
    parent.wait_window(dialog)
    return dialog.result
