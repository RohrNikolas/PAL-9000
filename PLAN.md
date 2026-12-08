# PAL 9000: Developer Guide and Project Plan

This guide is for someone new to the project. It explains how the app is
organized, where its code and user data belong, and how to make a change
without putting code in the wrong file. For installation and everyday use,
start with [README.md](README.md).

## 1. What the app does today

PAL 9000 is a local desktop app for managing model rocket records and their
flights. The app can store checklist PDFs, CSV flight data, and JPG/MP4 media
for each flight. It uses JSON catalog files and copies imported files into
`Data/`. It does not currently use SQLite, even though a `DB/` folder is
present in the project.

The main screens and file workflows are implemented. Professional visual
consistency and interaction refinements are ongoing and are governed by
`UI_GUIDELINES.md`. Live telemetry is a placeholder and requires hardware and
protocol decisions before implementation.

## 2. Important terms

| Term | Meaning in this project |
| --- | --- |
| Entry point | The file a person runs to start the program. Here it is `PAL_9000.py`. |
| Main-window controller | The `PAL_9000` class in `PAL_9000.py`. It creates the main window, sidebar, pages, and Settings window. |
| Page | A view shown inside the main window when a sidebar destination is selected. Each page has its own module under `pal9000/pages/`. |
| Dialog | A smaller window used for a prompt, file choice, settings, or another short task. Dialog code is under `pal9000/dialogs/`. |
| Store | Python code that reads or writes app data. Store classes and settings persistence are together in `pal9000/support/stores.py`. |
| Catalog | A JSON list of records describing app data. A catalog usually stores a file's name and location; the actual imported file is kept separately. |
| Asset | An image used by the interface, such as a logo or icon. Assets are in `assets/`; they are not user-imported media. |
| Stable ID | A generated identifier saved with a rocket, flight, or file record. Related records use IDs so renaming an item does not break its links. |
| Namespace package | A Python package directory without an `__init__.py` file. The `pal9000/` subfolders intentionally use this layout. |

## 3. How the app starts and opens screens

Run `PAL_9000.py`. It sets up the project folder on Python's import path,
loads preferences, creates the `PAL_9000` main window, builds the collapsible
sidebar, and displays the Home page. The app starts its Tkinter event loop with
`mainloop()`; that loop waits for clicks, key presses, and window events.

When a sidebar button is clicked, `PAL_9000.show_page()` selects the matching
page class and displays it in the main window's content area. A page handles
its own layout and user actions. When it needs a prompt or file picker, it
calls a shared dialog. When it needs to save or load a catalog or file, it
calls a store. This keeps window navigation, screen layout, and file
persistence in different places.

```text
PAL_9000.py (entry point and main-window controller)
    ├── opens a page from pal9000/pages/
    ├── opens shared dialogs from pal9000/dialogs/
    └── pages call shared code in pal9000/support/
            ├── core.py   UI building blocks and application paths
            └── stores.py JSON catalogs and imported/exported files
```

## 4. Where to find code

| File or folder | What belongs there | When to edit it |
| --- | --- | --- |
| `PAL_9000.py` | App startup, main window, sidebar construction/collapse, page switching, Settings launch, and changes to language/theme/scaling. | Change how the main window opens or how the app routes between pages. Keep this as the only startup file. |
| `Translations.py` | User-facing translated strings for English, Spanish, German, and French. | Add or change translated labels. Keep the same keys in every language block. |
| `pal9000/pages/home.py` | Startup welcome view. It is not a sidebar destination. | Change the welcome screen. |
| `pal9000/pages/fleet.py` | Fleet list, rocket and flight views, flight detail, and actions for associated files. | Change rocket/flight presentation or actions. `FlightDetailView` is in this file too. |
| `pal9000/pages/checklists.py` | Checklist selection, PDF import, preview, download, and delete UI. | Change the Checklists screen or its interactions. |
| `pal9000/pages/flight_data.py` | Flight Data selector, CSV import, and chart screen. | Change the standalone Flight Data screen. Flight detail also shows CSV data in `fleet.py`. |
| `pal9000/pages/media.py` | Media selector, JPG/MP4 gallery, import, download, and delete UI. | Change the Media screen. |
| `pal9000/pages/telemetry.py` | Deferred telemetry placeholder. | Begin telemetry work only after hardware and protocol requirements are known. |
| `pal9000/dialogs/common.py` | Shared prompts, confirmations, and native file/folder pickers. | Add a prompt or reuse a standard file chooser. |
| `pal9000/dialogs/checklist_destination.py` | Rocket/flight selection dialog used when associating an imported file. | Change the shared rocket/flight destination picker. |
| `pal9000/dialogs/settings.py` | The secondary Settings window. | Change its controls or layout. Main-window setting changes are handled in `PAL_9000.py`. |
| `pal9000/support/core.py` | Application path/settings constants, reusable UI components, the shared cascading menu, PDF viewer, and chart widgets. | Change shared visual components or define a path used by multiple features. |
| `pal9000/support/stores.py` | `FleetStore`, `ChecklistStore`, `FlightDataStore`, `MediaStore`, `ExportStore`, and `load_settings`/`save_settings`. | Change catalog formats, copying/deleting imported files, settings persistence, or export behavior. |
| `assets/` | Logos and interface icons loaded by the app. | Replace an image while keeping its existing filename, or update the code path in `core.py`. |
| `requirements.txt` | Third-party Python packages needed to run the app. | Add a package only when code requires it. |
| `UI_GUIDELINES.md` | Active visual and interaction standard for the entire app. | Follow it for every UI change; update it when a new design decision is made. |
| `UI_REPLICATION_PLAN.md` | Archived notes from the former slide-matching phase. | Historical background only; do not use it as an active UI requirement. |

Page modules own screen layout and user actions. Put catalog persistence and
imported-file storage in `stores.py`; pages call those methods rather than
writing catalog JSON themselves. A page can still handle a user-facing
download action. Put shared widgets and app paths in `core.py`, and
secondary-window behavior in `dialogs/`.

### Shared dropdown menu

Dropdowns use `CascadingSelector` and `MenuItem` from
`pal9000/support/core.py`. Page selectors, Settings choices, and
rocket/flight destination dialogs all use this same component so menu spacing,
row hover, submenu behavior, separators, shortcuts, icons, disabled items, and
screen positioning are maintained in one place. The rocket status control on
Fleet > Rockets intentionally uses CustomTkinter's standard `CTkOptionMenu`.
A menu provider returns `MenuItem` objects; a parent item contains its
children, and a leaf item carries its existing command. Use
`separator=True` for a group divider and `shortcut` or `icon` only when the
row needs that extra information.
Function overview tables and purpose comments in `core.py` must be updated
when this shared component gains or changes a method.

## 5. Where settings and user data are stored

`pal9000/support/core.py` defines `APP_ROOT` from the location of the Python
source files. Other paths are built from `APP_ROOT`, so the app can be started
from a shortcut or a different working directory without changing where its
data is saved.

| Path | Contents and owner |
| --- | --- |
| `Settings.txt` | Three lines: interface language, appearance mode, and scaling. `load_settings()` checks these values and substitutes defaults if a value is missing or invalid. `save_settings()` writes the three lines. |
| `Data/fleet.json` | List of rockets. A rocket contains its generated `id`, `name`, `status`, creation time, and a nested `flights` list. A flight contains its own `id`, `name`, optional `location`, and creation time. `FleetStore` owns this catalog. |
| `Data/checklists.json` | Checklist records: generated ID, original filename, rocket/flight names and IDs, relative path to the stored PDF copy, and import time. `ChecklistStore` owns it. |
| `Data/Checklists/` | Copies of imported PDFs, named using generated IDs. The JSON catalog points to these copies. |
| `Data/flight_data.json` | CSV records: generated ID, original filename, rocket/flight IDs, saved relative path, column names, row count, and import time. `FlightDataStore` owns it. |
| `Data/FlightData/<rocket-id>/<flight-id>/` | Copies of imported CSV files. |
| `Data/media.json` | Media records: generated ID, original filename, rocket/flight IDs, category (`Images` or `Videos`), saved relative path, and import time. `MediaStore` owns it. |
| `Data/Media/<rocket-id>/<flight-id>/` | Copies of JPG and MP4 files. The files are separated into `Images/` and `Videos/` subfolders. |
| `assets/` | Interface images shipped with the app. These are separate from the user's imported media. |
| `DB/` | Reserved folder. Current app code does not read or write a SQLite database here. |

The store classes create missing catalog and document folders when they need
to write data. Catalogs are JSON text files, not database tables. File paths
saved inside catalogs are relative to `APP_ROOT`; use the store's path
resolution methods rather than building paths from the current working
directory.

Importing copies a file into the app's managed `Data/` folder; it does not move
or delete the user's original file. Download and Export copy files out to a
folder selected by the user. Deleting a file through the app deletes its
managed copy. Deleting a flight or rocket also deletes the associated managed
checklists, CSV files, and media. Back up `Data/` and `Settings.txt` before
moving or replacing the project folder.

## 6. Current feature behavior

- **Fleet:** creates rockets and nested flights, changes rocket status, and
  offers per-rocket or per-flight export. The flight detail view includes
  upload areas for CSV, PDF, and media files.
- **Checklists:** accepts PDF only, associates each record with a rocket and
  flight, and previews the stored copy in the app.
- **Flight Data:** accepts CSV files, reads their header and rows, and shows
  charts with zoom, pan, and hover values.
- **Media:** accepts JPG images and MP4 videos and associates each file with a
  rocket and flight.
- **Settings:** supports English, Spanish, German, and French, plus Light,
  Dark, or System appearance and scaling from 80% to 120%.
- **Telemetry:** currently displays a placeholder message; live hardware
  collection is not implemented.

## 7. Safe extension steps

When adding a feature, use this order:

1. Decide which page owns the screen. Keep one page module per sidebar
   destination. The welcome screen is a startup-only page; Settings is a
   dialog window.
2. Add screen layout and event/callback behavior to that page module. A
   callback is a function run in response to a click, drop, or other UI event.
3. If catalog information must persist or an imported file must be managed,
   add or update a store method in `pal9000/support/stores.py`. Keep catalog
   JSON writes and import-copy logic out of page widgets.
4. Define shared path constants in `pal9000/support/core.py`. Build paths from
   `APP_ROOT`, not from a hard-coded machine-specific folder.
5. Use `pal9000/dialogs/common.py` for standard prompts and native file
   pickers. Put a new reusable secondary window in `pal9000/dialogs/`.
6. Update this guide and `README.md` if the feature changes user instructions,
   file locations, formats, or module ownership.

For every Python source file that contains functions, keep an aligned ASCII
function table near the top. List each function and what it does, then put a
short purpose comment immediately before each function definition, including
private helpers, callbacks, and nested functions. Update the table and comment
when a function is added, removed, or renamed. Do not use Markdown table syntax
inside Python source files. This requirement also applies to new page, dialog,
and support modules.

If a screen adds a translated string, add the same translation key to all four
language dictionaries in `Translations.py`. If it adds a setting, update
`DEFAULT_SETTINGS`, validation in `load_settings()`, saving/loading behavior,
and the Settings UI as needed.

## 8. Project status and next work

### Implemented

- Single `PAL_9000.py` startup and main-window controller.
- Dedicated page module for every sidebar destination, with Fleet flight
  details kept in the Fleet module.
- Local JSON catalogs and managed file copies for rockets/flights, checklists,
  CSV data, and media.
- Shared settings window, prompts, file pickers, selectors, PDF viewer, and
  chart widgets.
- English, Spanish, German, and French interface translations.

### Still planned

1. Review every screen against `UI_GUIDELINES.md`; tune spacing, sizing,
   hierarchy, interactions, and visual states consistently across the app.
2. Design and review a SQLite schema before replacing any JSON persistence.
   Plan a migration that preserves existing JSON records and managed files;
   do not delete or overwrite `Data/` as part of a schema change.
3. Improve CSV comparison and chart configuration based on agreed user needs.
4. Design telemetry only after the flight-computer hardware, radio, and data
   protocol are known.

The `DB/` folder is not an implemented database. Until database work is
planned and reviewed, `Data/` JSON catalogs remain the source of truth.
