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
# | PlotCanvas.reset_zoom(...)                  | Restore the full time range and cancel active gestures.              |
# | PlotCanvas._time_extent(...)                | Find the full time range of the plotted data.                        |
# | PlotCanvas._wheel_zoom(...)                 | Zoom the time axis around the pointer.                               |
# | PlotCanvas._begin_pan(...)                  | Begin panning an existing time view.                                 |
# | PlotCanvas._drag_pan(...)                   | Pan the time view within the data extent.                            |
# | PlotCanvas._cancel_interaction(...)         | Clear an interrupted selection or pan.                               |
# | PlotCanvas._start_selection(...)            | Start selecting a time interval.                                     |
# | PlotCanvas._move_selection(...)             | Update the full-height selection rectangle.                          |
# | PlotCanvas._finish_selection(...)           | Zoom to the selected time interval.                                  |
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
import shutil
from Translations import TRANSLATIONS
import customtkinter as ctk
from PIL import Image, ImageOps
from dataclasses import dataclass, field
from typing import Callable
from types import SimpleNamespace
import tkinter as tk
import math
import bisect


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
GITHUB_URL = "https://github.com/RohrNikolas/PAL-9000"

LANGUAGES = tuple(TRANSLATIONS)
APPEARANCE_MODES = ("Light", "Dark", "System")
SCALING_OPTIONS = ("80%", "90%", "100%", "110%", "120%")

DEFAULT_SETTINGS = {
    "language": "English",
    "appearance": "Dark",
    "scale": "100%",
    "confirm_flight_data_removal": "Yes",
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
        self.viewer = None
        self._gallery_content = ctk.CTkFrame(self, fg_color="transparent")
        self._gallery_content.grid(row=1, column=0, sticky="ew")
        self.grid_columnconfigure(0, weight=1)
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
            if child not in (self._gallery_content, self.viewer):
                child.destroy()
        self.card_widgets.clear()
        for child in self._gallery_content.winfo_children(): child.destroy()

        gap = SPACE_2
        column_count = max(1, min(6, (viewport_width + gap) // 220))
        column_width = max(120, (viewport_width - gap * (column_count - 1)) // column_count)
        columns = []
        column_heights = [0] * column_count
        for column in range(column_count):
            self._gallery_content.grid_columnconfigure(column, weight=1, uniform="masonry")
            frame = ctk.CTkFrame(self._gallery_content, fg_color="transparent")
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

            caption = ctk.CTkLabel(
                card,
                text=name,
                text_color=TEXT,
                wraplength=preview_width,
                height=caption_height,
                justify="left",
                anchor="w",
                font=(FONT_BODY, FONT_SIZES["supporting"]),
            )
            caption.pack(fill="x", padx=SPACE_2, pady=(0, SPACE_2))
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
            def open_viewer(_event=None, item=record):
                self._open_viewer(item)
                return "break"
            for widget in (card, preview, caption):
                widget.bind("<Double-Button-1>", open_viewer, add="+")
            for widget in preview.winfo_children(): widget.bind("<Double-Button-1>", open_viewer, add="+")
            column_heights[column] += card_height + gap

        if self.viewer is not None and self.viewer.winfo_exists() and self.viewer.records:
            self._mark_viewing(self.viewer.records[self.viewer.index])

    def _open_viewer(self, record):
        from pal9000.support.media_viewer import MediaViewer
        if self.viewer and self.viewer.winfo_exists(): self.viewer.destroy()
        try:
            from pal9000.support.stores import FleetStore
            provider = FleetStore().rockets
        except Exception:
            provider = lambda: []
        self.viewer = MediaViewer(self, self.records, self.resolve_file, provider, self._mark_viewing)
        self.viewer.grid(row=0, column=0, sticky="ew", pady=(0, SPACE_4))
        self.viewer.show(next((index for index, item in enumerate(self.records) if item.get("id") == record.get("id")), 0))

    def _mark_viewing(self, record):
        for item in self.records:
            widgets = self.card_widgets.get(item.get("id"))
            if widgets and widgets[0].winfo_exists():
                widgets[0].configure(border_color=BLUE if item.get("id") == record.get("id") else BORDER)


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
    select_on_click: bool = False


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
                        if widget is arrow and item.select_on_click:
                            widget.bind(
                                "<Button-1>",
                                lambda _event, depth=level, node=item, source=row:
                                    (self._toggle_children(depth, node, source), "break")[1],
                                add="+",
                            )
                        else:
                            widget.bind(
                                "<Button-1>",
                                lambda _event, depth=level, node=item, source=row:
                                    (self._activate(depth, node, source), "break")[1],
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
        if item.select_on_click and item.command is not None and not hover:
            self.close()
            self.after_idle(self._run_command, item.command)
            return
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

    # Purpose: Expand or collapse a parent using its separate arrow target.
    def _toggle_children(self, level: int, item: MenuItem, source):
        existing = next(
            (entry for entry in self.panels if entry["level"] == level + 1), None
        )
        if existing is not None and existing.get("parent") is source:
            self._remove_panels(level + 1)
        else:
            self._activate(level, item, source, hover=True)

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

PALETTE = (
    "#5DADE2", "#F5B041", "#58D68D", "#EC7063", "#AF7AC5", "#48C9B0",
    "#F4D03F", "#7FB3D5", "#E59866", "#BB8FCE",
)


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
    def __init__(self, master, *, height=260, seconds_below=None, bold_ticks=False, **kwargs):
        # A 1 px requested width lets the weighted parent determine the final
        # canvas width instead of Tk's default 400 px natural width.
        super().__init__(master, width=1, height=height, background=theme_color(SURFACE),
                         highlightthickness=0, **kwargs)
        self.series = []
        self.seconds_below = seconds_below
        self.bold_ticks = bold_ticks
        self.title = ""
        self.x_label = "Time"
        self.view = None
        self.drag_origin = None
        self._selection_start = None
        self._selection_end = None
        self._hover_items = None
        self.bind("<Configure>", lambda _event: self.draw())
        self.bind("<Motion>", self._hover)
        self.bind("<Leave>", lambda _event: self._hide_hover())
        self.bind("<MouseWheel>", self._wheel_zoom)
        self.bind("<Button-4>", self._wheel_zoom)
        self.bind("<Button-5>", self._wheel_zoom)
        self.bind("<ButtonPress-1>", self._start_selection)
        self.bind("<B1-Motion>", self._move_selection)
        self.bind("<ButtonRelease-1>", self._finish_selection)
        for button in ("<Shift-ButtonPress-1>", "<ButtonPress-3>"):
            self.bind(button, self._begin_pan)
        for motion in ("<Shift-B1-Motion>", "<B3-Motion>"):
            self.bind(motion, self._drag_pan)
        self.bind("<Shift-ButtonRelease-1>", self._cancel_interaction)
        self.bind("<ButtonRelease-3>", self._cancel_interaction)
        self.bind("<Unmap>", self._cancel_interaction, add="+")

    # Purpose: Set series.
    def set_series(self, series, title="", x_label="Time"):
        self.series = [item for item in series if item.get("points")]
        self.title, self.x_label = title, x_label
        self.draw()

    # Purpose: Restore the full time range and cancel active gestures.
    def reset_zoom(self):
        self.view = None
        self._cancel_interaction()
        self.draw()

    # Purpose: Find the full time range of the plotted data.
    def _time_extent(self):
        points = [p for series in self.series for p in series["points"]]
        return (min(p[0] for p in points), max(p[0] for p in points)) if points else None

    # Purpose: Zoom the time axis around the pointer.
    def _wheel_zoom(self, event):
        if not self.series or not getattr(self, "_bounds_cache", None): return
        left, top, right, bottom = self._plot_rect
        if not (left <= event.x <= right and top <= event.y <= bottom): return
        self._cancel_interaction()
        xmin, xmax, _, _ = self._bounds_cache
        full_min, full_max = self._time_extent()
        if full_max <= full_min: return "break"
        zoom_in = event.num == 4 if getattr(event, "num", None) in (4, 5) else event.delta > 0
        span = min(full_max-full_min, max(0.01, (xmax-xmin)*(0.82 if zoom_in else 1/0.82)))
        fraction = (event.x-left)/(right-left)
        center = xmin + fraction*(xmax-xmin)
        start = min(max(center-fraction*span, full_min), full_max-span)
        self.view = None if span >= full_max-full_min else (start, start+span)
        self.draw()
        return "break"

    # Purpose: Begin panning an existing time view.
    def _begin_pan(self, event):
        self._cancel_interaction()
        left, top, right, bottom = getattr(self, "_plot_rect", (0, 0, 0, 0))
        if self.view and left <= event.x <= right and top <= event.y <= bottom:
            self.drag_origin = (event.x, self.view)

    # Purpose: Pan the time view within the data extent.
    def _drag_pan(self, event):
        if not self.drag_origin or not self.series: return
        origin, (xmin, xmax) = self.drag_origin
        left, _, right, _ = self._plot_rect
        full_min, full_max = self._time_extent()
        span = xmax-xmin
        start = min(max(xmin-(event.x-origin)/(right-left)*span, full_min), full_max-span)
        self.view = (start, start+span)
        self.draw()

    # Purpose: Clear an interrupted selection or pan.
    def _cancel_interaction(self, _event=None):
        self.drag_origin = None
        self._selection_start = None
        self._selection_end = None
        self.delete("zoom-selection")

    # Purpose: Start selecting a time interval.
    def _start_selection(self, event):
        self._cancel_interaction()
        if not self.series or not getattr(self, "_bounds_cache", None): return
        left, top, right, bottom = getattr(self, "_plot_rect", (0, 0, 0, 0))
        if left <= event.x <= right and top <= event.y <= bottom:
            self._selection_start = (event.x, event.y)
            self._selection_end = event.x

    # Purpose: Update the full-height selection rectangle.
    def _move_selection(self, event):
        if self._selection_start is None: return
        if not self.series or not self._bounds_cache:
            self._cancel_interaction()
            return
        left, top, right, bottom = self._plot_rect
        x0, _y0 = self._selection_start
        x0 = min(right, max(left, x0))
        x1 = min(right, max(left, event.x))
        self._selection_end = x1
        self.delete("zoom-selection")
        self.create_rectangle(x0, top, x1, bottom, outline=theme_color(BLUE), fill=theme_color(BLUE), stipple="gray25", tags="zoom-selection")

    # Purpose: Zoom to the selected time interval.
    def _finish_selection(self, event):
        if self.drag_origin is not None:
            self._cancel_interaction()
            return
        if self._selection_start is None: return
        if not self.series or not self._bounds_cache:
            self._cancel_interaction()
            return
        left, top, right, bottom = self._plot_rect
        x0, _ = self._selection_start
        x0 = min(right, max(left, x0))
        x1 = min(right, max(left, event.x))
        self._cancel_interaction()
        if abs(x1-x0) < 8: return
        xmin, xmax, ymin, ymax = self._bounds_cache
        xlo, xhi = sorted((xmin+(x0-left)/(right-left)*(xmax-xmin), xmin+(x1-left)/(right-left)*(xmax-xmin)))
        self.view = (xlo, xhi)
        self.draw()

    # Purpose: Manage bounds.
    def _bounds(self):
        all_points = [p for s in self.series for p in s["points"]]
        if not all_points:
            return None
        xs = [p[0] for p in all_points]
        ys = [p[1] for p in all_points]
        if self.view:
            return (self.view[0],self.view[1],min(ys),max(ys))
        return (min(xs), max(xs), min(ys), max(ys))

    # Purpose: Draw draw.
    def draw(self):
        self.delete("all")
        self._hover_items=None
        self._bounds_cache = None
        w, h = max(1, self.winfo_width()), max(80, self.winfo_height())
        axis_count=max(1,len(self.series))
        minimum_plot_width=max(240,int(w*.45))
        axis_spacing=(54 if axis_count<=1 else
                      max(36,min(54,(w-66-minimum_plot_width-20)//(axis_count-1))))
        right_padding=24 if axis_count==1 else 20+axis_spacing*(axis_count-1)
        left, right, top, bottom = 66, w-right_padding, 34, h-48
        if right <= left + 32:
            self.create_text(w/2,h/2,text="Widen the panel to view all selected Y axes",fill=theme_color(MUTED),font=(FONT_BODY,12,"bold" if self.bold_ticks else "normal"))
            return
        bounds = self._bounds()
        if not bounds:
            self.create_text(w/2, h/2, text="No numeric data to plot", fill=theme_color(MUTED), font=(FONT_BODY, 12, "bold" if self.bold_ticks else "normal"))
            return
        xmin, xmax, ymin, ymax = bounds
        if xmax == xmin: xmax = xmin + 1
        if ymax == ymin: ymax = ymin + 1
        self._plot_rect = (left, top, right, bottom)
        self._bounds_cache = (xmin, xmax, ymin, ymax)
        axis_center=(top+bottom)/2
        self.create_text(left, 9, text=self.title, fill=theme_color(TEXT), anchor="nw", font=(FONT_BODY, 10, "bold"))
        axis_ranges=[]
        for item in self.series:
            unit_values=[y for _,y in item["points"]]
            lo, hi = min(unit_values), max(unit_values)
            if lo == hi: hi = lo + 1
            axis_ranges.append((lo,hi))
            item["_axis_range"]=(lo,hi)
        primary_min,primary_max=axis_ranges[0] if axis_ranges else (ymin,ymax)
        for i in range(5):
            y = top + i * (bottom-top)/4
            value = primary_max - i*(primary_max-primary_min)/4
            self.create_line(left, y, right, y, fill=theme_color(GRID))
            self.create_text(left-7, y, text=f"{value:.4g}", fill=theme_color(MUTED), anchor="e", font=(FONT_BODY, 9, "bold" if self.bold_ticks else "normal"))
        # Every selected channel gets its own labeled, color-matched Y axis.
        self.create_line(left,top,left,bottom,fill=theme_color(MUTED),width=1)
        for index,item in enumerate(self.series):
            color=item.get("color",PALETTE[index%len(PALETTE)])
            if index==0:
                axis_x=left
                self.create_text(8,axis_center,text=item["label"],fill=color,anchor="center",angle=90,font=(FONT_BODY,11,"bold"))
                label_anchor="e"
                label_x=left-7
                tick_start=left-4
                tick_end=left
            else:
                axis_x=right+12+(index-1)*axis_spacing
                self.create_line(axis_x,top,axis_x,bottom,fill=theme_color(MUTED),width=1)
                self.create_text(axis_x+axis_spacing-10,axis_center,text=item["label"],fill=color,anchor="center",angle=90,font=(FONT_BODY,11,"bold"))
                label_anchor="w"
                label_x=axis_x+5
                tick_start=axis_x
                tick_end=axis_x+4
            axis_min,axis_max=axis_ranges[index]
            for i in range(5):
                y=top+i*(bottom-top)/4
                if index>0:
                    axis_value=axis_max-i*(axis_max-axis_min)/4
                    self.create_text(label_x,y,text=f"{axis_value:.4g}",fill=theme_color(MUTED),anchor=label_anchor,font=(FONT_BODY,9,"bold" if self.bold_ticks else "normal"))
                self.create_line(tick_start,y,tick_end,y,fill=color,width=1)
        span = xmax-xmin
        seconds = (span < self.seconds_below if self.seconds_below is not None
                   else self.view is not None and span <= 150)
        shown_span = span if seconds else span/60
        if seconds:
            intervals=max(4,int((right-left)//60))
            steps=(1,2,5,10,15,20,30,60)
        else:
            intervals=max(4,int((right-left)//60))
            steps=(.1,.2,.5,1,2,2.5,3,4,5,10,15,30,60)
        step=next((value for value in steps if shown_span/value<=intervals),steps[-1])
        tick = math.ceil((xmin if seconds else xmin/60)/step)*step
        while tick <= (xmax if seconds else xmax/60):
            sec = tick if seconds else tick*60
            x = left+(sec-xmin)/span*(right-left)
            self.create_line(x, top, x, bottom, fill=theme_color(GRID), tags="grid")
            anchor="w" if x-left<24 else "e" if right-x<24 else "center"
            self.create_text(x, bottom+14, text=f"{tick:g}", fill=theme_color(MUTED), anchor=anchor, font=(FONT_BODY, 9, "bold" if self.bold_ticks else "normal"))
            tick += step
        self.x_label = "MET (seconds)" if seconds else "MET (minutes)"
        self.create_text((left+right)/2, h-9, text=self.x_label, fill=theme_color(MUTED), font=(FONT_BODY, 12, "bold"))
        if xmin <= 0 <= xmax:
            zx = left+(0-xmin)/span*(right-left)
            self.create_line(zx, top, zx, bottom, fill=theme_color(MUTED), dash=(2, 4), width=1, tags="zero-time")
        for index, item in enumerate(self.series):
            color = item.get("color", PALETTE[index % len(PALETTE)])
            coords = []
            series_min, series_max = item.get("_axis_range",(ymin,ymax))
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
            mapped = [(left+(x-xmin)/(xmax-xmin)*(right-left), bottom-(y-series_min)/(series_max-series_min)*(bottom-top)) for x,y in points]
            # Liang–Barsky segment clipping keeps every rendered endpoint inside axes.
            for (ax,ay),(bx,by) in zip(mapped,mapped[1:]):
                dx,dy=bx-ax,by-ay; u0,u1=0.0,1.0; accepted=True
                for p,q in ((-dx,ax-left),(dx,right-ax),(-dy,ay-top),(dy,bottom-ay)):
                    if p==0:
                        if q<0: accepted=False; break
                    else:
                        ratio=q/p
                        if p<0: u0=max(u0,ratio)
                        else: u1=min(u1,ratio)
                        if u0>u1: accepted=False; break
                if accepted:
                    self.create_line(ax+u0*dx,ay+u0*dy,ax+u1*dx,ay+u1*dy,fill=color,width=2,tags=(f"series{index}","clipped-trace"))
        if self._selection_start is not None and self._selection_end is not None:
            self._move_selection(SimpleNamespace(x=self._selection_end))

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
        if not self.series or not getattr(self, "_bounds_cache", None):
            self._hide_hover()
            return
        left, top, right, bottom = self._plot_rect
        if not (left <= event.x <= right and top <= event.y <= bottom):
            self._hide_hover()
            return
        xmin, xmax, ymin, ymax = self._bounds_cache
        target_x = xmin+(event.x-left)/(right-left)*(xmax-xmin)
        nearest = None
        for index, item in enumerate(self.series):
            xs = item.setdefault("_xs", [p[0] for p in item["points"]])
            pos = bisect.bisect_left(xs, target_x)
            sample_index = min((max(0, pos-1), min(len(xs)-1, pos)), key=lambda i: abs(xs[i]-target_x))
            point = item["points"][sample_index]
            px = left+(point[0]-xmin)/(xmax-xmin)*(right-left)
            unit_min, unit_max = item.get("_axis_range",(ymin,ymax))
            py = bottom-(point[1]-unit_min)/(unit_max-unit_min)*(bottom-top)
            dist = (px-event.x)**2+(py-event.y)**2
            if nearest is None or dist < nearest[0]:
                nearest = (dist, point, px, py, item)
        if not nearest or nearest[0] >= 2500:
            self._hide_hover()
            return
        _,point,px,py,item=nearest
        color=item.get("color",PALETTE[0])
        tip=f"{item['label']}: {point[1]:.5g} {item.get('unit','')}\nMET: {point[0]:.1f} s ({point[0]/60:.2f} min)"
        tip_width=max(80,right-left-20)
        if self._hover_items is None:
            marker=self.create_oval(0,0,0,0,fill=color,outline="white",state="hidden",tags="hover-marker")
            background=self.create_rectangle(0,0,0,0,fill=theme_color(SURFACE),outline=theme_color(BORDER),width=1,state="hidden",tags="hover-background")
            text=self.create_text(0,0,text="",width=tip_width,fill=theme_color(TEXT),anchor="nw",font=(FONT_BODY,12),state="hidden",tags="hover-tooltip")
            self._hover_items=(marker,background,text)
        marker,background,text=self._hover_items
        self.coords(marker,px-4,py-4,px+4,py+4)
        self.itemconfigure(marker,fill=color,state="normal")
        self.itemconfigure(text,text=tip,width=tip_width,anchor="nw",state="normal")
        self.coords(text,px+22,py+12)
        box=self.bbox(text)
        if box and box[2]>right-6:
            self.itemconfigure(text,anchor="ne")
            self.coords(text,px-22,py+12)
            box=self.bbox(text)
        if box:
            dx=max(left+6-box[0],min(0,right-6-box[2]))
            dy=max(top+6-box[1],min(0,bottom-6-box[3]))
            if dx or dy:
                self.move(text,dx,dy)
                box=self.bbox(text)
            self.coords(background,box[0]-5,box[1]-4,box[2]+5,box[3]+4)
            self.itemconfigure(background,state="normal")
        else:
            self.itemconfigure(background,state="hidden")
        self.tag_raise(marker)
        self.tag_raise(background)
        self.tag_raise(text)

    def _hide_hover(self):
        if self._hover_items is None: return
        for item in self._hover_items:
            self.itemconfigure(item,state="hidden")


class DatasetPlots(ctk.CTkFrame):
    """One telemetry plot and an independent all-channel statistics table."""

    # Purpose: Initialize this component and its state.
    def __init__(self, master, record, rows, *, on_remove=None):
        super().__init__(master, fg_color="transparent")
        self.record, self.rows = record, rows
        self.on_remove = on_remove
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
        chooser.grid(row=1, column=0, padx=SPACE_3, pady=(30, SPACE_2), sticky="ew")
        chooser.grid_columnconfigure(0, weight=1)
        self._checkbox_container=chooser
        self._chooser=chooser
        action_row=ctk.CTkFrame(top,fg_color="transparent")
        action_row.grid(row=0,column=0,padx=SPACE_3,pady=(SPACE_2,0),sticky="ew")
        action_row.grid_columnconfigure(0,weight=1)
        ctk.CTkLabel(action_row,text=record.get("file_name","Flight data"),font=(FONT_BODY,FONT_SIZES["body"],"bold"),text_color=TEXT,anchor="w").grid(row=0,column=0,sticky="w",padx=(0,SPACE_3))
        self.download_button=ctk.CTkButton(action_row,text="",image=icon_image("download",18),width=36,height=36,corner_radius=6,fg_color=BLUE,hover_color=BLUE_HOVER,command=self._download_dataset)
        self.download_button.grid(row=0,column=1,padx=(0,SPACE_1))
        self._set_tooltip(self.download_button,"Download complete CSV")
        self.remove_button=ctk.CTkButton(action_row,text="",image=icon_image("trash",18),width=36,height=36,corner_radius=6,fg_color=BLUE,hover_color=BLUE_HOVER,command=self._confirm_remove,state="normal" if on_remove else "disabled")
        self.remove_button.grid(row=0,column=2,padx=(0,SPACE_1))
        self._set_tooltip(self.remove_button,"Remove dataset from this visualization")
        self._expanded=True
        self.collapse_button=ctk.CTkButton(action_row,text="",image=icon_image("chevron",18),width=36,height=36,corner_radius=6,fg_color=BLUE,hover_color=BLUE_HOVER,command=self._toggle_dataset)
        self.collapse_button.grid(row=0,column=3)
        self._set_tooltip(self.collapse_button,"Collapse dataset")
        self.series = {}
        self.checkbox_widgets=[]
        self._checkbox_columns=0
        self._checkbox_layout_job=None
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
            checkbox=ctk.CTkCheckBox(chooser,text=f"{name} ({unit})" if unit else name,variable=variable,command=self._update_main)
            self.checkbox_widgets.append((checkbox,variable))
        self._layout_checkbox_controls()
        chooser.bind("<Configure>",self._schedule_checkbox_layout,add="+")
        controls = ctk.CTkFrame(top, fg_color="transparent")
        controls.grid(row=2,column=0,padx=SPACE_3,pady=(0,SPACE_1),sticky="e")
        self._plot_controls=controls
        ctk.CTkButton(controls,text="Reset zoom",width=90,height=28,fg_color=BLUE,hover_color=BLUE_HOVER,command=lambda:self.main_plot.reset_zoom()).pack(side="right")
        self.main_plot = PlotCanvas(top, height=920, seconds_below=120)
        self.main_plot.grid(row=3, column=0, padx=SPACE_2, pady=(0, SPACE_3), sticky="ew")
        stats = ctk.CTkFrame(self, fg_color=SURFACE, corner_radius=8)
        stats.grid(row=1,column=0,sticky="ew",pady=(0,8))
        self._statistics=stats
        stats.grid_columnconfigure(0,weight=1)
        headers=("Measurement","Minimum","Min. MET","Maximum","Max. MET","Average")
        widths=(1.35,1.0,1.25,1.0,1.25,1.15)
        for col,(label,weight) in enumerate(zip(headers,widths)):
            stats.grid_columnconfigure(col,weight=int(weight*100),uniform="statistics")
            ctk.CTkLabel(stats,text=label,text_color=MUTED,font=(FONT_BODY,FONT_SIZES["supporting"],"bold"),anchor="w").grid(row=0,column=col,padx=SPACE_2,pady=(SPACE_3,SPACE_2),sticky="ew")
        self.stat_rows={}
        for row_index,column in enumerate((c for c in self.columns if c!=self.time_column),1):
            vals=[]
            for row in rows:
                t,v=_number(row.get(self.time_column)),_number(row.get(column))
                if t is not None and v is not None: vals.append((t,v))
            name,unit=split_column(column)
            if vals:
                minimum=min(vals,key=lambda p:p[1]); maximum=max(vals,key=lambda p:p[1]); average=sum(v for _,v in vals)/len(vals)
                cells=(name,f"{minimum[1]:.5g} {unit}",f"{minimum[0]:.1f} s ({minimum[0]/60:.2f} min)",f"{maximum[1]:.5g} {unit}",f"{maximum[0]:.1f} s ({maximum[0]/60:.2f} min)",f"{average:.5g} {unit}")
            else:
                cells=(name,"—","—","—","—","—")
            row_frame=ctk.CTkFrame(stats,fg_color="transparent",corner_radius=5)
            row_frame.grid(row=row_index,column=0,columnspan=6,padx=SPACE_1,pady=SPACE_1,sticky="ew")
            for col,weight in enumerate(widths): row_frame.grid_columnconfigure(col,weight=int(weight*100),uniform="statistics-row")
            row_cells=[]
            for col,value in enumerate(cells):
                cell=ctk.CTkLabel(row_frame,text=value,text_color=TEXT,anchor="w",font=(FONT_BODY,FONT_SIZES["supporting"]),corner_radius=0)
                cell.grid(row=0,column=col,padx=SPACE_2,pady=SPACE_2,sticky="ew")
                row_cells.append(cell)
            self.stat_rows[column]=(row_frame,row_cells)
        valid_times=[_number(row.get(self.time_column)) for row in rows]
        valid_times=[v for v in valid_times if v is not None]
        intervals=[b-a for a,b in zip(valid_times,valid_times[1:]) if b>a]
        irregular=False
        if len(intervals)>=3:
            ordered=sorted(intervals); median=ordered[len(ordered)//2]
            irregular=sum(abs(v-median)>max(0.25,median*0.25) for v in intervals)/len(intervals)>0.1
        else:
            median=sorted(intervals)[len(intervals)//2] if intervals else None
        duration=int(max(valid_times)-min(valid_times)) if valid_times else 0
        acc_names={split_column(c)[0].casefold():c for c in self.columns if split_column(c)[0].casefold() in {"accx","accy","accz"}}
        accel_parts=[]
        for axis in ("AccX","AccY","AccZ"):
            column=acc_names.get(axis.casefold())
            vals=[] if column is None else [(t,v) for t,v in ((_number(row.get(self.time_column)),_number(row.get(column))) for row in rows) if t is not None and v is not None]
            if vals:
                peak=max(vals,key=lambda p:p[1])
                accel_parts.append(f"{axis} max: {peak[1]:.3f} m/s² | {peak[1]/9.80665:.2f} G | {peak[0]:.1f} s ({peak[0]/60:.2f} min)")
            else:
                accel_parts.append(f"{axis}: no valid data")
        if len(acc_names)==3:
            resultant=[]
            for row in rows:
                t=_number(row.get(self.time_column)); axes=[_number(row.get(acc_names[k])) for k in ("accx","accy","accz")]
                if t is not None and all(v is not None for v in axes): resultant.append((t,math.sqrt(sum(v*v for v in axes))))
            if resultant:
                peak=max(resultant,key=lambda p:p[1]); accel_parts.append(f"Resultant max: {peak[1]:.3f} m/s² | {peak[1]/9.80665:.2f} G | {peak[0]:.1f} s ({peak[0]/60:.2f} min)")
            else:
                accel_parts.append("Resultant: no synchronized valid samples")
        else:
            accel_parts.append("Resultant: three axes not available")
        last_measurement_row=len([c for c in self.columns if c!=self.time_column])+1
        ctk.CTkLabel(stats,text="Acceleration / G",text_color=TEXT,anchor="w",font=(FONT_BODY,FONT_SIZES["supporting"],"bold")).grid(row=last_measurement_row,column=0,columnspan=6,padx=SPACE_3,pady=(SPACE_2,SPACE_1),sticky="w")
        accel_row=last_measurement_row+1
        self._accel_container=ctk.CTkFrame(stats,fg_color="transparent")
        self._accel_container.grid(row=accel_row,column=0,columnspan=6,padx=SPACE_3,pady=SPACE_1,sticky="ew")
        self._accel_labels=[]
        for part in accel_parts:
            label=ctk.CTkLabel(self._accel_container,text=part,text_color=MUTED,anchor="w",font=(FONT_BODY,FONT_SIZES["supporting"]))
            self._accel_labels.append(label)
        rate_text=f"     Estimated sampling: {1/median:.2f} Hz" if median and median>0 else ""
        info=ctk.CTkLabel(stats,text=f"Dataset information     Flight duration: {duration//60} min {duration%60} s     Total data points: {len(valid_times)}"+rate_text+("     (Sampling intervals appear irregular.)" if irregular else ""),text_color=MUTED,anchor="w",font=(FONT_BODY,FONT_SIZES["supporting"]))
        info.grid(row=accel_row+1,column=0,columnspan=6,padx=SPACE_3,pady=(SPACE_2,SPACE_3),sticky="w")
        self._dataset_info_label=info
        self._accel_columns=0
        self._accel_wraplength=0
        self._dataset_info_wraplength=0
        stats.bind("<Configure>",self._resize_summary_text,add="+")
        self.after_idle(self._resize_summary_text)
        self._update_main()

    # Purpose: Update main.
    def _update_main(self):
        selected = [item for col, item in self.series.items() if col in self.vars and self.vars[col].get()]
        self.main_plot.set_series(selected, title="Selected measurements", x_label=self.time_label)
        for column,(row_frame,cells) in self.stat_rows.items():
            color=BLUE if self.vars.get(column) and self.vars[column].get() else "transparent"
            row_frame.configure(fg_color=color)
            for cell in cells: cell.configure(fg_color="transparent")

    def _toggle_dataset(self):
        self._expanded=not self._expanded
        widgets=(self._chooser,self._plot_controls,self.main_plot,self._statistics)
        if self._expanded:
            for widget in widgets: widget.grid()
        else:
            for widget in widgets: widget.grid_remove()
        self.collapse_button.configure(image=icon_image("chevron",18,rotated=not self._expanded))
        self._set_tooltip(self.collapse_button,"Collapse dataset" if self._expanded else "Expand dataset")

    def _resize_summary_text(self, _event=None):
        width=max(160,self._statistics.winfo_width()-2*SPACE_3)
        columns=max(1,min(4,width//300))
        if columns!=self._accel_columns:
            for col in range(max(columns,self._accel_columns)):
                self._accel_container.grid_columnconfigure(col,weight=1 if col<columns else 0,uniform="acceleration-summary" if col<columns else "")
            for index,label in enumerate(self._accel_labels):
                label.grid(row=index//columns,column=index%columns,padx=SPACE_2,pady=SPACE_1,sticky="ew")
            self._accel_columns=columns
        wraplength=max(180,width//columns-2*SPACE_2)
        if wraplength!=self._accel_wraplength:
            for label in self._accel_labels: label.configure(wraplength=wraplength)
            self._accel_wraplength=wraplength
        if width!=self._dataset_info_wraplength:
            self._dataset_info_label.configure(wraplength=width)
            self._dataset_info_wraplength=width

    def _schedule_checkbox_layout(self, _event=None):
        if self._checkbox_layout_job:
            try: self.after_cancel(self._checkbox_layout_job)
            except Exception: pass
        self._checkbox_layout_job=self.after_idle(self._layout_checkbox_controls)

    def _layout_checkbox_controls(self):
        self._checkbox_layout_job=None
        if not self.checkbox_widgets: return
        available=max(1,self._checkbox_container.winfo_width()-2*SPACE_3)
        largest=max(widget.winfo_reqwidth() for widget,_ in self.checkbox_widgets)
        columns=max(1,min(len(self.checkbox_widgets),available//max(1,largest+SPACE_3)))
        for widget,_ in self.checkbox_widgets: widget.grid_forget()
        for col in range(max(columns,self._checkbox_columns)):
            self._checkbox_container.grid_columnconfigure(col,weight=1 if col<columns else 0,uniform="telemetry-checkboxes" if col<columns else "")
        self._checkbox_columns=columns
        for index,(widget,_) in enumerate(self.checkbox_widgets):
            widget.grid(row=index//columns,column=index%columns,padx=(0,SPACE_2),pady=SPACE_1,sticky="w")

    def _set_tooltip(self, widget, message):
        widget._tooltip_message=message
        if getattr(widget,"_tooltip_bound",False): return
        widget._tooltip_bound=True
        widget._tooltip_job=None
        widget._tooltip_window=None
        def enter(_event):
            try: widget._tooltip_job=widget.after(550,show)
            except Exception: pass
        def leave(_event):
            if widget._tooltip_job:
                try: widget.after_cancel(widget._tooltip_job)
                except Exception: pass
                widget._tooltip_job=None
            if widget._tooltip_window is not None:
                try: widget._tooltip_window.destroy()
                except Exception: pass
                widget._tooltip_window=None
        def show():
            if not widget.winfo_exists(): return
            popup=ctk.CTkToplevel(widget.winfo_toplevel())
            popup.overrideredirect(True)
            popup.attributes("-topmost",True)
            label=ctk.CTkLabel(popup,text=widget._tooltip_message,fg_color=SURFACE,text_color=TEXT,corner_radius=5,padx=SPACE_2,pady=SPACE_1)
            label.pack()
            popup.update_idletasks()
            popup.geometry(f"+{widget.winfo_rootx()}+{widget.winfo_rooty()+widget.winfo_height()+SPACE_1}")
            widget._tooltip_window=popup
        widget.bind("<Enter>",enter,add="+")
        widget.bind("<Leave>",leave,add="+")

    def _confirm_remove(self):
        if self.on_remove is None: return
        from pal9000.dialogs.common import confirm_dataset_removal
        if confirm_dataset_removal(self.winfo_toplevel(),self.record.get("file_name","dataset.csv")):
            self.on_remove()

    def _download_directory(self):
        if __import__("os").name=="nt":
            try:
                import ctypes
                folder_id=ctypes.c_byte*16
                guid=folder_id.from_buffer_copy(bytes.fromhex("90e24d373f126545916439c4925e467b"))
                # FOLDERID_Downloads in Windows GUID byte layout.
                path_ptr=ctypes.c_void_p()
                result=ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(guid),0,None,ctypes.byref(path_ptr))
                if result==0 and path_ptr.value:
                    folder=Path(ctypes.wstring_at(path_ptr.value))
                    ctypes.windll.ole32.CoTaskMemFree(path_ptr)
                    return folder
            except Exception: pass
        return Path.home()/"Downloads"

    def _download_dataset(self):
        from pal9000.dialogs.common import choose_save_path, show_message
        try:
            from pal9000.support.stores import FlightDataStore
            source=FlightDataStore().resolve_file(self.record)
            target_value=choose_save_path(
                self.winfo_toplevel(),"Save flight data CSV",
                Path(self.record.get("file_name",source.name)).name,".csv",
                initial_dir=self._download_directory(),preserve_user_extension=True,
            )
            if not target_value: return
            target=Path(target_value).expanduser().resolve()
            if target==source.resolve():
                show_message(self.winfo_toplevel(),"CSV not exported","Choose a different path so the managed source file remains untouched.",kind="error")
                return
            shutil.copy2(source,target)
            show_message(self.winfo_toplevel(),"CSV exported",f"Complete CSV data copied to {target}")
        except Exception as error:
            show_message(self.winfo_toplevel(),"CSV download failed",str(error),kind="error")


# ===== pdf_viewer =====

PDF_VIEWER_MIN_HEIGHT = 500
PDF_VIEWER_MIN_PAGE_AREA_HEIGHT = 150
PDF_VIEWER_MULTI_DOCUMENT_FRACTION = 1 / 3
PDF_VIEWER_SINGLE_DOCUMENT_VIEWPORT_HEIGHT = 1320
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
        self.grid_propagate(False)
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

            display_scale = max(self._apply_widget_scaling(1), 0.1)
            available_width = max(
                1, viewport.winfo_width() - round(2 * SPACE_2 * display_scale)
            )
            visible_fraction = min(1.0, max(0.0, visible_fraction))
            required_page_height = available_width * ratio * visible_fraction
            page_area_height = max(
                PDF_VIEWER_MIN_PAGE_AREA_HEIGHT * display_scale,
                required_page_height,
            )
            logical_view_height = page_area_height / display_scale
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
