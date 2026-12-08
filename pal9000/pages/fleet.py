"""Fleet list, rocket detail view, and rocket-level media overview."""

# Function overview
# +---------------------------------------------+----------------------------------------------------------------------+
# | Function                                    | Purpose                                                              |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage.__init__(...)                     | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage.refresh(...)                      | Refresh refresh.                                                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._restore_standard_layout(...)     | Manage standard layout.                                              |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._set_header_title(...)            | Set header title.                                                    |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._clear_content(...)               | Clear content.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._render_rocket_list(...)          | Render rocket list.                                                  |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._rocket_card(...)                 | Manage card.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._rocket_date_range(...)           | Manage date range.                                                   |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._show_rocket(...)                 | Show rocket.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._render_rocket_detail(...)        | Render rocket detail.                                                |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._populate_flights(...)            | Populate flights.                                                    |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._flight_contents_status(...)      | Manage contents status.                                              |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._populate_media(...)              | Populate media.                                                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._toggle_media(...)                | Toggle media.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._show_media_action_bar(...)       | Show media action bar.                                               |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._small_icon_action(...)           | Manage icon action.                                                  |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._download_selected_media(...)     | Manage selected media.                                               |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._delete_selected_media(...)       | Delete selected media.                                               |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._add_rocket(...)                  | Add rocket.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._add_flight(...)                  | Add flight.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._rename_rocket(...)               | Manage rocket.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._status_menu(...)                 | Manage menu.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._set_status(...)                  | Set status.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._delete_flight(...)               | Delete flight.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._delete_rocket(...)               | Delete rocket.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._delete_flight_files(...)         | Delete flight files.                                                 |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._export_rocket(...)               | Export rocket.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._export_flight(...)               | Export flight.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._add_media_for_rocket(...)        | Add media for rocket.                                                |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._add_media(...)                   | Add media.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._show_flight(...)                 | Show flight.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._icon_button(...)                 | Manage button.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FleetPage._copy_unique(...)                 | Copy unique.                                                         |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView.__init__(...)              | Initialize this component and its state.                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._header(...)               | Manage header.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._make_sections(...)        | Build sections.                                                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._register_drop(...)        | Register drop.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._register_drop.handle(...) | Handle handle.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._populate_csv(...)         | Populate csv.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._add_csv(...)              | Add csv.                                                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._import_csv(...)           | Import csv.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._populate_pdfs(...)        | Populate pdfs.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._single_pdf_viewer_height(...) | Use the available viewport for one checklist.                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._display_scale(...)         | Convert canvas pixels to CustomTkinter widget units.                 |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._schedule_pdf_resize(...)    | Debounce window resize updates.                                   |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._resize_pdf_viewers(...)     | Resize viewers without replacing documents.                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._download_checklist(...)    | Save one checklist PDF to a chosen location.                       |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._delete_checklist(...)      | Confirm and remove one app-managed checklist.                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView.destroy(...)               | Cancel resize work and unbind the window callback.                  |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._add_pdf(...)              | Add pdf.                                                             |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._import_pdf(...)           | Import pdf.                                                          |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._add_pdf_from_paths(...)   | Add pdf from paths.                                                  |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._populate_media(...)       | Populate media.                                                      |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._toggle_media(...)         | Toggle media.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._update_media_actions(...) | Update media actions.                                                |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._download_selected(...)    | Manage selected.                                                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._delete_selected(...)      | Delete selected.                                                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._add_media(...)            | Add media.                                                           |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._import_media(...)         | Import media.                                                        |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._refresh_section(...)      | Refresh section.                                                     |
# +---------------------------------------------+----------------------------------------------------------------------+
# | FlightDetailView._rename(...)               | Manage rename.                                                       |
# +---------------------------------------------+----------------------------------------------------------------------+






from datetime import datetime
from pathlib import Path
import shutil

import customtkinter as ctk
from PIL import Image

try:
    from tkinterdnd2 import DND_FILES
except ImportError:
    DND_FILES = None

from pal9000.support.stores import ChecklistStore
from pal9000.dialogs.common import (
    ask_form, ask_text, ask_yes_no, choose_files, choose_folder,
    choose_save_path, show_message,
)
from pal9000.support.core import (
    PDFViewer,
    PDF_VIEWER_MIN_HEIGHT,
    PDF_VIEWER_MULTI_DOCUMENT_FRACTION,
)
from pal9000.support.core import DatasetPlots
from pal9000.support.core import AccordionSection, UploadDropZone
from pal9000.support.stores import ExportStore
from pal9000.support.stores import FlightDataStore
from pal9000.support.stores import FleetStore
from pal9000.support.stores import MediaStore
from pal9000.support.core import (
    BACKGROUND,
    BLUE,
    BORDER,
    BLUE_HOVER,
    ERROR,
    FONT_BODY,
    FONT_DISPLAY,
    FONT_SIZES,
    MUTED,
    PAGE_GUTTER,
    SPACE_2,
    SURFACE,
    TEXT,
    WARNING,
    SUCCESS,
    MasonryGallery,
    icon_image,
)


STATUS_COLORS = {"Flying": SUCCESS, "Retired": ERROR, "In Repair": WARNING}


class FleetPage(ctk.CTkFrame):
    # Purpose: Initialize this component and its state.
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.store = FleetStore()
        self.media_store = MediaStore()
        self.checklist_store = ChecklistStore()
        self.flight_data_store = FlightDataStore()
        self.export_store = ExportStore()
        self.current_rocket_id = None
        self.media_selected: set[str] = set()
        self._media_widgets = {}
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)

        self.header = ctk.CTkFrame(self, fg_color="transparent", height=54)
        self.header.grid(row=0, column=0, padx=26, pady=(14, 4), sticky="ew")
        self.header.grid_propagate(False)
        self.header.grid_columnconfigure(0, weight=1)

        self.content = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.content.grid(row=1, column=0, padx=26, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)

        self.search_bar = ctk.CTkFrame(self, fg_color="transparent")
        self.search_bar.grid(row=2, column=0, padx=26, pady=(7, 12), sticky="w")
        ctk.CTkLabel(
            self.search_bar, text="Search", text_color=TEXT, font=("Aptos", 14)
        ).grid(row=0, column=0, padx=(0, 9), sticky="w")
        self.search = ctk.CTkEntry(
            self.search_bar,
            placeholder_text="Rocket name",
            width=210,
            height=30,
            fg_color=SURFACE,
            border_width=0,
            corner_radius=8,
        )
        self.search.grid(row=0, column=1, sticky="w")
        self.search.bind("<KeyRelease>", lambda _event: self._render_rocket_list())

        self.action_bar = ctk.CTkFrame(
            self, fg_color=SURFACE, corner_radius=9, border_width=1, border_color=BORDER
        )
        self._render_rocket_list()

    # Purpose: Refresh refresh.
    def refresh(self):
        self._restore_standard_layout()
        self.current_rocket_id = None
        self.search_bar.grid()
        self.action_bar.grid_forget()
        self._render_rocket_list()

    # Purpose: Manage standard layout.
    def _restore_standard_layout(self):
        detail = getattr(self, "flight_detail", None)
        if detail is not None:
            detail.destroy()
            del self.flight_detail
        self.header.grid()
        self.content.grid()

    # Purpose: Set header title.
    def _set_header_title(self, title: str, *, plus_command=None):
        for child in self.header.winfo_children():
            child.destroy()
        self.header.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            self.header, text=title, font=("Aptos Display", 28, "bold"), text_color=TEXT
        ).grid(row=0, column=0, sticky="w")
        if plus_command is not None:
            ctk.CTkButton(
                self.header,
                text="",
                image=icon_image("plus", 22),
                width=36,
                height=36,
                corner_radius=6,
                fg_color=BLUE,
                hover_color=BLUE_HOVER,
                command=plus_command,
            ).grid(row=0, column=1, sticky="e")

    # Purpose: Clear content.
    def _clear_content(self):
        for child in self.content.winfo_children():
            child.destroy()

    # Purpose: Render rocket list.
    def _render_rocket_list(self):
        self.current_rocket_id = None
        self.media_selected.clear()
        self._media_widgets.clear()
        self._clear_content()
        self.search_bar.grid()
        self.action_bar.grid_forget()
        self._set_header_title("Fleet", plus_command=self._add_rocket)
        query = self.search.get().strip().casefold()
        try:
            rockets = self.store.rockets()
        except Exception as error:
            show_message(self.winfo_toplevel(), "Fleet could not be loaded", str(error), kind="error")
            return
        rockets = [rocket for rocket in rockets if query in rocket["name"].casefold()]
        for row, rocket in enumerate(rockets):
            self._rocket_card(row, rocket)
        if not rockets:
            message = "No rockets yet. Use + to add one." if not query else "No matching rockets."
            ctk.CTkLabel(self.content, text=message, text_color=MUTED).grid(
                row=0, column=0, padx=4, pady=18, sticky="w"
            )

    # Purpose: Manage card.
    def _rocket_card(self, row: int, rocket: dict):
        card = ctk.CTkFrame(self.content, fg_color=SURFACE, corner_radius=10, height=92)
        card.grid(row=row, column=0, pady=(4, 7), sticky="ew")
        card.grid_propagate(False)
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        name = ctk.CTkLabel(card, text=rocket["name"], font=("Aptos", 18), anchor="w")
        name.grid(row=0, column=0, padx=(16, 6), pady=(11, 0), sticky="ew")
        flights = rocket.get("flights", [])
        date_range = self._rocket_date_range(rocket)
        summary = ctk.CTkLabel(
            card,
            text=f"{date_range}     |     Flights: {len(flights)}",
            text_color=MUTED,
            font=("Aptos", 12),
            anchor="w",
        )
        summary.grid(row=1, column=0, padx=(16, 6), pady=(2, 10), sticky="ew")
        for widget in (card, name, summary):
            widget.bind("<Button-1>", lambda _event, item=rocket: self._show_rocket(item))

        status = rocket.get("status", "Flying")
        status_badge = ctk.CTkLabel(
            card,
            text=status,
            text_color="white",
            font=("Aptos", 13),
            fg_color=STATUS_COLORS.get(status, STATUS_COLORS["Flying"]),
            corner_radius=8,
            width=138,
            height=40,
        )
        status_badge.grid(row=0, column=1, rowspan=2, padx=(10, 16), sticky="e")

        self._icon_button(card, "download", lambda r=rocket: self._export_rocket(r),
                          row=0, column=2, rowspan=2, tooltip="Download rocket folder")
        self._icon_button(card, "trash", lambda r=rocket: self._delete_rocket(r),
                          row=0, column=3, rowspan=2, tooltip="Delete rocket")

    # Purpose: Manage date range.
    @staticmethod
    def _rocket_date_range(rocket: dict) -> str:
        flights = rocket.get("flights", [])
        dates = [f.get("created_at") for f in flights if f.get("created_at")]
        start = rocket.get("created_at")
        if dates:
            start = min([start, *dates]) if start else min(dates)
        try:
            start_label = datetime.fromisoformat(start).strftime("%d.%m.%Y")
        except (TypeError, ValueError):
            start_label = "Date unavailable"
        if rocket.get("status") == "Retired":
            try:
                end_label = datetime.fromisoformat(rocket.get("retired_at", "")).strftime("%d.%m.%Y")
            except ValueError:
                end_label = start_label
        else:
            end_label = "Present"
        return f"{start_label} - {end_label}"

    # Purpose: Show rocket.
    def _show_rocket(self, rocket: dict):
        self._restore_standard_layout()
        self.current_rocket_id = rocket["id"]
        self.media_selected.clear()
        self.search_bar.grid_remove()
        self._clear_content()
        self.action_bar.grid_forget()
        self._render_rocket_detail(rocket)

    # Purpose: Render rocket detail.
    def _render_rocket_detail(self, rocket: dict):
        for child in self.header.winfo_children():
            child.destroy()
        self.header.grid_columnconfigure(0, weight=0)
        self.header.grid_columnconfigure(1, weight=1)
        ctk.CTkButton(
            self.header, text="", image=icon_image("back", 26), width=34, height=34,
            fg_color="transparent", hover_color=SURFACE, command=self._render_rocket_list,
        ).grid(row=0, column=0, padx=(0, 8), sticky="w")
        ctk.CTkLabel(
            self.header, text=rocket["name"], font=("Aptos Display", 28, "bold"), text_color=TEXT
        ).grid(row=0, column=1, sticky="w")
        ctk.CTkButton(
            self.header, text="", image=icon_image("edit", 22), width=36, height=36,
            corner_radius=6, fg_color=BLUE, hover_color=BLUE_HOVER,
            command=lambda: self._rename_rocket(rocket),
        ).grid(row=0, column=2, padx=(8, 5), sticky="e")
        self._status_menu(rocket)

        from pal9000.support.core import AccordionSection
        flights_section = AccordionSection(
            self.content, "Flights", on_add=lambda: self._add_flight(rocket), expanded=True
        )
        flights_section.grid(row=0, column=0, padx=(10, 30), pady=(6, 10), sticky="ew")
        self._populate_flights(flights_section.content, rocket)

        media_section = AccordionSection(
            self.content, "All Media for this Rocket",
            on_add=lambda: self._add_media_for_rocket(rocket), expanded=True,
        )
        media_section.grid(row=1, column=0, padx=(10, 30), pady=(3, 10), sticky="ew")
        self._populate_media(media_section.content, rocket["id"], None)

    # Purpose: Populate flights.
    def _populate_flights(self, parent, rocket: dict):
        parent.grid_columnconfigure(0, weight=1)
        flights = rocket.get("flights", [])
        if not flights:
            ctk.CTkLabel(parent, text="No flights yet. Use + to add a flight.",
                         text_color=MUTED).grid(row=0, column=0, padx=8, pady=12, sticky="w")
            return
        for row, flight in enumerate(flights):
            card = ctk.CTkFrame(parent, fg_color=BACKGROUND, corner_radius=8, height=76)
            card.grid(row=row, column=0, pady=4, sticky="ew")
            card.grid_propagate(False)
            card.grid_columnconfigure(0, weight=1)
            title = ctk.CTkButton(
                card, text=flight["name"], anchor="w", font=("Aptos", 16),
                fg_color="transparent", hover_color=SURFACE,
                command=lambda r=rocket, f=flight: self._show_flight(r, f),
            )
            title.grid(row=0, column=0, padx=(12, 4), pady=(5, 0), sticky="ew")
            status = self._flight_contents_status(rocket["id"], flight["id"])
            meta = ctk.CTkLabel(
                card,
                text=f"Location: {flight.get('location', '—')}     |     Data: {status[0]}   Media: {status[1]}   Checklist: {status[2]}",
                text_color=MUTED,
                font=("Aptos", 11),
                anchor="w",
            )
            meta.grid(row=1, column=0, padx=(12, 4), pady=(0, 8), sticky="ew")
            meta.bind("<Button-1>", lambda _event, r=rocket, f=flight: self._show_flight(r, f))
            self._icon_button(card, "download", lambda r=rocket, f=flight: self._export_flight(r, f),
                              row=0, column=1, rowspan=2, tooltip="Download flight folder")
            self._icon_button(card, "trash", lambda r=rocket, f=flight: self._delete_flight(r, f),
                              row=0, column=2, rowspan=2, tooltip="Delete flight")

    # Purpose: Manage contents status.
    def _flight_contents_status(self, rocket_id: str, flight_id: str):
        data = bool(self.flight_data_store.list_files(rocket_id, flight_id))
        media = bool(self.media_store.list_media(rocket_id, flight_id))
        checklist = any(
            record.get("rocket_id") == rocket_id and record.get("flight_id") == flight_id
            for record in self.checklist_store.list_checklists()
        )
        return ("✓" if data else "✕", "✓" if media else "✕", "✓" if checklist else "✕")

    # Purpose: Populate media.
    def _populate_media(self, parent, rocket_id: str, flight_id: str | None):
        parent.grid_columnconfigure(0, weight=1)
        records = self.media_store.list_media(rocket_id, flight_id)
        if not records:
            ctk.CTkLabel(parent, text="No media for this rocket yet.", text_color=MUTED).grid(
                row=0, column=0, padx=8, pady=10, sticky="w"
            )
            return
        gallery = MasonryGallery(
            parent, records, self.media_store.resolve_file,
            self.media_selected, self._toggle_media,
        )
        gallery.grid(row=0, column=0, sticky="ew")
        self._media_widgets = gallery.card_widgets
        if self.media_selected:
            self._show_media_action_bar()

    # Purpose: Toggle media.
    def _toggle_media(self, record: dict, variable: ctk.BooleanVar):
        if variable.get():
            self.media_selected.add(record["id"])
        else:
            self.media_selected.discard(record["id"])
        if self.media_selected:
            self._show_media_action_bar()
        else:
            self.action_bar.grid_forget()

    # Purpose: Show media action bar.
    def _show_media_action_bar(self):
        for child in self.action_bar.winfo_children():
            child.destroy()
        count = len(self.media_selected)
        ctk.CTkLabel(self.action_bar, text=f"{count} Selected", text_color=TEXT).grid(
            row=0, column=0, padx=12, pady=6
        )
        self._small_icon_action(self.action_bar, 1, "download", "Download", self._download_selected_media)
        self._small_icon_action(self.action_bar, 2, "trash", "Delete", self._delete_selected_media)
        self.action_bar.grid(row=2, column=0, padx=26, pady=(0, 10), sticky="e")

    # Purpose: Manage icon action.
    def _small_icon_action(self, parent, col, icon, label, command):
        ctk.CTkButton(
            parent, text=label, image=icon_image(icon, 17), compound="left",
            width=100, height=30, fg_color=BLUE, hover_color=BLUE_HOVER, command=command,
        ).grid(row=0, column=col, padx=4, pady=5)

    # Purpose: Manage selected media.
    def _download_selected_media(self):
        if not self.media_selected:
            return
        records = {r["id"]: r for r in self.media_store.list_media()}
        try:
            selected = [records[record_id] for record_id in self.media_selected]
            if len(selected) == 1:
                record = selected[0]
                source = self.media_store.resolve_file(record)
                target = choose_save_path(
                    self.winfo_toplevel(), "Save media file",
                    record["file_name"], source.suffix,
                )
                if target:
                    shutil.copy2(source, target)
                return

            target = choose_folder(self.winfo_toplevel(), "Choose media download folder")
            if not target:
                return
            folder = Path(target) / "PAL 9000 Media"
            folder.mkdir(exist_ok=True)
            for record in selected:
                source = self.media_store.resolve_file(record)
                name = record.get("file_name") or f"{record['id']}{source.suffix}"
                self._copy_unique(source, folder, name)
            show_message(self.winfo_toplevel(), "Download complete", f"Files copied to:\n{folder}")
        except Exception as error:
            show_message(self.winfo_toplevel(), "Download failed", str(error), kind="error")

    # Purpose: Delete selected media.
    def _delete_selected_media(self):
        count = len(self.media_selected)
        if not ask_yes_no(self.winfo_toplevel(), "Delete selected media",
                          f"Delete {count} selected item(s) from this flight?", yes_text="Delete"):
            return
        try:
            self.media_store.delete_items(self.media_selected)
            self.media_selected.clear()
            if self.current_rocket_id:
                rocket = self.store.get_rocket(self.current_rocket_id)
                self._show_rocket(rocket)
        except Exception as error:
            show_message(self.winfo_toplevel(), "Could not delete media", str(error), kind="error")

    # Purpose: Add rocket.
    def _add_rocket(self):
        name = ask_text(self.winfo_toplevel(), "Add Rocket", "Rocket name:")
        if name is None:
            return
        try:
            self.store.add_rocket(name, status="Flying")
            self._render_rocket_list()
        except ValueError as error:
            show_message(self.winfo_toplevel(), "Could not add rocket", str(error), kind="error")

    # Purpose: Add flight.
    def _add_flight(self, rocket: dict):
        result = ask_form(
            self.winfo_toplevel(),
            "Add Flight",
            (("name", "Flight name"), ("location", "Launch location")),
        )
        if result is None:
            return
        try:
            self.store.add_flight(rocket["id"], result["name"], result["location"])
            self._show_rocket(self.store.get_rocket(rocket["id"]))
        except ValueError as error:
            show_message(self.winfo_toplevel(), "Could not add flight", str(error), kind="error")

    # Purpose: Manage rocket.
    def _rename_rocket(self, rocket: dict):
        name = ask_text(self.winfo_toplevel(), "Edit Rocket", "Rocket name:")
        if name is None:
            return
        try:
            self.store.rename_rocket(rocket["id"], name)
            self._show_rocket(self.store.get_rocket(rocket["id"]))
        except ValueError as error:
            show_message(self.winfo_toplevel(), "Could not update rocket", str(error), kind="error")

    # Purpose: Manage menu.
    def _status_menu(self, rocket: dict):
        status = rocket.get("status", "Flying")
        status_color = STATUS_COLORS.get(status, STATUS_COLORS["Flying"])
        menu = ctk.CTkOptionMenu(
            self.header,
            values=["Flying", "Retired", "In Repair"],
            variable=ctk.StringVar(value=status),
            command=lambda value: self._set_status(rocket, value),
            width=138,
            height=40,
            corner_radius=8,
            fg_color=status_color,
            button_color=status_color,
            button_hover_color=status_color,
            text_color="white",
            dropdown_fg_color=SURFACE,
            dropdown_text_color=TEXT,
        )
        menu.grid(row=0, column=4, sticky="e")

    # Purpose: Set status.
    def _set_status(self, rocket: dict, status: str):
        try:
            self.store.set_status(rocket["id"], status)
            self._show_rocket(self.store.get_rocket(rocket["id"]))
        except Exception as error:
            show_message(self.winfo_toplevel(), "Could not update status", str(error), kind="error")

    # Purpose: Delete flight.
    def _delete_flight(self, rocket: dict, flight: dict):
        if not ask_yes_no(
            self.winfo_toplevel(), "Delete Flight",
            f"Delete {flight['name']} and all its media, checklists, and CSV files?",
            yes_text="Delete",
        ):
            return
        try:
            self._delete_flight_files(rocket["id"], flight["id"])
            self.store.remove_flight(rocket["id"], flight["id"])
            self._show_rocket(self.store.get_rocket(rocket["id"]))
        except Exception as error:
            show_message(self.winfo_toplevel(), "Could not delete flight", str(error), kind="error")

    # Purpose: Delete rocket.
    def _delete_rocket(self, rocket: dict):
        if not ask_yes_no(
            self.winfo_toplevel(), "Delete Rocket",
            f"Delete {rocket['name']}, all its flights, and all associated files?",
            yes_text="Delete",
        ):
            return
        try:
            for flight in rocket.get("flights", []):
                self._delete_flight_files(rocket["id"], flight["id"])
            self.store.remove_rocket(rocket["id"])
            self._render_rocket_list()
        except Exception as error:
            show_message(self.winfo_toplevel(), "Could not delete rocket", str(error), kind="error")

    # Purpose: Delete flight files.
    def _delete_flight_files(self, rocket_id: str, flight_id: str):
        self.checklist_store.delete_for_flight(rocket_id, flight_id)
        self.media_store.delete_for_flight(rocket_id, flight_id)
        self.flight_data_store.delete_for_flight(rocket_id, flight_id)

    # Purpose: Export rocket.
    def _export_rocket(self, rocket: dict):
        destination = choose_folder(self.winfo_toplevel(), "Choose rocket export destination")
        if not destination:
            return
        try:
            folder = self.export_store.export_rocket(rocket["id"], Path(destination))
            show_message(self.winfo_toplevel(), "Export complete", f"Rocket folder copied to:\n{folder}")
        except Exception as error:
            show_message(self.winfo_toplevel(), "Export failed", str(error), kind="error")

    # Purpose: Export flight.
    def _export_flight(self, rocket: dict, flight: dict):
        destination = choose_folder(self.winfo_toplevel(), "Choose flight export destination")
        if not destination:
            return
        try:
            folder = self.export_store.export_flight(rocket["id"], flight["id"], Path(destination))
            show_message(self.winfo_toplevel(), "Export complete", f"Flight folder copied to:\n{folder}")
        except Exception as error:
            show_message(self.winfo_toplevel(), "Export failed", str(error), kind="error")

    # Purpose: Add media for rocket.
    def _add_media_for_rocket(self, rocket: dict):
        flights = rocket.get("flights", [])
        if not flights:
            show_message(self.winfo_toplevel(), "No flights yet", "Add a flight before adding media.")
            return
        # The rocket-wide gallery stays a summary; new media is assigned to one flight.
        from pal9000.dialogs.checklist_destination import choose_flight_for_rocket
        flight = choose_flight_for_rocket(self.winfo_toplevel(), rocket)
        if flight:
            self._add_media(rocket, flight)

    # Purpose: Add media.
    def _add_media(self, rocket: dict, flight: dict, extensions=(".jpg", ".mp4")):
        paths = choose_files(self.winfo_toplevel(), "Add Media", extensions, multiple=True)
        if not paths:
            return
        try:
            self.media_store.add_files(paths, rocket["id"], flight["id"])
            self._show_rocket(self.store.get_rocket(rocket["id"]))
        except Exception as error:
            show_message(self.winfo_toplevel(), "Could not add media", str(error), kind="error")

    # Purpose: Show flight.
    def _show_flight(self, rocket: dict, flight: dict):
        app = self.winfo_toplevel()
        if app.current_page is not self:
            app.show_page("fleet")
        if app.current_page is not self:
            return
        page = self
        page._restore_standard_layout()
        try:
            detail = FlightDetailView(page, page, rocket, flight)
        except Exception as error:
            show_message(app, "Flight could not be opened", str(error), kind="error")
            return
        page.search_bar.grid_remove()
        page.action_bar.grid_forget()
        page.header.grid_remove()
        page.content.grid_remove()
        page.current_rocket_id = rocket["id"]
        page.flight_detail = detail
        page.flight_detail.place(relx=0, rely=0, relwidth=1, relheight=1)

    # Purpose: Manage button.
    def _icon_button(self, parent, name: str, command, *, row: int, column: int,
                     rowspan: int = 1, tooltip: str = ""):
        button = ctk.CTkButton(
            parent,
            text="",
            image=icon_image(name, 19),
            width=34,
            height=34,
            corner_radius=6,
            fg_color=BLUE,
            hover_color=BLUE_HOVER,
            command=command,
        )
        button.grid(row=row, column=column, rowspan=rowspan, padx=3, pady=4, sticky="e")
        if tooltip:
            button.configure(state="normal")
        return button

    # Purpose: Copy unique.
    @staticmethod
    def _copy_unique(source: Path, directory: Path, name: str):
        target = directory / name
        if target.exists():
            target = directory / f"{target.stem}_copy{target.suffix}"
        shutil.copy2(source, target)


class FlightDetailView(ctk.CTkFrame):
    # Purpose: Initialize this component and its state.
    def __init__(self, master, fleet_page, rocket: dict, flight: dict):
        super().__init__(master, fg_color="transparent")
        self.fleet_page = fleet_page
        self.rocket, self.flight = rocket, flight
        self.fleet = FleetStore()
        self.checklists = ChecklistStore()
        self.data = FlightDataStore()
        self.media = MediaStore()
        self.selected_media = set()
        self.pdf_viewers = {}
        self.checklist_upload_zone = None
        self._window = self.winfo_toplevel()
        self._checklist_resize_job = None
        self._checklist_viewer_widths = {}
        self._window_configure_binding = None
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self._header()
        self.scroller = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroller.grid(row=1, column=0, sticky="nsew")
        self.scroller.grid_columnconfigure(0, weight=1)
        self.action_bar = ctk.CTkFrame(self, fg_color=SURFACE, corner_radius=8)
        self._update_media_actions()
        self._make_sections()
        self._window_configure_binding = self._window.bind(
            "<Configure>", self._schedule_pdf_resize, add="+"
        )

    # Purpose: Cancel resize work and unbind the window callback.
    def destroy(self):
        if self._checklist_resize_job is not None:
            try:
                self.after_cancel(self._checklist_resize_job)
            except Exception:
                pass
            self._checklist_resize_job = None
        try:
            if self._window_configure_binding and self._window.winfo_exists():
                self._window.unbind("<Configure>", self._window_configure_binding)
        except Exception:
            pass
        self._window_configure_binding = None
        for viewer in self.pdf_viewers.values():
            try:
                viewer.destroy()
            except Exception:
                pass
        self.pdf_viewers.clear()
        super().destroy()

    # Purpose: Manage header.
    def _header(self):
        old_header = getattr(self, "header", None)
        if old_header is not None:
            old_header.destroy()
        bar = ctk.CTkFrame(self, fg_color="transparent", height=50)
        self.header = bar
        bar.grid(row=0, column=0, padx=2, pady=(2, 4), sticky="ew")
        bar.grid_propagate(False)
        bar.grid_columnconfigure(1, weight=1)
        ctk.CTkButton(bar, text="", image=icon_image("back", 24), width=34, height=34,
                      fg_color="transparent", hover_color=SURFACE,
                      command=lambda: self.fleet_page._show_rocket(self.fleet.get_rocket(self.rocket["id"]) or self.rocket)).grid(row=0, column=0, padx=(0, 8), sticky="w")
        ctk.CTkLabel(bar, text=self.flight["name"], font=("Aptos Display", 27, "bold"), text_color=TEXT).grid(row=0, column=1, sticky="w")
        ctk.CTkButton(bar, text="", image=icon_image("edit", 22), width=36, height=36,
                      corner_radius=6, fg_color=BLUE, hover_color=BLUE_HOVER,
                      command=self._rename).grid(row=0, column=2, sticky="e")

    # Purpose: Build sections.
    def _make_sections(self):
        self.sections = {}
        definitions = ("Flight Data", "Checklists", "Videos", "Pictures")
        for row, title in enumerate(definitions):
            section = AccordionSection(self.scroller, title, expanded=(row == 0))
            section.grid(row=row, column=0, padx=(10, 30), pady=(7, 11), sticky="ew")
            self.sections[title] = section
            if title == "Flight Data": self._populate_csv(section.content)
            elif title == "Checklists": self._populate_pdfs(section.content)
            else: self._populate_media(section.content, "Videos" if title == "Videos" else "Images")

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
            else: show_message(root, "Unsupported file", f"Accepted formats: {', '.join(extensions)}", kind="error")
            return "copy"
        for widget in (zone, zone.label):
            try:
                widget.drop_target_register(DND_FILES)
                widget.dnd_bind("<<Drop>>", handle)
            except Exception: pass

    # Purpose: Populate csv.
    def _populate_csv(self, parent):
        parent.grid_columnconfigure(0, weight=1)
        records = self.data.list_files(self.rocket["id"], self.flight["id"])
        for row, record in enumerate(records):
            panel = ctk.CTkFrame(parent, fg_color=SURFACE, corner_radius=8,
                                 border_width=1, border_color=BORDER)
            panel.grid(row=row, column=0, pady=(3, 10), sticky="ew")
            panel.grid_columnconfigure(0, weight=1)
            ctk.CTkLabel(panel, text=record["file_name"], anchor="w",
                         font=(FONT_BODY, FONT_SIZES["body"], "bold"), text_color=TEXT).grid(
                             row=0, column=0, padx=12, pady=(10, 4), sticky="ew")
            plot_holder = ctk.CTkFrame(panel, fg_color="transparent")
            plot_holder.grid(row=1, column=0, padx=SPACE_2, pady=(0, SPACE_2), sticky="ew")
            try:
                DatasetPlots(plot_holder, record, self.data.read_rows(record)).grid(sticky="ew")
            except Exception as error:
                ctk.CTkLabel(plot_holder, text=f"Could not read CSV: {error}", text_color=ERROR).grid(sticky="w")
        zone = UploadDropZone(parent, "Click to choose CSV flight data, or drop it here.", self._add_csv, height=78)
        zone.grid(row=len(records), column=0, pady=(4, 2), sticky="ew")
        self._register_drop(zone, {".csv"}, self._import_csv)

    # Purpose: Add csv.
    def _add_csv(self):
        paths = choose_files(self.winfo_toplevel(), "Choose Flight Data CSV", (".csv",), multiple=True)
        if paths: self._import_csv(paths)

    # Purpose: Import csv.
    def _import_csv(self, paths):
        try:
            self.data.add_files(paths, self.rocket["id"], self.flight["id"])
            self._refresh_section("Flight Data", self._populate_csv)
        except Exception as error: show_message(self.winfo_toplevel(), "CSV import failed", str(error), kind="error")

    # Purpose: Populate pdfs.
    def _populate_pdfs(self, parent):
        parent.grid_columnconfigure(0, weight=1)
        records = [r for r in self.checklists.list_checklists()
                   if r.get("rocket_id") == self.rocket["id"] and r.get("flight_id") == self.flight["id"]]
        record_ids = {record["id"] for record in records}
        for record_id in set(self.pdf_viewers) - record_ids:
            self.pdf_viewers.pop(record_id).destroy()
            self._checklist_viewer_widths.pop(record_id, None)

        for row, record in enumerate(records):
            viewer = self.pdf_viewers.get(record["id"])
            if viewer is None:
                viewer = PDFViewer(
                    parent,
                    on_delete=lambda item=record: self._delete_checklist(item),
                    on_download=lambda item=record: self._download_checklist(item),
                    fg_color="transparent",
                    height=PDF_VIEWER_MIN_HEIGHT,
                )
                self.pdf_viewers[record["id"]] = viewer
                viewer.bind("<Configure>", self._schedule_pdf_resize, add="+")
                viewer.bind("<Map>", self._schedule_pdf_resize, add="+")
                viewer.load_pdf(self.checklists.resolve_file(record))
            viewer.grid(row=row, column=0, pady=(0, 8), sticky="nsew")

        if self.checklist_upload_zone is None or not self.checklist_upload_zone.winfo_exists():
            self.checklist_upload_zone = UploadDropZone(
                parent,
                "Click to choose PDF checklists, or drop them here.",
                self._add_pdf,
                height=78,
            )
            self._register_drop(self.checklist_upload_zone, {".pdf"}, self._import_pdf)
        self.checklist_upload_zone.grid(
            row=len(records), column=0, pady=(4, 2), sticky="ew"
        )
        self._schedule_pdf_resize()

    # Purpose: Reserve the maximum visible checklist height when one PDF is loaded.
    def _single_pdf_viewer_height(self):
        try:
            canvas = self.scroller._parent_canvas
            if not canvas.winfo_ismapped() or canvas.winfo_height() <= 1:
                return PDF_VIEWER_MIN_HEIGHT
            scale = self._display_scale()
            available = canvas.winfo_height() / scale
            # Subtract the accordion title, its padding, and the section's outer gap.
            section_chrome = 48 + 2 * SPACE_2 + 6 + 12 + 7 + 11 + 2 + 8
            return max(1, int(available - section_chrome))
        except Exception:
            return PDF_VIEWER_MIN_HEIGHT

    # Purpose: Return the active CustomTkinter scale for viewport unit conversion.
    def _display_scale(self):
        try:
            return max(self._window._get_widget_scaling(), 0.1)
        except Exception:
            return 1.0

    # Purpose: Debounce window resize updates for checklist viewers.
    def _schedule_pdf_resize(self, event=None):
        if (
            event is not None
            and event.widget is not self._window
            and event.widget not in self.pdf_viewers.values()
        ):
            return
        if self._checklist_resize_job is not None:
            try:
                self.after_cancel(self._checklist_resize_job)
            except Exception:
                pass
        self._checklist_resize_job = self.after(
            180, self._resize_pdf_viewers
        )

    # Purpose: Allocate maximum space to one PDF and a one-third page area to each of several PDFs.
    def _resize_pdf_viewers(self):
        self._checklist_resize_job = None
        viewers = list(self.pdf_viewers.items())
        multiple = len(viewers) >= 2
        single_height = self._single_pdf_viewer_height() if len(viewers) == 1 else None
        for record_id, viewer in viewers:
            if not viewer.winfo_exists():
                continue
            if not multiple:
                target_height = single_height
            else:
                target_height = viewer.fit_width_viewer_height(
                    PDF_VIEWER_MULTI_DOCUMENT_FRACTION
                )
                viewport = viewer.scroll_area._parent_canvas
                scale = self._display_scale()
                current_width = max(1, round(viewport.winfo_width() / scale))
                previous_width = self._checklist_viewer_widths.get(record_id)
                if target_height is not None and previous_width == current_width:
                    # Adding or removing a PDF must not reduce an existing viewer's height.
                    target_height = max(int(viewer.cget("height")), target_height)
                if target_height is not None:
                    self._checklist_viewer_widths[record_id] = current_width
            if target_height is not None and abs(viewer.cget("height") - target_height) > 1:
                viewer.configure(height=target_height)

    # Purpose: Save one checklist PDF to a chosen location.
    def _download_checklist(self, record):
        try:
            source = self.checklists.resolve_file(record)
            target = choose_save_path(
                self.winfo_toplevel(), "Save checklist PDF",
                record.get("file_name", "checklist.pdf"), ".pdf",
            )
            if target:
                shutil.copy2(source, target)
                show_message(
                    self.winfo_toplevel(), "Download complete",
                    f"Checklist saved to:\n{target}",
                )
        except Exception as error:
            show_message(self.winfo_toplevel(), "Download failed", str(error), kind="error")

    # Purpose: Confirm and remove one app-managed checklist.
    def _delete_checklist(self, record):
        name = record.get("file_name", "this checklist")
        if not ask_yes_no(
            self.winfo_toplevel(), "Delete checklist",
            f"Remove {name} from PAL 9000 and delete its stored copy?\n"
            "The original file you imported will not be affected.",
            yes_text="Delete",
        ):
            return
        try:
            self.checklists.delete_checklist(record["id"])
            self._populate_pdfs(self.sections["Checklists"].content)
        except Exception as error:
            show_message(
                self.winfo_toplevel(), "Checklist could not be deleted",
                str(error), kind="error",
            )

    # Purpose: Add pdf.
    def _add_pdf(self):
        paths = choose_files(self.winfo_toplevel(), "Choose Checklist PDF", (".pdf",), multiple=True)
        if not paths: return
        try:
            destination = (self.rocket["id"], self.flight["id"], self.rocket["name"], self.flight["name"])
            for path in paths: self.checklists.add_checklist(path, *destination)
            self._populate_pdfs(self.sections["Checklists"].content)
        except Exception as error: show_message(self.winfo_toplevel(), "Checklist import failed", str(error), kind="error")

    # Purpose: Import pdf.
    def _import_pdf(self, paths): self._add_pdf_from_paths(paths)

    # Purpose: Add pdf from paths.
    def _add_pdf_from_paths(self, paths):
        try:
            destination = (self.rocket["id"], self.flight["id"], self.rocket["name"], self.flight["name"])
            for path in paths: self.checklists.add_checklist(path, *destination)
            self._populate_pdfs(self.sections["Checklists"].content)
        except Exception as error: show_message(self.winfo_toplevel(), "Checklist import failed", str(error), kind="error")

    # Purpose: Populate media.
    def _populate_media(self, parent, kind):
        parent.grid_columnconfigure(0, weight=1)
        records = self.media.list_media(self.rocket["id"], self.flight["id"], kind)
        if records:
            gallery = MasonryGallery(
                parent, records, self.media.resolve_file,
                self.selected_media, self._toggle_media,
            )
            gallery.grid(row=0, column=0, sticky="ew")
        else:
            ctk.CTkLabel(parent, text="No media in this section yet.", text_color=MUTED).grid(
                row=0, column=0, padx=8, pady=10, sticky="w"
            )
        zone = UploadDropZone(parent, f"Click to choose {kind.lower()}, or drop them here.",
                              lambda: self._add_media(kind), height=78)
        zone.grid(row=1, column=0, pady=(5, 2), sticky="ew")
        extensions = {".mp4"} if kind == "Videos" else {".jpg"}
        self._register_drop(zone, extensions, lambda paths: self._import_media(paths, kind))

    # Purpose: Toggle media.
    def _toggle_media(self, record, variable):
        if variable.get(): self.selected_media.add(record["id"])
        else: self.selected_media.discard(record["id"])
        self._update_media_actions()

    # Purpose: Update media actions.
    def _update_media_actions(self):
        if not hasattr(self, "action_bar") or not self.action_bar.winfo_exists():
            return
        for child in self.action_bar.winfo_children(): child.destroy()
        if not self.selected_media:
            self.action_bar.grid_remove()
            return
        self.action_bar.grid(row=2, column=0, padx=4, pady=(6, 4), sticky="e")
        ctk.CTkLabel(self.action_bar, text=f"{len(self.selected_media)} Selected", text_color=TEXT).grid(
            row=0, column=0, padx=10, pady=6
        )
        ctk.CTkButton(self.action_bar, text="Download", image=icon_image("download", 16),
                      compound="left", width=102, command=self._download_selected).grid(
                          row=0, column=1, padx=4, pady=4
                      )
        ctk.CTkButton(self.action_bar, text="Delete", image=icon_image("trash", 16),
                      compound="left", width=92, command=self._delete_selected).grid(
                          row=0, column=2, padx=(4, 8), pady=4
                      )

    # Purpose: Manage selected.
    def _download_selected(self):
        if not self.selected_media:
            return
        records = {r["id"]: r for r in self.media.list_media()}
        try:
            selected = [records[record_id] for record_id in self.selected_media]
            if len(selected) == 1:
                record = selected[0]
                source = self.media.resolve_file(record)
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
                source = self.media.resolve_file(record)
                name = record.get("file_name") or f"{record['id']}{source.suffix}"
                target = Path(folder) / name
                index = 2
                while target.exists():
                    target = Path(folder) / (
                        f"{Path(name).stem} ({index}){Path(name).suffix}"
                    )
                    index += 1
                shutil.copy2(source, target)
        except Exception as error: show_message(self.winfo_toplevel(), "Download failed", str(error), kind="error")

    # Purpose: Delete selected.
    def _delete_selected(self):
        if not ask_yes_no(self.winfo_toplevel(), "Delete media", f"Delete {len(self.selected_media)} selected file(s)?", yes_text="Delete"): return
        self.media.delete_items(self.selected_media)
        self.selected_media.clear()
        self._update_media_actions()
        for title, kind in (("Videos", "Videos"), ("Pictures", "Images")):
            self._refresh_section(title, lambda parent, k=kind: self._populate_media(parent, k))

    # Purpose: Add media.
    def _add_media(self, kind):
        extensions = (".mp4",) if kind == "Videos" else (".jpg",)
        paths = choose_files(self.winfo_toplevel(), f"Add {kind}", extensions, multiple=True)
        if paths: self._import_media(paths, kind)

    # Purpose: Import media.
    def _import_media(self, paths, kind):
        try:
            self.media.add_files(paths, self.rocket["id"], self.flight["id"])
            title = "Videos" if kind == "Videos" else "Pictures"
            self._refresh_section(title, lambda parent: self._populate_media(parent, kind))
        except Exception as error: show_message(self.winfo_toplevel(), "Media import failed", str(error), kind="error")

    # Purpose: Refresh section.
    def _refresh_section(self, title, populate):
        section = self.sections[title]
        for child in section.content.winfo_children(): child.destroy()
        populate(section.content)

    # Purpose: Manage rename.
    def _rename(self):
        name = ask_text(self.winfo_toplevel(), "Edit Flight", "Flight name:")
        if name is None: return
        try:
            self.flight = self.fleet.rename_flight(self.rocket["id"], self.flight["id"], name)
            self._header()
        except Exception as error: show_message(self.winfo_toplevel(), "Could not rename flight", str(error), kind="error")
