"""Dialog for assigning a checklist PDF to a catalog rocket and flight."""

# Function overview
# +--------------------------------------------------+----------------------------------------------------------------------+
# | Function                                         | Purpose                                                              |
# +--------------------------------------------------+----------------------------------------------------------------------+
# | ChecklistDestinationDialog.__init__(...)         | Initialize this component and its state.                             |
# +--------------------------------------------------+----------------------------------------------------------------------+
# | ChecklistDestinationDialog._rocket_selected(...) | Manage selected.                                                     |
# +--------------------------------------------------+----------------------------------------------------------------------+
# | ChecklistDestinationDialog._save(...)            | Save save.                                                           |
# +--------------------------------------------------+----------------------------------------------------------------------+
# | choose_checklist_destination(...)                | Choose checklist destination.                                        |
# +--------------------------------------------------+----------------------------------------------------------------------+
# | FlightPickerDialog.__init__(...)                 | Initialize this component and its state.                             |
# +--------------------------------------------------+----------------------------------------------------------------------+
# | FlightPickerDialog._choose(...)                  | Choose choose.                                                       |
# +--------------------------------------------------+----------------------------------------------------------------------+
# | choose_flight_for_rocket(...)                    | Choose flight for rocket.                                            |
# +--------------------------------------------------+----------------------------------------------------------------------+






import customtkinter as ctk
from pal9000.support.windows import ThemedToplevel
from pal9000.support.core import (
    CascadingSelector, ERROR, FONT_BODY, FONT_SIZES, MenuItem, PAGE_GUTTER,
)


class ChecklistDestinationDialog(ThemedToplevel):
    # Purpose: Initialize this component and its state.
    def __init__(self, parent, fleet_store, initial_rocket_id=None, initial_flight_id=None,
                 purpose="checklist"):
        super().__init__(parent)
        self.title(f"Choose {purpose.title()} Destination")
        self.geometry("420x280")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self.result = None
        self.store = fleet_store
        self.rockets = self.store.rockets()
        self.rocket_labels = {r["name"]: r["id"] for r in self.rockets}

        self.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self, text=f"Choose the rocket and flight for this {purpose}.",
                     font=(FONT_BODY, FONT_SIZES["body"], "bold"), wraplength=360).grid(
                         row=0, column=0, padx=PAGE_GUTTER, pady=(PAGE_GUTTER, 16), sticky="w")
        ctk.CTkLabel(self, text="Rocket").grid(row=1, column=0, padx=PAGE_GUTTER, sticky="w")
        rocket_names = list(self.rocket_labels)
        self.rocket_box = CascadingSelector(
            self,
            "Select a rocket",
            lambda: [
                MenuItem(
                    name,
                    command=lambda selected=name: self._rocket_selected(selected),
                    update_title=True,
                )
                for name in self.rocket_labels
            ] or [MenuItem("No rockets in Fleet", enabled=False)],
            width=372,
        )
        self.rocket_box.grid(row=2, column=0, padx=PAGE_GUTTER, pady=(3, 10), sticky="ew")
        ctk.CTkLabel(self, text="Flight").grid(row=3, column=0, padx=PAGE_GUTTER, sticky="w")
        self.flight_box = CascadingSelector(
            self,
            "Select a flight",
            lambda: [MenuItem(name, update_title=True) for name in getattr(self, "flight_ids", {})]
            or [MenuItem("No flights for this rocket", enabled=False)],
            width=372,
        )
        self.flight_box.grid(row=4, column=0, padx=PAGE_GUTTER, pady=(3, 4), sticky="ew")
        self.error_label = ctk.CTkLabel(self, text="", text_color=ERROR)
        self.error_label.grid(row=5, column=0, padx=PAGE_GUTTER, sticky="w")
        buttons = ctk.CTkFrame(self, fg_color="transparent")
        buttons.grid(row=6, column=0, padx=PAGE_GUTTER, pady=(10, 18), sticky="e")
        ctk.CTkButton(buttons, text="Cancel", command=self.destroy).grid(row=0, column=0, padx=(0, 8))
        ctk.CTkButton(buttons, text="Save", command=self._save,
                      state="normal" if rocket_names else "disabled").grid(row=0, column=1)
        if rocket_names:
            selected = next((r["name"] for r in self.rockets if r["id"] == initial_rocket_id), rocket_names[0])
            self.rocket_box.set_title(selected)
            self._rocket_selected(selected)
            if initial_flight_id:
                flight = next((f for f in self.store.flights(self.rocket_labels[selected])
                               if f["id"] == initial_flight_id), None)
                if flight:
                    self.flight_box.set_title(flight["name"])
        self.center_on_screen()

    # Purpose: Manage selected.
    def _rocket_selected(self, name: str):
        self.rocket_box.set_title(name)
        rocket_id = self.rocket_labels.get(name)
        flights = self.store.flights(rocket_id) if rocket_id else []
        names = [f["name"] for f in flights]
        self.flight_ids = {f["name"]: f["id"] for f in flights}
        self.flight_box.set_items(
            lambda: [MenuItem(name, update_title=True) for name in self.flight_ids]
            or [MenuItem("No flights for this rocket", enabled=False)]
        )
        self.flight_box.set_title(names[0] if names else "No flights for this rocket")

    # Purpose: Save save.
    def _save(self):
        rocket_name, flight_name = self.rocket_box.title, self.flight_box.title
        rocket_id, flight_id = self.rocket_labels.get(rocket_name), getattr(self, "flight_ids", {}).get(flight_name)
        if not rocket_id or not flight_id:
            self.error_label.configure(text="Add a rocket and flight in Fleet before importing a checklist.")
            return
        self.result = (rocket_id, flight_id, rocket_name, flight_name)
        self.destroy()


# Purpose: Choose checklist destination.
def choose_checklist_destination(parent, fleet_store, initial_rocket_id=None, initial_flight_id=None,
                                 purpose="checklist"):
    dialog = ChecklistDestinationDialog(parent, fleet_store, initial_rocket_id, initial_flight_id, purpose)
    parent.wait_window(dialog)
    return dialog.result


class FlightPickerDialog(ThemedToplevel):
    # Purpose: Initialize this component and its state.
    def __init__(self, parent, rocket: dict):
        super().__init__(parent)
        self.title("Choose Flight")
        self.geometry("400x200")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self.result = None
        self.flights = rocket.get("flights", [])
        self.by_name = {flight["name"]: flight for flight in self.flights}
        self.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self, text=f"Choose a flight for {rocket['name']}:",
                     font=("Aptos", 16, "bold")).grid(row=0, column=0, padx=24,
                                                       pady=(24, 12), sticky="w")
        self.flight_menu = CascadingSelector(
            self,
            next(iter(self.by_name), "Select a flight"),
            lambda: [MenuItem(name, update_title=True) for name in self.by_name]
            or [MenuItem("No flights available", enabled=False)],
            width=352,
        )
        self.flight_menu.grid(row=1, column=0, padx=24, sticky="ew")
        buttons = ctk.CTkFrame(self, fg_color="transparent")
        buttons.grid(row=2, column=0, padx=24, pady=20, sticky="e")
        ctk.CTkButton(buttons, text="Cancel", command=self.destroy).grid(
            row=0, column=0, padx=(0, 8)
        )
        ctk.CTkButton(buttons, text="Choose", command=self._choose,
                      state="normal" if self.by_name else "disabled").grid(row=0, column=1)
        self.center_on_screen()

    # Purpose: Choose choose.
    def _choose(self):
        self.result = self.by_name.get(self.flight_menu.title)
        self.destroy()


# Purpose: Choose flight for rocket.
def choose_flight_for_rocket(parent, rocket: dict):
    dialog = FlightPickerDialog(parent, rocket)
    parent.wait_window(dialog)
    return dialog.result
