"""Shared configuration, selectors, reusable UI components, PDF viewing, and plotting."""

# Function overview
# +---------------------------------------------+----------------------------------------------------------------------+
# | Function                                    | Purpose                                                              |
# +---------------------------------------------+----------------------------------------------------------------------+
# | icon_image(...)                             | Return a white icon cropped from its transparent source artwork.     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | theme_color(...)                             | Select a color for the active appearance mode.                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | media_thumbnail(...)                        | Create a centered, aspect-preserving gallery preview.                |
# +---------------------------------------------+----------------------------------------------------------------------+
# | _display_scaling(...)                        | Get the display scale used by popup geometry.                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | AccordionSection.__init__(...)              | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | AccordionSection.expanded(...)              | Return whether this section is expanded.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | AccordionSection.toggle(...)                | Toggle toggle.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | UploadDropZone.__init__(...)                | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | UploadDropZone._choose_file(...)            | Open the file chooser from a click or keyboard action.              |
# +---------------------------------------------+----------------------------------------------------------------------+
# | UploadDropZone._on_pointer_enter(...)        | Highlight the upload area on pointer entry.                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | UploadDropZone._on_pointer_leave(...)        | Restore the upload area border on pointer exit.                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | MasonryGallery.__init__(...)                 | Store media and prepare the responsive waterfall layout.            |
# +---------------------------------------------+----------------------------------------------------------------------+
# | MasonryGallery._schedule_render(...)         | Debounce gallery reflow while its viewport is resized.              |
# +---------------------------------------------+----------------------------------------------------------------------+
# | MasonryGallery._aspect_ratio(...)            | Read image proportions or choose a landscape video tile.            |
# +---------------------------------------------+----------------------------------------------------------------------+
# | MasonryGallery._render(...)                  | Place media cards into balanced, responsive gallery columns.        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector.__init__(...)             | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector.set_items(...)            | Replace the menu item provider.                                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector.set_title(...)            | Set title.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector.toggle(...)               | Toggle toggle.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector.open(...)                 | Open open.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._add_panel(...)           | Add panel.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._row_enter(...)            | Highlight a row and open or switch its submenu.                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._row_leave(...)            | Restore a row after the pointer leaves it.                            |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._clear_row_hover(...)      | Clear hover after checking the row and its submenu.                  |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._activate(...)            | Manage activate.                                                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._run_command(...)          | Run a menu command after its popup closes.                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._remove_panels(...)       | Remove panels.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._resize_popup(...)        | Manage popup.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._bind_outside_click(...)  | Bind outside click.                                                  |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._handle_global_click(...) | Handle global click.                                                 |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._schedule_close(...)       | Schedule closure after the pointer leaves the menu.                  |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector._cancel_close(...)         | Cancel delayed menu closure.                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | CascadingSelector.close(...)                | Close close.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | _number(...)                                | Manage number.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | split_column(...)                           | Split column.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | identify_time(...)                          | Identify time.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas.__init__(...)                    | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas.set_series(...)                  | Set series.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas._bounds(...)                     | Manage bounds.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas.draw(...)                        | Draw draw.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas._start_pan(...)                  | Start pan.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas._pan(...)                        | Pan pan.                                                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas._zoom(...)                       | Zoom zoom.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas._zoom_linux(...)                 | Zoom linux.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas._apply_zoom(...)                 | Manage zoom.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PlotCanvas._hover(...)                      | Manage hover.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | DatasetPlots.__init__(...)                  | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | DatasetPlots._update_main(...)              | Update main.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer.__init__(...)                     | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._set_actions_enabled(...)        | Enable or disable PDF actions.                                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer.fit_width_viewer_height(...)      | Size a viewer for a fraction of its fitted-width pages.             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._get_page_aspect_ratio(...)       | Cache the tallest page's height-to-width ratio.                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer.show_message(...)                 | Show message.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer.load_pdf(...)                     | Load pdf.                                                            |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._set_fit_mode(...)                | Set fit mode.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._zoom_by(...)                     | Zoom by.                                                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._update_zoom_label(...)           | Update zoom label.                                                   |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._on_resize(...)                   | Handle the resize event.                                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._render_after_resize(...)         | Render after resize.                                                 |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._render_pdf(...)                  | Render pdf.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer._clear(...)                       | Clear clear.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | PDFViewer.destroy(...)                      | Release pending work and rendered page widgets.                      |
# +---------------------------------------------+----------------------------------------------------------------------+


from pathlib import Path
from Translations import TRANSLATIONS
import customtkinter as ctk
from PIL import Image, ImageOps
from dataclasses import dataclass, field
from typing import Callable
import tkinter as tk
import math


# ===== config =====

APP_ROOT = Path(__file__).resolve().parent.parent.parent
ASSETS_DIR = APP_ROOT / "assets"
SETTINGS_FILE = APP_ROOT / "Settings.txt"
APP_DATA_DIR = APP_ROOT / "Data"
CHECKLIST_CATALOG_FILE = APP_DATA_DIR / "checklists.json"
CHECKLIST_DOCUMENTS_DIR = APP_DATA_DIR / "Checklists"
FLEET_CATALOG_FILE = APP_DATA_DIR / "fleet.json"
MEDIA_CATALOG_FILE = APP_DATA_DIR / "media.json"
MEDIA_DOCUMENTS_DIR = APP_DATA_DIR / "Media"
FLIGHT_DATA_CATALOG_FILE = APP_DATA_DIR / "flight_data.json"
FLIGHT_DATA_DOCUMENTS_DIR = APP_DATA_DIR / "FlightData"

APP_NAME = "PAL 9000"
VERSION = "V 1.0.0"
RELEASE_DATE = "27.09.2026"
DEVELOPER_NAME = "Nikolas Rohr"
GITHUB_URL = "https://www.github.com"

LANGUAGES = tuple(TRANSLATIONS)
APPEARANCE_MODES = ("Light", "Dark", "System")
SCALING_OPTIONS = ("80%", "90%", "100%", "110%", "120%")

DEFAULT_SETTINGS = {
    "language": "English",
    "appearance": "Dark",
    "scale": "100%",
}


# ===== ui_components =====

BACKGROUND = ("#F2F4F7", "#242424")
SURFACE = ("#FFFFFF", "#2B2B2B")
SURFACE_ALT = ("#F7F9FB", "#333333")
BLUE = ("#1F6AA5", "#2D80B8")
BLUE_HOVER = ("#185781", "#246B99")
TEXT = ("#202833", "#F2F5F8")
MUTED = ("#5F6B7A", "#A6B0BF")
BORDER = ("#D5DAE2", "#414B59")
ERROR = ("#B42318", "#F97066")
SUCCESS = ("#147D45", "#2FB171")
WARNING = ("#9B5A09", "#D9A441")
GRID = ("#D6DCE3", "#444C57")

SPACE_1 = 4
SPACE_2 = 8
SPACE_3 = 12
SPACE_4 = 16
SPACE_6 = 24
SPACE_8 = 32
PAGE_GUTTER = SPACE_6

FONT_BODY = "Aptos"
FONT_DISPLAY = "Aptos Display"
FONT_SIZES = {
    "page_title": 28,
    "section_title": 20,
    "body": 15,
    "supporting": 13,
    "status": 13,
}


# Purpose: Select a color for the active appearance mode.
def theme_color(color: str | tuple[str, str]) -> str:
    """Resolve a CustomTkinter light/dark color pair for Tk-only widgets."""
    if isinstance(color, tuple):
        return color[0] if ctk.get_appearance_mode() == "Light" else color[1]
    return color

_ICON_FILES = {
    "sidebar": "ui_sidebar.png",
    "chevron": "ui_chevron.png",
    "plus": "ui_plus.png",
    "download": "ui_download.png",
    "trash": "ui_trash.png",
    "edit": "ui_edit.png",
    "back": "ui_back.png",
}
_ICON_CACHE: dict[tuple[str, int, bool], ctk.CTkImage] = {}


# Purpose: Return a white icon cropped from its transparent source artwork.
def icon_image(name: str, size: int, *, rotated: bool = False) -> ctk.CTkImage:
    """Return a white icon cropped from its transparent source artwork."""
    key = (name, size, rotated)
    if key not in _ICON_CACHE:
        source_path = Path(ASSETS_DIR) / _ICON_FILES[name]
        source = Image.open(source_path).convert("RGBA")
        if rotated:
            source = source.rotate(180, expand=False)
        _ICON_CACHE[key] = ctk.CTkImage(
            light_image=source,
            dark_image=source,
            size=(size, size),
        )
    return _ICON_CACHE[key]


# Purpose: Create a centered, aspect-preserving gallery preview.
def media_thumbnail(path: str | Path, size: tuple[int, int]) -> ctk.CTkImage:
    """Fit the complete photo inside a neutral, fixed-size preview area."""
    with Image.open(path) as source:
        photo = ImageOps.contain(
            source.convert("RGB"),
            size,
            method=Image.Resampling.LANCZOS,
        )
    background = theme_color(BACKGROUND)
    canvas = Image.new("RGB", size, background)
    offset = ((size[0] - photo.width) // 2, (size[1] - photo.height) // 2)
    canvas.paste(photo, offset)
    return ctk.CTkImage(light_image=canvas, dark_image=canvas, size=size)


# Purpose: Get the display scale used by popup geometry.
def _display_scaling(widget) -> float:
    try:
        return max(1.0, widget.winfo_fpixels("1i") / 96.0)
    except (AttributeError, tk.TclError, ZeroDivisionError):
        return 1.0


class AccordionSection(ctk.CTkFrame):
    """A titled panel with adjacent add and collapse controls."""

    # Purpose: Initialize this component and its state.
    def __init__(self, master, title: str, *, on_add=None, expanded: bool = True,
                 height: int | None = None):
        super().__init__(
            master,
            fg_color=SURFACE,
            corner_radius=10,
            border_width=1,
            border_color=BORDER,
        )
        self._expanded = expanded
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        if height is not None:
            self.configure(height=height)

        self.header = ctk.CTkFrame(self, fg_color="transparent", height=48, corner_radius=0)
        # Keep the title inset, while letting the rightmost control finish at
        # the panel's inside edge so controls align with the visible outline.
        self.header.grid(
            row=0, column=0, padx=(12, SPACE_4), pady=(SPACE_2, SPACE_2), sticky="ew"
        )
        self.header.grid_propagate(False)
        self.header.grid_columnconfigure(0, weight=1)
        self.title_label = ctk.CTkLabel(
            self.header,
            text=title,
            font=("Aptos", 16),
            text_color=TEXT,
            anchor="w",
        )
        self.title_label.grid(row=0, column=0, padx=(4, 10), sticky="ew")

        toggle_column = 1
        if on_add is not None:
            self.add_button = ctk.CTkButton(
                self.header,
                text="",
                image=icon_image("plus", 19),
                width=36,
                height=36,
                corner_radius=8,
                fg_color=BLUE,
                hover_color=BLUE_HOVER,
                command=on_add,
            )
            self.add_button.grid(row=0, column=1, padx=(0, SPACE_2), sticky="e")
            toggle_column = 2
        self.toggle_button = ctk.CTkButton(
            self.header,
            text="",
            image=icon_image("chevron", 17, rotated=not expanded),
            width=36,
            height=36,
            corner_radius=8,
            fg_color=BLUE,
            hover_color=BLUE_HOVER,
            command=self.toggle,
        )
        self.toggle_button.grid(row=0, column=toggle_column, sticky="e")

        self.content = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        self.content.grid(row=1, column=0, padx=12, pady=(6, 12), sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        if not expanded:
            self.content.grid_remove()

    # Purpose: Return whether this section is expanded.
    @property
    def expanded(self) -> bool:
        return self._expanded

    # Purpose: Toggle toggle.
    def toggle(self) -> None:
        self._expanded = not self._expanded
        if self._expanded:
            self.content.grid()
        else:
            self.content.grid_remove()
        self.toggle_button.configure(
            image=icon_image("chevron", 17, rotated=not self._expanded)
        )


class UploadDropZone(ctk.CTkFrame):
    """A clickable file picker and drag-and-drop target without a plus button."""

    # Purpose: Initialize this component and its state.
    def __init__(self, master, label: str, command, *, height: int = 90):
        super().__init__(
            master,
            fg_color=BACKGROUND,
            corner_radius=12,
            border_width=1,
            border_color=BORDER,
            height=height,
        )
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_propagate(False)
        self.label = ctk.CTkLabel(
            self,
            text=label,
            font=(FONT_BODY, FONT_SIZES["body"]),
            text_color=TEXT,
            justify="center",
            wraplength=700,
        )
        self.label.grid(row=0, column=0, padx=14, pady=8, sticky="nsew")
        self._file_command = command
        self.configure(cursor="hand2")
        # Put Tk's supported focus option on the frame's actual Canvas widget.
        self._canvas.configure(takefocus=True)
        self.label.configure(cursor="hand2")
        for widget in (self, self.label):
            widget.bind("<Button-1>", self._choose_file)
            widget.bind("<Enter>", self._on_pointer_enter, add="+")
            widget.bind("<Leave>", self._on_pointer_leave, add="+")
        self.bind("<Button-1>", lambda _event: self._canvas.focus_set(), add="+")
        self.label.bind("<Button-1>", lambda _event: self._canvas.focus_set(), add="+")
        self._canvas.bind("<Return>", self._choose_file)
        self._canvas.bind("<space>", self._choose_file)

    # Purpose: Open the file chooser when the upload area is activated.
    def _choose_file(self, _event=None):
        self._file_command()
        return "break"

    # Purpose: Highlight the upload area while the pointer is over it.
    def _on_pointer_enter(self, _event=None):
        self.configure(border_color=BLUE)

    # Purpose: Restore the upload border after the pointer leaves.
    def _on_pointer_leave(self, _event=None):
        self.configure(border_color=BORDER)


class MasonryGallery(ctk.CTkFrame):
    """Responsive, aspect-preserving media tiles arranged in a waterfall grid."""

    # Purpose: Store gallery records and configure responsive layout state.
    def __init__(self, master, records, resolve_file, selected_ids, on_toggle):
        super().__init__(master, fg_color="transparent")
        self.records = list(records)
        self.resolve_file = resolve_file
        self.selected_ids = selected_ids
        self.on_toggle = on_toggle
        self.card_widgets = {}
        self._resize_job = None
        self._rendered_width = 0
        self.bind("<Configure>", self._schedule_render, add="+")
        self.after_idle(self._render)

    # Purpose: Debounce gallery redraws while its viewport is being resized.
    def _schedule_render(self, event):
        # CTkFrame.bind forwards Configure events from its internal canvas.
        if self.winfo_width() <= 2:
            return
        scale = self._apply_widget_scaling(1) * _display_scaling(self)
        current_width = round(self.winfo_width() / scale)
        if abs(current_width - self._rendered_width) < 8:
            return
        if self._resize_job is not None:
            self.after_cancel(self._resize_job)
        self._resize_job = self.after(120, self._render)

    # Purpose: Read the source image ratio, using a landscape tile for videos and failures.
    def _aspect_ratio(self, record):
        if record.get("kind") == "Videos":
            return 1.5
        try:
            with Image.open(self.resolve_file(record)) as source:
                width, height = source.size
            return width / height if width and height else 1.5
        except (OSError, ValueError, ZeroDivisionError):
            return 1.5

    # Purpose: Build balanced columns with image-sized previews for the current viewport.
    def _render(self):
        self._resize_job = None
        scale = self._apply_widget_scaling(1) * _display_scaling(self)
        viewport_width = max(1, round(self.winfo_width() / scale))
        if viewport_width <= 10 or viewport_width == self._rendered_width:
            return
        self._rendered_width = viewport_width
        for child in self.winfo_children():
            child.destroy()
        self.card_widgets.clear()

        gap = SPACE_2
        column_count = max(1, min(6, (viewport_width + gap) // 220))
        column_width = max(120, (viewport_width - gap * (column_count - 1)) // column_count)
        columns = []
        column_heights = [0] * column_count
        for column in range(column_count):
            self.grid_columnconfigure(column, weight=1, uniform="masonry")
            frame = ctk.CTkFrame(self, fg_color="transparent")
            frame.grid(
                row=0,
                column=column,
                padx=(0, gap if column < column_count - 1 else 0),
                sticky="new",
            )
            columns.append(frame)

        for record in self.records:
            column = min(range(column_count), key=column_heights.__getitem__)
            preview_width = max(88, column_width - 2 * SPACE_2)
            ratio = max(0.45, min(2.4, self._aspect_ratio(record)))
            preview_height = max(120, min(360, round(preview_width / ratio)))
            name = record.get("file_name", "Untitled media")
            line_capacity = max(14, int((preview_width - SPACE_2) / 7.5))
            caption_height = min(60, max(40, math.ceil(len(name) / line_capacity) * 20))
            card_height = preview_height + caption_height + 28

            card = ctk.CTkFrame(
                columns[column],
                fg_color=SURFACE,
                corner_radius=10,
                border_width=1,
                border_color=BORDER,
                height=card_height,
            )
            card.pack(fill="x", pady=(0, gap))
            card.pack_propagate(False)
            preview = ctk.CTkFrame(
                card, fg_color=BACKGROUND, corner_radius=7, height=preview_height
            )
            preview.pack(fill="x", padx=SPACE_2, pady=(SPACE_2, SPACE_1))
            preview.pack_propagate(False)

            if record.get("kind") == "Videos":
                ctk.CTkLabel(
                    preview,
                    text="MP4 VIDEO",
                    text_color=MUTED,
                    font=(FONT_BODY, FONT_SIZES["supporting"], "bold"),
                ).pack(expand=True)
            else:
                try:
                    image = media_thumbnail(
                        self.resolve_file(record),
                        (preview_width, max(1, preview_height - SPACE_4)),
                    )
                    image_label = ctk.CTkLabel(preview, text="", image=image)
                    image_label.image = image
                    image_label.pack(expand=True)
                except (OSError, ValueError):
                    ctk.CTkLabel(
                        preview,
                        text="Preview unavailable",
                        text_color=MUTED,
                        font=(FONT_BODY, FONT_SIZES["supporting"]),
                    ).pack(expand=True)

            ctk.CTkLabel(
                card,
                text=name,
                text_color=TEXT,
                wraplength=preview_width,
                height=caption_height,
                justify="left",
                anchor="w",
                font=(FONT_BODY, FONT_SIZES["supporting"]),
            ).pack(fill="x", padx=SPACE_2, pady=(0, SPACE_2))
            selected = ctk.BooleanVar(value=record.get("id") in self.selected_ids)
            ctk.CTkCheckBox(
                card,
                text="",
                variable=selected,
                width=20,
                height=20,
                checkbox_width=18,
                checkbox_height=18,
                fg_color=BLUE,
                hover_color=BLUE_HOVER,
                border_color=BORDER,
                checkmark_color="white",
                command=lambda item=record, value=selected: self.on_toggle(item, value),
            ).place(relx=1.0, x=-SPACE_2, y=SPACE_2, anchor="ne")
            self.card_widgets[record["id"]] = (card, selected)
            column_heights[column] += card_height + gap


# ===== cascading_menu =====

MENU_WIDTH = 248
ROW_HEIGHT = 34
MENU_BACKGROUND = SURFACE
MENU_HOVER = ("#E6F2FA", "#16436B")
MENU_BORDER = BORDER
POPUP_GUTTER = 8
MENU_CONTENT_INSET = 12
PANEL_FRAME_WIDTH = MENU_WIDTH + 24  # room for CTkScrollableFrame's scrollbar
PANEL_STEP = PANEL_FRAME_WIDTH
MENU_MAX_HEIGHT = 360
MENU_ROW_AREA = PANEL_FRAME_WIDTH - 38


@dataclass
class MenuItem:
    label: str
    command: Callable[[], None] | None = None
    children: list["MenuItem"] = field(default_factory=list)
    enabled: bool = True
    shortcut: str = ""
    icon: object | None = None
    separator: bool = False
    update_title: bool = False


class CascadingSelector(ctk.CTkFrame):
    """A compact selector whose nested choices open as side-by-side menus.

    Each level lives in a borderless window sized to that menu panel. Clicking
    outside or pressing Escape closes the complete menu tree; clicking the
    selector toggles it.
    """

    # Purpose: Initialize this component and its state.
    def __init__(self, master, title: str, item_provider: Callable[[], list[MenuItem]],
                 *, width: int = 180, trigger_color=BLUE,
                 trigger_hover_color=BLUE_HOVER, trigger_text_color=TEXT):
        super().__init__(master, fg_color="transparent", width=width, height=30)
        self.grid_propagate(False)
        self.item_provider = item_provider
        self.title = title
        self.popup = None
        self.popup_windows = []
        self.panels = []
        self._close_job = None
        self._outside_click_id = None
        self._outside_click_root = None
        self.bind("<Unmap>", lambda _event: self.close(), add="+")
        self.button = ctk.CTkButton(
            self,
            text=title,
            image=icon_image("chevron", 15),
            compound="right",
            anchor="w",
            width=width,
            height=30,
            corner_radius=5,
            fg_color=trigger_color,
            hover_color=trigger_hover_color,
            text_color=trigger_text_color,
            command=self.toggle,
        )
        self.button.grid(row=0, column=0, sticky="nsew")

    # Purpose: Set title.
    def set_title(self, title: str):
        self.title = title
        self.button.configure(text=title)

    # Purpose: Replace the menu item provider.
    def set_items(self, item_provider: Callable[[], list[MenuItem]]):
        self.item_provider = item_provider

    # Purpose: Toggle toggle.
    def toggle(self):
        if self.popup is not None and self.popup.winfo_exists():
            self.close()
        else:
            self.open()

    # Purpose: Open open.
    def open(self):
        self.close()
        items = self.item_provider() or [MenuItem("No items available", enabled=False)]
        self.anchor_x = self.button.winfo_rootx()
        anchor_y = self.button.winfo_rooty() + self.button.winfo_height()
        screen_h = self.winfo_screenheight()
        content_height = sum(9 if item.separator else ROW_HEIGHT for item in items)
        root_height = min(
            MENU_MAX_HEIGHT,
            max(72, content_height + 2 * MENU_CONTENT_INSET + 2),
        )
        scale = self._apply_widget_scaling(1) * _display_scaling(self)
        root_height_px = root_height * scale
        minimum_top = 4 + round(POPUP_GUTTER * scale)
        self._root_screen_y = max(
            minimum_top,
            min(anchor_y, screen_h - root_height_px - POPUP_GUTTER * scale - 8),
        )

        self._add_panel(0, items, self._root_screen_y)
        self._bind_outside_click()
        for popup in self.popup_windows:
            popup.update_idletasks()
            popup.deiconify()
            popup.lift()
        if self.popup is not None:
            self.popup.focus_force()

    # Purpose: Add a themed menu panel and its aligned item rows.
    def _add_panel(self, level: int, items: list[MenuItem], screen_y: int):
        screen_h = self.winfo_screenheight()
        content_height = sum(9 if item.separator else ROW_HEIGHT for item in items)
        height = min(MENU_MAX_HEIGHT, max(
            72, content_height + 2 * MENU_CONTENT_INSET + 2
        ))
        scale = self._apply_widget_scaling(1) * _display_scaling(self)
        height_px = height * scale
        minimum_top = 4 + round(POPUP_GUTTER * scale)
        screen_y = max(
            minimum_top,
            min(screen_y, screen_h - height_px - POPUP_GUTTER * scale - 8),
        )
        popup = ctk.CTkToplevel(self.winfo_toplevel())
        popup.overrideredirect(True)
        popup.transient(self.winfo_toplevel())
        popup.withdraw()
        popup.bind("<Escape>", lambda _event: self.close())
        popup.bind("<Enter>", lambda _event: self._cancel_close(), add="+")
        popup.bind("<Leave>", lambda _event: self._schedule_close(), add="+")
        if level == 0:
            self.popup = popup
        panel = ctk.CTkScrollableFrame(
            popup,
            width=MENU_WIDTH,
            height=height,
            corner_radius=6,
            border_width=1,
            border_color=MENU_BORDER,
            fg_color=MENU_BACKGROUND,
            scrollbar_button_color=MUTED,
            scrollbar_button_hover_color=BLUE,
        )
        panel._parent_frame.configure(width=PANEL_FRAME_WIDTH, height=height)
        panel._parent_frame.grid_propagate(False)
        panel._parent_frame.bind("<Enter>", lambda _event: self._cancel_close(), add="+")
        panel._parent_frame.bind("<Leave>", lambda _event: self._schedule_close(), add="+")
        panel.grid_columnconfigure(0, weight=1)
        top_inset = ctk.CTkFrame(
            panel, height=MENU_CONTENT_INSET, fg_color="transparent"
        )
        top_inset.grid(row=0, column=0, sticky="ew")
        top_inset.grid_propagate(False)
        rows = []
        grid_row = 1
        for item in items:
            if item.separator:
                line = ctk.CTkFrame(panel, height=1, fg_color=MENU_BORDER)
                line.grid(
                    row=grid_row, column=0, padx=(SPACE_3, SPACE_3),
                    pady=4, sticky="ew"
                )
                rows.append(None)
                grid_row += 1
                continue

            row = ctk.CTkFrame(
                panel,
                height=ROW_HEIGHT - 2,
                corner_radius=4,
                fg_color="transparent",
                cursor="hand2" if item.enabled else "arrow",
            )
            row.grid(
                row=grid_row, column=0, padx=(SPACE_2, SPACE_3),
                pady=1, sticky="ew"
            )
            row.grid_propagate(False)
            row.grid_columnconfigure(1, weight=1)
            content_color = TEXT if item.enabled else MUTED
            icon = icon_image(item.icon, 15) if isinstance(item.icon, str) else item.icon
            icon_label = ctk.CTkLabel(
                row, text="", image=icon, width=20,
                fg_color="transparent", text_color=content_color,
            )
            icon_label.grid(row=0, column=0, padx=(SPACE_1, SPACE_2), sticky="w")
            label = ctk.CTkLabel(
                row, text=item.label, anchor="w", fg_color="transparent",
                text_color=content_color, font=(FONT_BODY, FONT_SIZES["body"]),
            )
            label.grid(row=0, column=1, sticky="ew")
            shortcut = ctk.CTkLabel(
                row, text=item.shortcut, anchor="e", fg_color="transparent",
                text_color=MUTED, font=(FONT_BODY, FONT_SIZES["supporting"]),
            )
            if item.shortcut:
                shortcut.grid(row=0, column=2, padx=(SPACE_2, SPACE_2), sticky="e")
            arrow = None
            if item.children:
                arrow = ctk.CTkLabel(
                    row, text=chr(8250), width=18, fg_color="transparent",
                    text_color=MUTED, font=(FONT_BODY, 20),
                )
                arrow.grid(row=0, column=3, padx=(SPACE_1, SPACE_2), sticky="e")

            row.bind(
                "<Enter>",
                lambda _event, depth=level, node=item, source=row:
                    self._row_enter(depth, node, source),
                add="+",
            )
            row.bind(
                "<Leave>",
                lambda _event, source=row: self._row_leave(source),
                add="+",
            )
            if item.enabled:
                for widget in (row, icon_label, label, shortcut, arrow):
                    if widget is not None:
                        widget.bind(
                            "<Button-1>",
                            lambda _event, depth=level, node=item, source=row:
                                self._activate(depth, node, source),
                            add="+",
                        )
            rows.append(row)
            grid_row += 1

        bottom_inset = ctk.CTkFrame(
            panel, height=MENU_CONTENT_INSET, fg_color="transparent"
        )
        bottom_inset.grid(row=grid_row, column=0, sticky="ew")
        bottom_inset.grid_propagate(False)
        self.panels.append({
            "widget": panel, "level": level, "screen_y": screen_y,
            "height": height, "height_px": height_px,
            "buttons": rows, "parent": None, "popup": popup,
        })
        self.popup_windows.append(popup)
        self._resize_popup()
        if level > 0:
            popup.deiconify()
            popup.lift()

    # Purpose: Highlight a row and open or switch its submenu.
    def _row_enter(self, level: int, item: MenuItem, row):
        self._cancel_close()
        if not item.enabled:
            self._remove_panels(level + 1)
            return
        row.configure(fg_color=MENU_HOVER)
        for child in row.winfo_children():
            if isinstance(child, ctk.CTkLabel) and child.cget("text") == chr(8250):
                child.configure(text_color=BLUE)
        self._activate(level, item, row, hover=True)

    # Purpose: Restore a row after the pointer leaves it.
    def _row_leave(self, row):
        self._clear_row_hover(row)

    # Purpose: Clear hover after checking the row and its submenu.
    def _clear_row_hover(self, row):
        try:
            if not row.winfo_exists() or not self.popup_windows:
                return
            root = self._root()
            pointer = root.winfo_containing(root.winfo_pointerx(), root.winfo_pointery())
            while pointer is not None:
                if pointer is row:
                    return
                pointer = getattr(pointer, "master", None)
            if any(entry.get("parent") is row for entry in self.panels):
                return
            row.configure(fg_color="transparent")
            for child in row.winfo_children():
                if isinstance(child, ctk.CTkLabel) and child.cget("text") == chr(8250):
                    child.configure(text_color=MUTED)
        except Exception:
            pass

    # Purpose: Open child menus or activate a selected menu item.
    def _activate(self, level: int, item: MenuItem, source, *, hover=False):
        if hover and not item.children:
            self._remove_panels(level + 1)
            return
        existing = next(
            (entry for entry in self.panels if entry["level"] == level + 1), None
        )
        if item.children and existing is not None and existing.get("parent") is source:
            return
        self._remove_panels(level + 1)
        if item.children:
            try:
                source.update_idletasks()
                child_y = source.winfo_rooty()
            except Exception:
                child_y = self._root_screen_y
            self._add_panel(level + 1, item.children, child_y)
            self.panels[-1]["parent"] = source
        elif item.command is not None:
            if item.update_title:
                self.set_title(item.label)
            self.close()
            self.after_idle(self._run_command, item.command)
        else:
            if item.update_title:
                self.set_title(item.label)
            self.close()

    # Purpose: Run a menu command after its popup closes.
    def _run_command(self, command: Callable[[], None]):
        try:
            command()
        except Exception as error:
            from pal9000.dialogs.common import show_message
            show_message(
                self.winfo_toplevel(), "Could not open this selection",
                str(error), kind="error",
            )

    # Purpose: Remove panels.
    def _remove_panels(self, first_level: int):
        keep = []
        for entry in self.panels:
            if entry["level"] >= first_level:
                entry["widget"].destroy()
                try:
                    entry["popup"].destroy()
                except Exception:
                    pass
            else:
                keep.append(entry)
        self.panels = keep
        self.popup_windows = [entry["popup"] for entry in keep]
        self.popup = self.popup_windows[0] if self.popup_windows else None
        self._resize_popup()

    # Purpose: Manage popup.
    def _resize_popup(self):
        if not self.panels:
            return
        screen_w = self.winfo_screenwidth()
        widget_scale = self._apply_widget_scaling(1)
        dpi_scale = _display_scaling(self)
        screen_scale = widget_scale * dpi_scale
        available_width = (
            screen_w / screen_scale - 2 * POPUP_GUTTER - 2 * SPACE_2
        )
        panel_width = min(
            MENU_WIDTH,
            max(120, (available_width - len(self.panels) * 24) / len(self.panels)),
        )
        panel_width = int(panel_width)
        panel_step = panel_width + 24
        total_width = len(self.panels) * panel_step + 2 * POPUP_GUTTER
        total_width_px = total_width * screen_scale
        left = min(self.anchor_x, screen_w - total_width_px - SPACE_2)
        left = max(SPACE_1, left)
        top = min(entry["screen_y"] for entry in self.panels)
        bottom = max(entry["screen_y"] + entry["height_px"] for entry in self.panels)
        for entry in self.panels:
            entry["widget"].configure(width=panel_width)
            entry["widget"]._parent_frame.configure(
                width=panel_width + 24, height=entry["height"]
            )
            entry["widget"]._parent_frame.place(
                x=0,
                y=0,
            )
            popup = entry["popup"]
            outer = entry["widget"]._parent_frame
            popup.update_idletasks()
            # CTkScrollableFrame's visible border is drawn by _parent_frame.
            # Measure that actual frame after CustomTkinter scaling, then
            # account for CTkToplevel's separate window scaling. This keeps
            # the popup bounds exactly aligned with the bordered menu panel.
            window_scale = popup._get_window_scaling()
            popup_width = max(1, round(outer.winfo_reqwidth() / window_scale))
            popup_height = max(1, round(outer.winfo_reqheight() / window_scale))
            x = left + round((POPUP_GUTTER + entry["level"] * panel_step) * screen_scale)
            popup.geometry(f"{popup_width}x{popup_height}+{x}+{entry['screen_y']}")

    # Purpose: Schedule closure after the pointer leaves the menu.
    def _schedule_close(self):
        self._cancel_close()
        try:
            self._close_job = self.after(
                150,
                lambda: (setattr(self, "_close_job", None), self.close()),
            )
        except Exception:
            self._close_job = None

    # Purpose: Cancel delayed menu closure.
    def _cancel_close(self):
        if self._close_job is not None:
            try:
                self.after_cancel(self._close_job)
            except Exception:
                pass
            self._close_job = None

    # Purpose: Bind outside click.
    def _bind_outside_click(self):
        if self._outside_click_id is not None:
            return
        self._outside_click_root = self._root()
        # CustomTkinter deliberately blocks bind_all on widgets. Use Tk's
        # implementation on the root so a click anywhere in the app dismisses
        # this popup, without changing bindings on individual controls.
        self._outside_click_id = tk.Misc.bind_all(
            self._outside_click_root, "<ButtonPress-1>",
            self._handle_global_click, add="+"
        )

    # Purpose: Handle global click.
    def _handle_global_click(self, event):
        if self.popup is None:
            return
        # Clicking the trigger should use its regular command to toggle shut.
        widget = event.widget
        while widget is not None:
            if widget is self:
                return
            widget = getattr(widget, "master", None)
        try:
            if event.widget.winfo_toplevel() in self.popup_windows:
                return
        except Exception:
            pass
        self.close()

    # Purpose: Close close.
    def close(self):
        self._cancel_close()
        popups = list(self.popup_windows)
        self.popup = None
        self.popup_windows = []
        self.panels = []
        if self._outside_click_id is not None:
            try:
                tk.Misc._unbind(
                    self._outside_click_root,
                    ("bind", "all", "<ButtonPress-1>"),
                    self._outside_click_id,
                )
            except Exception:
                pass
            self._outside_click_id = None
            self._outside_click_root = None
        for popup in popups:
            try:
                if popup.winfo_exists():
                    popup.destroy()
            except Exception:
                pass


# ===== plot_view =====

PALETTE = ("#5DADE2", "#F5B041", "#58D68D", "#EC7063", "#AF7AC5", "#48C9B0")


# Purpose: Manage number.
def _number(value):
    try:
        number = float(str(value).strip())
        return number if math.isfinite(number) else None
    except (TypeError, ValueError):
        return None


# Purpose: Split column.
def split_column(label):
    label = str(label).strip()
    # Common logger headers include "Altitude (m)" and "Altitude [m]".
    for left, right in (("(", ")"), ("[", "]")):
        if label.endswith(right) and left in label:
            name, unit = label.rsplit(left, 1)
            return name.strip(), unit[:-1].strip()
    return label, ""


# Purpose: Identify time.
def identify_time(columns):
    for column in columns:
        name, unit = split_column(column)
        if "time" in name.casefold() or unit.casefold() in {"s", "sec", "seconds"}:
            return column
    return columns[0] if columns else None


class PlotCanvas(tk.Canvas):
    # Purpose: Initialize this component and its state.
    def __init__(self, master, *, height=260, **kwargs):
        super().__init__(master, height=height, background=theme_color(SURFACE),
                         highlightthickness=0, **kwargs)
        self.series = []
        self.title = ""
        self.x_label = "Time"
        self.view = None
        self.drag_origin = None
        self.bind("<Configure>", lambda _event: self.draw())
        self.bind("<Motion>", self._hover)
        self.bind("<Leave>", lambda _event: self.delete("hover"))
        self.bind("<ButtonPress-1>", self._start_pan)
        self.bind("<B1-Motion>", self._pan)
        self.bind("<MouseWheel>", self._zoom)
        self.bind("<Button-4>", self._zoom_linux)
        self.bind("<Button-5>", self._zoom_linux)

    # Purpose: Set series.
    def set_series(self, series, title="", x_label="Time"):
        self.series = [item for item in series if item.get("points")]
        self.title, self.x_label = title, x_label
        self.view = None
        self.draw()

    # Purpose: Manage bounds.
    def _bounds(self):
        all_points = [p for s in self.series for p in s["points"]]
        if not all_points:
            return None
        xs = [p[0] for p in all_points]
        ys = [p[1] for p in all_points]
        if self.view:
            return self.view
        return (min(xs), max(xs), min(ys), max(ys))

    # Purpose: Draw draw.
    def draw(self):
        self.delete("all")
        w, h = max(100, self.winfo_width()), max(80, self.winfo_height())
        multiple_units = len({item.get("unit", "") for item in self.series}) > 1
        unit_count = len({item.get("unit", "") for item in self.series})
        right_padding = 30 + max(0, unit_count - 1) * 42 if multiple_units else 24
        left, right, top, bottom = 58, w - right_padding, 26, h - 42
        bounds = self._bounds()
        if not bounds:
            self.create_text(w/2, h/2, text="No numeric data to plot", fill=theme_color(MUTED))
            return
        xmin, xmax, ymin, ymax = bounds
        if xmax == xmin: xmax = xmin + 1
        if ymax == ymin: ymax = ymin + 1
        self._plot_rect = (left, top, right, bottom)
        self._bounds_cache = (xmin, xmax, ymin, ymax)
        self.create_text(left, 9, text=self.title, fill=theme_color(TEXT), anchor="nw", font=(FONT_BODY, 10, "bold"))
        units = list(dict.fromkeys(item.get("unit", "") for item in self.series))
        unit_ranges = {}
        for unit in units:
            unit_values = [y for item in self.series if item.get("unit", "") == unit
                           for _, y in item["points"]]
            lo, hi = min(unit_values), max(unit_values)
            if lo == hi: hi = lo + 1
            unit_ranges[unit] = (lo, hi)
        primary_unit = units[0] if units else ""
        primary_min, primary_max = unit_ranges.get(primary_unit, (ymin, ymax))
        self._unit_ranges = unit_ranges
        self._multiple_units = len(units) > 1
        self._axis_units = units
        for i in range(5):
            y = top + i * (bottom-top)/4
            value = primary_max - i*(primary_max-primary_min)/4
            self.create_line(left, y, right, y, fill=theme_color(GRID))
            self.create_text(left-7, y, text=f"{value:.4g}", fill=theme_color(MUTED), anchor="e", font=(FONT_BODY, 9))
            for unit_index, unit in enumerate(units[1:], start=1):
                secondary_min, secondary_max = unit_ranges[unit]
                secondary = secondary_max - i*(secondary_max-secondary_min)/4
                self.create_text(right+4+(unit_index-1)*42, y, text=f"{secondary:.4g}", fill=theme_color(MUTED), anchor="w", font=(FONT_BODY, 9))
            x = left + i*(right-left)/4
            xv = xmin + i*(xmax-xmin)/4
            self.create_line(x, top, x, bottom, fill=theme_color(GRID))
            self.create_text(x, bottom+14, text=f"{xv:.4g}", fill=theme_color(MUTED), font=(FONT_BODY, 9))
        self.create_text((left+right)/2, h-9, text=self.x_label, fill=theme_color(MUTED), font=(FONT_BODY, 10))
        for index, item in enumerate(self.series):
            color = item.get("color", PALETTE[index % len(PALETTE)])
            coords = []
            series_min, series_max = unit_ranges.get(item.get("unit", ""), (ymin, ymax))
            points = item["points"]
            # Keep each bucket's low and high values so large flight logs stay
            # responsive without hiding brief peaks in the rendered trace.
            max_render_points = max(500, min(2400, int(max(1, right-left) * 3)))
            if len(points) > max_render_points:
                bucket_size = max(1, len(points) // (max_render_points // 2))
                rendered_points = []
                for start in range(0, len(points), bucket_size):
                    bucket = points[start:start + bucket_size]
                    low_index = min(range(len(bucket)), key=lambda i: bucket[i][1])
                    high_index = max(range(len(bucket)), key=lambda i: bucket[i][1])
                    rendered_points.extend(
                        bucket[i] for i in sorted({low_index, high_index})
                    )
                points = rendered_points
            for x, y in points:
                coords.extend((left+(x-xmin)/(xmax-xmin)*(right-left),
                               bottom-(y-series_min)/(series_max-series_min)*(bottom-top)))
            if len(coords) >= 4:
                self.create_line(*coords, fill=color, width=2, smooth=False, tags=(f"series{index}",))
            elif len(coords) == 2:
                self.create_oval(coords[0]-3, coords[1]-3, coords[0]+3, coords[1]+3, fill=color, outline="")
        if units:
            self.create_text(4, (top+bottom)/2, text=primary_unit or "Y", fill=theme_color(MUTED),
                             anchor="w", angle=90, font=(FONT_BODY, 9))
        for unit_index, unit in enumerate(units[1:], start=1):
            self.create_text(w-4-(unit_index-1)*12, (top+bottom)/2, text=unit or f"Y{unit_index+1}", fill=theme_color(MUTED),
                             anchor="e", angle=90, font=(FONT_BODY, 9))

    # Purpose: Start pan.
    def _start_pan(self, event):
        self.drag_origin = (event.x, event.y, self._bounds())

    # Purpose: Pan pan.
    def _pan(self, event):
        if not self.drag_origin or not self.drag_origin[2]: return
        ox, oy, bounds = self.drag_origin
        xmin, xmax, ymin, ymax = bounds
        left, top, right, bottom = self._plot_rect
        dx = (event.x-ox)/(right-left)*(xmax-xmin)
        dy = (event.y-oy)/(bottom-top)*(ymax-ymin)
        self.view = (xmin-dx, xmax-dx, ymin+dy, ymax+dy)
        self.draw()

    # Purpose: Zoom zoom.
    def _zoom(self, event):
        self._apply_zoom(0.82 if event.delta > 0 else 1.22, event.x, event.y)

    # Purpose: Zoom linux.
    def _zoom_linux(self, event):
        self._apply_zoom(0.82 if event.num == 4 else 1.22, event.x, event.y)

    # Purpose: Manage zoom.
    def _apply_zoom(self, factor, x, y):
        bounds = self._bounds()
        if not bounds: return
        xmin, xmax, ymin, ymax = bounds
        left, top, right, bottom = getattr(self, "_plot_rect", (58, 26, self.winfo_width()-24, self.winfo_height()-42))
        fx = min(1, max(0, (x-left)/max(1, right-left)))
        fy = min(1, max(0, (y-top)/max(1, bottom-top)))
        cx, cy = xmin+fx*(xmax-xmin), ymax-fy*(ymax-ymin)
        self.view = (cx+(xmin-cx)*factor, cx+(xmax-cx)*factor,
                     cy+(ymin-cy)*factor, cy+(ymax-cy)*factor)
        self.draw()

    # Purpose: Manage hover.
    def _hover(self, event):
        self.delete("hover")
        if not self.series or not getattr(self, "_bounds_cache", None): return
        left, top, right, bottom = self._plot_rect
        if not (left <= event.x <= right and top <= event.y <= bottom): return
        xmin, xmax, ymin, ymax = self._bounds_cache
        target_x = xmin+(event.x-left)/(right-left)*(xmax-xmin)
        nearest = None
        for index, item in enumerate(self.series):
            point = min(item["points"], key=lambda p: abs(p[0]-target_x))
            px = left+(point[0]-xmin)/(xmax-xmin)*(right-left)
            unit_min, unit_max = self._unit_ranges.get(item.get("unit", ""), (ymin, ymax))
            py = bottom-(point[1]-unit_min)/(unit_max-unit_min)*(bottom-top)
            dist = (px-event.x)**2+(py-event.y)**2
            if nearest is None or dist < nearest[0]:
                nearest = (dist, point, px, py, item)
        if nearest and nearest[0] < 2500:
            _, point, px, py, item = nearest
            self.create_oval(px-4, py-4, px+4, py+4, fill=item.get("color", PALETTE[0]), outline="white", tags="hover")
            x_unit = split_column(self.x_label)[1]
            y_unit = item.get("unit", "")
            self.create_text(min(right-4, px+8), max(top+10, py-10),
                             text=f"{item['label']}\nX: {point[0]:.5g} {x_unit}\nY: {point[1]:.5g} {y_unit}",
                             fill=theme_color(TEXT), anchor="nw", font=(FONT_BODY, 10), tags="hover")


class DatasetPlots(ctk.CTkFrame):
    """Checkbox-controlled overlay plot and one always-on plot per CSV column."""

    # Purpose: Initialize this component and its state.
    def __init__(self, master, record, rows):
        super().__init__(master, fg_color="transparent")
        self.record, self.rows = record, rows
        self.columns = record.get("columns", [])
        if rows and not any(column in rows[0] for column in self.columns if column):
            self.columns = list(rows[0])
        self.time_column = identify_time(self.columns)
        self.time_label = self.time_column or "Time"
        self.vars = {}
        self.grid_columnconfigure(0, weight=1)
        if not self.columns or not rows:
            ctk.CTkLabel(self, text="This CSV has no data rows.", text_color=MUTED).grid(row=0, column=0, sticky="w")
            return
        top = ctk.CTkFrame(self, fg_color=SURFACE, corner_radius=8)
        top.grid(row=0, column=0, pady=(0, 9), sticky="ew")
        top.grid_columnconfigure(0, weight=1)
        chooser = ctk.CTkFrame(top, fg_color="transparent")
        chooser.grid(row=0, column=0, padx=10, pady=8, sticky="ew")
        ctk.CTkLabel(chooser, text="Main plot", font=("Aptos", 15, "bold")).pack(anchor="w")
        self.main_plot = PlotCanvas(top, height=300)
        self.main_plot.grid(row=1, column=0, padx=8, pady=(0, 9), sticky="ew")
        self.series = {}
        for index, column in enumerate(c for c in self.columns if c != self.time_column):
            name, unit = split_column(column)
            points = []
            for row in rows:
                x, y = _number(row.get(self.time_column)), _number(row.get(column))
                if x is not None and y is not None: points.append((x, y))
            self.series[column] = {"label": column, "unit": unit, "points": points,
                                   "color": PALETTE[index % len(PALETTE)]}
            if not points: continue
            variable = ctk.BooleanVar(value=(index == 0))
            self.vars[column] = variable
            ctk.CTkCheckBox(chooser, text=f"{name} ({unit})" if unit else name,
                            variable=variable, command=self._update_main).pack(side="left", padx=(0, 12), pady=4)
        self._update_main()
        small = ctk.CTkFrame(self, fg_color="transparent")
        small.grid(row=1, column=0, sticky="ew")
        small.grid_columnconfigure(0, weight=1)
        row_index = 0
        for column, item in self.series.items():
            if not item["points"]: continue
            name, unit = split_column(column)
            panel = ctk.CTkFrame(small, fg_color=SURFACE, corner_radius=8)
            panel.grid(row=row_index, column=0, pady=(0, 9), sticky="ew")
            panel.grid_columnconfigure(0, weight=1)
            ctk.CTkLabel(panel, text=f"{name} ({unit})" if unit else name,
                         font=("Aptos", 14, "bold"), anchor="w").grid(row=0, column=0, padx=10, pady=(8, 0), sticky="w")
            plot = PlotCanvas(panel, height=190)
            plot.grid(row=1, column=0, padx=8, sticky="ew")
            plot.set_series([item], title=f"{len(item['points'])} points", x_label=self.time_label)
            values = [y for _, y in item["points"]]
            ctk.CTkLabel(panel, text=f"Minimum: {min(values):.5g} {unit}     Maximum: {max(values):.5g} {unit}",
                         text_color=MUTED, anchor="w").grid(row=2, column=0, padx=10, pady=(3, 8), sticky="w")
            row_index += 1

    # Purpose: Update main.
    def _update_main(self):
        selected = [item for col, item in self.series.items() if col in self.vars and self.vars[col].get()]
        self.main_plot.set_series(selected, title="Selected measurements", x_label=self.time_label)


# ===== pdf_viewer =====

PDF_VIEWER_MIN_HEIGHT = 480
PDF_VIEWER_MIN_PAGE_AREA_HEIGHT = 400
PDF_VIEWER_MULTI_DOCUMENT_FRACTION = 0.40
PDF_VIEWER_TOOLBAR_TOTAL_HEIGHT = 36 + 2 * SPACE_1
PDF_PAGE_VERTICAL_PADDING = 2 * SPACE_2

try:
    import pymupdf
except ImportError:
    pymupdf = None


class PDFViewer(ctk.CTkFrame):
    """Render PDF pages and let users fit a page or zoom in and out."""

    # Purpose: Initialize this component and its state.
    def __init__(self, master, *, on_delete=None, on_download=None, **kwargs):
        super().__init__(master, **kwargs)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.toolbar = ctk.CTkFrame(self, fg_color="transparent", height=36)
        self.toolbar.grid(row=0, column=0, padx=SPACE_2, pady=(SPACE_1, SPACE_1), sticky="ew")
        self.toolbar.grid_propagate(False)
        self.toolbar.grid_columnconfigure(0, weight=1)
        controls = ctk.CTkFrame(self.toolbar, fg_color="transparent")
        controls.grid(row=0, column=1, sticky="e")
        column = 0
        self.document_action_buttons = []
        if on_delete is not None:
            self.delete_button = ctk.CTkButton(
                controls, text="Delete", image=icon_image("trash", 15),
                compound="left", width=78, height=28, corner_radius=5,
                fg_color=BLUE, hover_color=BLUE_HOVER,
                text_color=TEXT, command=on_delete,
            )
            self.delete_button.grid(row=0, column=column, padx=(0, 5))
            self.document_action_buttons.append(self.delete_button)
            column += 1
        if on_download is not None:
            self.download_button = ctk.CTkButton(
                controls, text="Download", image=icon_image("download", 15),
                compound="left", width=90, height=28, corner_radius=5,
                fg_color=BLUE, hover_color=BLUE_HOVER, text_color=TEXT,
                command=on_download,
            )
            self.download_button.grid(row=0, column=column, padx=(0, SPACE_1))
            self.document_action_buttons.append(self.download_button)
            column += 1
        ctk.CTkButton(
            controls, text="Fit Width", width=78, height=28, corner_radius=5,
            fg_color=BLUE, hover_color=BLUE_HOVER, text_color=TEXT,
            command=lambda: self._set_fit_mode("width"),
        ).grid(row=0, column=column, padx=(0, SPACE_1))
        column += 1
        ctk.CTkButton(
            controls, text="Fit Page", width=72, height=28, corner_radius=5,
            fg_color=BLUE, hover_color=BLUE_HOVER, text_color=TEXT,
            command=lambda: self._set_fit_mode("page"),
        ).grid(row=0, column=column, padx=(0, SPACE_2))
        column += 1
        ctk.CTkButton(
            controls, text="−", width=29, height=28, corner_radius=5,
            fg_color=BLUE, hover_color=BLUE_HOVER, command=lambda: self._zoom_by(1 / 1.2),
        ).grid(row=0, column=column, padx=(0, SPACE_1))
        column += 1
        self.zoom_label = ctk.CTkLabel(
            controls, text="100%", width=48, text_color=MUTED, font=("Aptos", 12)
        )
        self.zoom_label.grid(row=0, column=column, padx=SPACE_1)
        column += 1
        ctk.CTkButton(
            controls, text="+", width=29, height=28, corner_radius=5,
            fg_color=BLUE, hover_color=BLUE_HOVER, command=lambda: self._zoom_by(1.2),
        ).grid(row=0, column=column, padx=(SPACE_1, 0))

        self.scroll_area = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll_area.grid(row=1, column=0, sticky="nsew")
        self.scroll_area.grid_columnconfigure(0, weight=1)
        self._page_images = []
        self._page_widgets = []
        self._message = None
        self.current_path: Path | None = None
        self._page_height_to_width_ratio = None
        self.fit_mode = "width"
        self.zoom_factor = 1.0
        self._resize_job = None
        self._last_render_size = None
        self.bind("<Configure>", self._on_resize, add="+")
        self.bind("<Map>", self._on_resize, add="+")

    # Purpose: Enable or disable the actions for the currently displayed PDF.
    def _set_actions_enabled(self, enabled: bool):
        state = "normal" if enabled else "disabled"
        for button in self.document_action_buttons:
            button.configure(state=state)

    # Purpose: Show message.
    def show_message(self, text: str) -> None:
        self.current_path = None
        self._clear()
        self._message = ctk.CTkLabel(
            self.scroll_area,
            text=text,
            text_color=MUTED,
            wraplength=600,
            justify="center",
        )
        self._message.grid(row=0, column=0, padx=24, pady=24, sticky="nsew")

    # Purpose: Load pdf.
    def load_pdf(self, path) -> None:
        self.current_path = Path(path)
        self._page_height_to_width_ratio = None
        self.fit_mode = "width"
        self.zoom_factor = 1.0
        self._update_zoom_label()
        self._render_pdf()

    # Purpose: Size the viewer for a chosen portion of pages rendered at fit width.
    def fit_width_viewer_height(
        self, visible_fraction: float = PDF_VIEWER_MULTI_DOCUMENT_FRACTION
    ) -> int | None:
        if self.current_path is None or pymupdf is None:
            return None
        try:
            self.update_idletasks()
            viewport = self.scroll_area._parent_canvas
            if not viewport.winfo_ismapped() or viewport.winfo_width() <= 1:
                return None
            ratio = self._get_page_aspect_ratio()
            if ratio is None:
                return None

            widget_scale = max(self._apply_widget_scaling(1), 0.1)
            available_width = max(
                1, viewport.winfo_width() - round(2 * SPACE_2 * widget_scale)
            )
            visible_fraction = min(1.0, max(0.0, visible_fraction))
            required_page_height = available_width * ratio * visible_fraction
            page_area_height = max(
                PDF_VIEWER_MIN_PAGE_AREA_HEIGHT * widget_scale,
                required_page_height,
            )
            logical_view_height = page_area_height / widget_scale
            return math.ceil(
                logical_view_height
                + PDF_PAGE_VERTICAL_PADDING
                + PDF_VIEWER_TOOLBAR_TOTAL_HEIGHT
            )
        except Exception:
            return None

    # Purpose: Read and cache the tallest page's height-to-width ratio.
    def _get_page_aspect_ratio(self):
        if self._page_height_to_width_ratio is not None:
            return self._page_height_to_width_ratio
        if self.current_path is None or pymupdf is None:
            return None
        document = None
        try:
            document = pymupdf.open(str(self.current_path))
            ratios = [
                page.rect.height / page.rect.width
                for page in document
                if page.rect.width > 0 and page.rect.height > 0
            ]
            if not ratios:
                return None
            self._page_height_to_width_ratio = max(ratios)
            return self._page_height_to_width_ratio
        except Exception:
            return None
        finally:
            if document is not None:
                document.close()

    # Purpose: Set fit mode.
    def _set_fit_mode(self, mode: str):
        self.fit_mode = mode
        self.zoom_factor = 1.0
        self._update_zoom_label()
        self._render_pdf()

    # Purpose: Zoom by.
    def _zoom_by(self, factor: float):
        if self.current_path is None:
            return
        self.zoom_factor = min(5.0, max(0.2, self.zoom_factor * factor))
        self._update_zoom_label()
        self._render_pdf(preserve_scroll=True)

    # Purpose: Update zoom label.
    def _update_zoom_label(self):
        self.zoom_label.configure(text=f"{round(self.zoom_factor * 100)}%")

    # Purpose: Handle the resize event.
    def _on_resize(self, _event=None):
        if self.current_path is None:
            return
        if self._resize_job is not None:
            try:
                self.after_cancel(self._resize_job)
            except Exception:
                pass
        self._resize_job = self.after(250, self._render_after_resize)

    # Purpose: Render after resize.
    def _render_after_resize(self):
        self._resize_job = None
        self._render_pdf(preserve_scroll=True)

    # Purpose: Render pdf.
    def _render_pdf(self, *, preserve_scroll: bool = False):
        if self.current_path is None:
            return
        if pymupdf is None:
            self.show_message(
                "PDF preview needs PyMuPDF. Install the project requirements to view this checklist here."
            )
            return

        scroll_fraction = 0.0
        if preserve_scroll:
            try:
                scroll_fraction = self.scroll_area._parent_canvas.yview()[0]
            except Exception:
                pass

        try:
            self.update_idletasks()
            viewport = self.scroll_area._parent_canvas
            if not viewport.winfo_ismapped():
                return
            widget_scale = self._apply_widget_scaling(1)
            # Use the actual scrollable viewport, excluding its scrollbar,
            # and reserve the page label's scaled padding on each side.
            available_width = max(
                1, viewport.winfo_width() - round(2 * SPACE_2 * widget_scale)
            )
            available_height = max(
                1,
                viewport.winfo_height()
                - round(PDF_PAGE_VERTICAL_PADDING * widget_scale),
            )
            dimensions = (available_width, available_height)
            self._last_render_size = dimensions
            self._clear()
            document = pymupdf.open(str(self.current_path))
            try:
                for index, page in enumerate(document):
                    width_scale = available_width / page.rect.width
                    if self.fit_mode == "page":
                        base_scale = min(width_scale, available_height / page.rect.height)
                    else:
                        base_scale = width_scale
                    scale = min(5.0, max(0.15, base_scale * self.zoom_factor))
                    pixmap = page.get_pixmap(
                        matrix=pymupdf.Matrix(scale, scale), alpha=False
                    )
                    page_image = Image.frombytes(
                        "RGB", (pixmap.width, pixmap.height), pixmap.samples
                    )
                    display_image = ctk.CTkImage(
                        light_image=page_image,
                        dark_image=page_image,
                        size=(
                            max(1, round(pixmap.width / widget_scale)),
                            max(1, round(pixmap.height / widget_scale)),
                        ),
                    )
                    page_label = ctk.CTkLabel(
                        self.scroll_area, image=display_image, text=""
                    )
                    page_label.grid(
                        row=index, column=0, padx=SPACE_2, pady=SPACE_2, sticky="n"
                    )
                    self._page_images.append(display_image)
                    self._page_widgets.append(page_label)
            finally:
                document.close()
            if not self._page_images:
                self.show_message("This PDF does not contain any pages.")
            elif preserve_scroll:
                self.after_idle(
                    lambda fraction=scroll_fraction: self.scroll_area._parent_canvas.yview_moveto(fraction)
                )
        except Exception as error:
            self.show_message(f"Could not open this PDF.\n{error}")

    # Purpose: Clear clear.
    def _clear(self) -> None:
        for widget in self._page_widgets:
            widget.destroy()
        self._page_widgets.clear()
        self._page_images.clear()
        if self._message is not None:
            self._message.destroy()
        self._message = None

    # Purpose: Release pending work and rendered page widgets before destruction.
    def destroy(self):
        if self._resize_job is not None:
            try:
                self.after_cancel(self._resize_job)
            except Exception:
                pass
            self._resize_job = None
        self._clear()
        super().destroy()
