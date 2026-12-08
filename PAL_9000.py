"""PAL 9000 application entry point and main-window controller."""

# Function overview
# +-------------------------------------------+----------------------------------------------------------------------+
# | Function                                  | Purpose                                                              |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.__init__(...)                    | Initialize this component and its state.                             |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000._create_sidebar(...)             | Create sidebar.                                                      |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000._sidebar_width_for_language(...) | Manage width for language.                                           |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.toggle_sidebar(...)              | Toggle sidebar.                                                      |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.show_page(...)                   | Show page.                                                           |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.change_language(...)             | Change language.                                                     |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.change_appearance(...)           | Change appearance.                                                   |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.change_scaling(...)              | Change scaling.                                                      |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.reset_settings(...)              | Reset settings.                                                      |
# +-------------------------------------------+----------------------------------------------------------------------+
# | PAL_9000.open_settings(...)               | Open settings.                                                       |
# +-------------------------------------------+----------------------------------------------------------------------+






__version__ = "1.0.0"

import sys
from pathlib import Path

# Resolve sibling modules relative to this entry point, independent of the
# working directory selected by an IDE or shortcut.
APP_DIRECTORY = Path(__file__).resolve().parent
if str(APP_DIRECTORY) not in sys.path:
    sys.path.insert(0, str(APP_DIRECTORY))

import customtkinter as ctk
from PIL import Image

from Translations import TRANSLATIONS
from pal9000.support.core import (
    APP_NAME, ASSETS_DIR, BLUE, BLUE_HOVER, DEFAULT_SETTINGS, FONT_BODY,
    FONT_SIZES,
)
from pal9000.dialogs.common import show_message
from pal9000.dialogs.settings import SettingsWindow
from pal9000.pages.checklists import ChecklistsPage
from pal9000.pages.fleet import FleetPage
from pal9000.pages.flight_data import FlightDataPage
from pal9000.pages.home import HomePage
from pal9000.pages.media import MediaPage
from pal9000.pages.telemetry import TelemetryPage
from pal9000.support.stores import load_settings, save_settings

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
except ImportError:
    DND_FILES = None

    class DnDWrapper:
        """Fallback base that keeps the app usable without drag-and-drop."""

        pass
else:
    DnDWrapper = TkinterDnD.DnDWrapper

SIDEBAR_BLUE = BLUE
SIDEBAR_BLUE_HOVER = BLUE_HOVER


class PAL_9000(ctk.CTk, DnDWrapper):
    """Owns the main window, sidebar navigation, pages, and childdialogs."""

    # Purpose: Initialize this component and its state.
    def __init__(self):
        self.settings = load_settings()
        ctk.set_appearance_mode(self.settings["appearance"])
        ctk.set_default_color_theme("blue")
        ctk.set_widget_scaling(int(self.settings["scale"].replace("%", "")) / 100)
        super().__init__()
        self.drag_and_drop_available = False
        if DND_FILES is not None:
            try:
                TkinterDnD._require(self)
                self.drag_and_drop_available = True
            except Exception:
                pass

        self.title(APP_NAME)
        self.geometry("1000x650")
        self.minsize(800, 500)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.settings_window = None
        self.sidebar_collapsed = False
        self.current_page = None
        self.page_instances = {}
        self.translation = TRANSLATIONS[self.settings["language"]]

        self._create_sidebar()
        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.grid(
            row=0, column=1, padx=(0, 10), pady=(10, 15), sticky="nsew"
        )
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        # The welcome screen is the initial view, not a sidebar destination.
        self.show_page("home")

    # Purpose: Create sidebar.
    def _create_sidebar(self) -> None:
        self.expanded_sidebar_width = self._sidebar_width_for_language()
        self.sidebar = ctk.CTkFrame(
            self, width=self.expanded_sidebar_width, corner_radius=12
        )
        self.sidebar.grid(row=0, column=0, padx=10, pady=(10, 15), sticky="ns")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_columnconfigure(0, weight=1)
        self.sidebar.grid_rowconfigure(6, weight=1)

        sidebar_background = self.sidebar.cget("fg_color")
        sidebar_corner_radius = self.sidebar.cget("corner_radius")
        self.sidebar_header = ctk.CTkFrame(
            self.sidebar,
            height=46,
            fg_color=sidebar_background,
            corner_radius=sidebar_corner_radius,
        )
        self.sidebar_header.grid(row=0, column=0, sticky="ew")
        self.sidebar_header.grid_propagate(False)
        self.sidebar_header.grid_columnconfigure(1, weight=1)
        self.collapse_image = ctk.CTkImage(
            light_image=Image.open(ASSETS_DIR / "ui_sidebar.png"),
            dark_image=Image.open(ASSETS_DIR / "ui_sidebar.png"),
            size=(26, 26),
        )
        self.collapse_button = ctk.CTkButton(
            self.sidebar_header,
            text="",
            image=self.collapse_image,
            width=40,
            height=34,
            corner_radius=5,
            fg_color=SIDEBAR_BLUE,
            hover_color=SIDEBAR_BLUE_HOVER,
            command=self.toggle_sidebar,
        )
        self.collapse_button.grid(row=0, column=1, padx=(4, 6), pady=5, sticky="e")
        self.brand_label = ctk.CTkLabel(
            self.sidebar_header,
            text=APP_NAME,
            text_color="white",
            font=(FONT_BODY, FONT_SIZES["body"], "bold"),
            anchor="w",
        )
        self.brand_label.grid(row=0, column=0, padx=(10, 4), pady=5, sticky="w")

        icon_files = {
            "fleet": "home.png",
            "checklists": "clipboard.png",
            "flight_data": "servers.png",
            "media": "cam-recorder.png",
            "telemetry": "antenna.png",
            "settings": "settings.png",
        }
        self._sidebar_images = {}
        self._sidebar_white_images = {}
        for key, filename in icon_files.items():
            source = Image.open(ASSETS_DIR / filename).convert("RGBA")
            alpha = source.getchannel("A")
            black_icon = Image.new("RGBA", source.size, (20, 20, 20, 255))
            black_icon.putalpha(alpha)
            white_icon = Image.new("RGBA", source.size, (255, 255, 255, 255))
            white_icon.putalpha(alpha)
            self._sidebar_images[key] = ctk.CTkImage(
                light_image=black_icon, dark_image=white_icon, size=(26, 26)
            )
            self._sidebar_white_images[key] = ctk.CTkImage(
                light_image=white_icon, dark_image=white_icon, size=(26, 26)
            )

        self._sidebar_buttons = {}
        self._sidebar_default_colors = {}
        menu_items = (
            ("fleet", "B1", "fleet"),
            ("checklists", "B2", "checklists"),
            ("flight_data", "B3", "flight_data"),
            ("media", "B4", "media"),
            ("telemetry", "B5", "telemetry"),
        )
        for row, (key, label_key, page_key) in enumerate(menu_items, start=1):
            label = self.translation[label_key]
            button = ctk.CTkButton(
                self.sidebar,
                text=label,
                image=self._sidebar_images[key],
                anchor="w",
                height=40,
                command=lambda page=page_key: self.show_page(page),
            )
            button.grid(row=row, column=0, padx=8, pady=(6, 0), sticky="ew")
            self._sidebar_buttons[key] = (button, label)
            self._sidebar_default_colors[key] = {
                name: button.cget(name)
                for name in ("fg_color", "hover_color", "text_color")
            }

        settings_button = ctk.CTkButton(
            self.sidebar,
            text=self.translation["B6"],
            image=self._sidebar_images["settings"],
            anchor="w",
            height=40,
            command=self.open_settings,
        )
        settings_button.grid(row=7, column=0, padx=8, pady=8, sticky="sew")
        self._sidebar_buttons["settings"] = (settings_button, self.translation["B6"])
        self._sidebar_default_colors["settings"] = {
            name: settings_button.cget(name)
            for name in ("fg_color", "hover_color", "text_color")
        }

    # Purpose: Manage width for language.
    def _sidebar_width_for_language(self) -> int:
        labels = [TRANSLATIONS[self.settings["language"]][f"B{i}"] for i in range(1, 7)]
        longest_label = max(map(len, labels))
        # Give longer translations room so sidebar labels remain readable.
        return max(220, min(300, 150 + longest_label * 7))

    # Purpose: Toggle sidebar.
    def toggle_sidebar(self) -> None:
        self.sidebar_collapsed = not self.sidebar_collapsed
        self.sidebar.configure(
            width=68 if self.sidebar_collapsed else self.expanded_sidebar_width
        )
        if self.sidebar_collapsed:
            self.brand_label.grid_remove()
        else:
            self.brand_label.grid()
        for key, (button, label) in self._sidebar_buttons.items():
            button.configure(
                text="" if self.sidebar_collapsed else label,
                image=(
                    self._sidebar_white_images[key]
                    if self.sidebar_collapsed
                    else self._sidebar_images[key]
                ),
                anchor="center" if self.sidebar_collapsed else "w",
                width=50 if self.sidebar_collapsed else self.expanded_sidebar_width - 16,
                height=50 if self.sidebar_collapsed else 40,
                **(
                    {
                        "fg_color": SIDEBAR_BLUE,
                        "hover_color": SIDEBAR_BLUE_HOVER,
                        "text_color": "white",
                    }
                    if self.sidebar_collapsed
                    else self._sidebar_default_colors[key]
                ),
            )

    # Purpose: Show page.
    def show_page(self, page_key: str) -> None:
        page_types = {
            "home": HomePage,
            "fleet": FleetPage,
            "checklists": ChecklistsPage,
            "flight_data": FlightDataPage,
            "media": MediaPage,
            "telemetry": TelemetryPage,
        }
        if page_key not in page_types:
            return
        previous_page = self.current_page
        page = self.page_instances.get(page_key)
        is_new_page = page is None
        try:
            if page is None:
                page = page_types[page_key](self.content)
            refresh = getattr(page, "refresh", None)
            if refresh is not None:
                refresh()
        except Exception as error:
            if is_new_page and page is not None:
                page.destroy()
            show_message(
                self,
                f"{page_key.replace('_', ' ').title()} could not be opened",
                str(error),
                kind="error",
            )
            return

        if previous_page is not None and previous_page is not page:
            previous_page.grid_forget()
        if is_new_page:
            self.page_instances[page_key] = page
        self.current_page = page
        page.grid(row=0, column=0, sticky="nsew")

    # Purpose: Change language.
    def change_language(self, language: str) -> None:
        if language not in TRANSLATIONS:
            return
        self.settings["language"] = language
        self.translation = TRANSLATIONS[language]
        self.expanded_sidebar_width = self._sidebar_width_for_language()
        if not self.sidebar_collapsed:
            self.sidebar.configure(width=self.expanded_sidebar_width)
        save_settings(self.settings)

        labels = {
            "fleet": self.translation["B1"],
            "checklists": self.translation["B2"],
            "flight_data": self.translation["B3"],
            "media": self.translation["B4"],
            "telemetry": self.translation["B5"],
            "settings": self.translation["B6"],
        }
        for key, label in labels.items():
            button, _ = self._sidebar_buttons[key]
            self._sidebar_buttons[key] = (button, label)
            button.configure(text="" if self.sidebar_collapsed else label)

        home_page = self.page_instances.get("home")
        if home_page is not None:
            home_page.set_language(self.translation)
        if self.settings_window is not None and self.settings_window.winfo_exists():
            self.settings_window.refresh_language(self.translation)
            self.settings_window.language_select.set_title(language)

    # Purpose: Change appearance.
    def change_appearance(self, appearance: str) -> None:
        ctk.set_appearance_mode(appearance)
        self.settings["appearance"] = appearance
        save_settings(self.settings)

    # Purpose: Change scaling.
    def change_scaling(self, scale: str) -> None:
        ctk.set_widget_scaling(int(scale.replace("%", "")) / 100)
        self.settings["scale"] = scale
        save_settings(self.settings)

    # Purpose: Reset settings.
    def reset_settings(self) -> None:
        self.change_language(DEFAULT_SETTINGS["language"])
        self.change_appearance(DEFAULT_SETTINGS["appearance"])
        self.change_scaling(DEFAULT_SETTINGS["scale"])
        if self.settings_window is not None and self.settings_window.winfo_exists():
            self.settings_window.language_select.set_title(DEFAULT_SETTINGS["language"])
            self.settings_window.appearance_select.set_title(DEFAULT_SETTINGS["appearance"])
            self.settings_window.scaling_select.set_title(DEFAULT_SETTINGS["scale"])

    # Purpose: Open settings.
    def open_settings(self) -> None:
        if self.settings_window is None or not self.settings_window.winfo_exists():
            self.settings_window = SettingsWindow(self)
        else:
            self.settings_window.deiconify()
            self.settings_window.state("normal")
            self.settings_window.lift()


if __name__ == "__main__":
    app = PAL_9000()
    try:
        app.mainloop()
    except KeyboardInterrupt:
        app.destroy()
