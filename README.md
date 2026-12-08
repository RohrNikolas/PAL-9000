# PAL 9000

PAL 9000 is a Windows desktop app for organizing model rocket flights and their
checklists, CSV flight data, and photos or videos. It saves data on this
computer. It does not currently use a database or an online account.

## Install and start the app

You need Windows and Python 3.10 or newer. Install Python from python.org or
the Microsoft Store, and make sure the Python Launcher (`py`) is available.
The app is run from its source folder; it does not currently have a separate
installer.

Open PowerShell, change to the folder containing `PAL_9000.py` (replace the
example path with the folder on your computer), and run:

```powershell
cd "C:\path\to\PAL_9000_App"
py -3.10 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe PAL_9000.py
```

If your Python installation is newer than 3.10 and `py -3.10` is unavailable,
replace that first command with `py -m venv .venv`. The remaining commands use
the new environment, so you do not need to activate it first. Keep the
`assets/` folder beside `PAL_9000.py`; the app loads its icons and logos from
there.

If drag-and-drop is unavailable on your computer, click anywhere in the
outlined upload area to open its file chooser. Normal file and folder pickers
are also available.

The first install needs an internet connection to download the packages in
`requirements.txt`. The main packages are CustomTkinter (the window and widget
library), Pillow (image loading), PyMuPDF (PDF preview), and tkinterdnd2
(drag-and-drop support).

## Basic use

- **Home** is the welcome screen. Use the sidebar to open Fleet, Checklists,
  Flight Data, Media, Telemetry, or Settings. The sidebar button at the top
  collapses and expands the navigation.
- **Fleet:** use the plus button to add a rocket, then open it and use the plus
  control to add flights. Open a flight to see its CSV files, checklists, and
  media. Fleet actions also let you rename items, change rocket status, export
  copies, or delete items.
- **Checklists:** choose a rocket and flight, then import one or more PDF files.
  The app previews the selected PDF and can copy it to a folder you choose.
- **Flight Data:** choose a rocket and flight, then import CSV files. Select a
  file from the menu to view its chart. The chart supports zooming, panning,
  and hovering for values.
- **Media:** choose a rocket, flight, and image or video category to browse
  imported files. JPG images and MP4 videos are supported. Select files to
  download copies or delete them from PAL 9000.
- **Settings:** change the interface language, theme, or scaling. Changes are
  saved automatically. The current language options are English, Español,
  Deutsch, and Français.
- **Telemetry** is a placeholder. Live hardware logging is not implemented yet.

Use the app's confirmation prompts carefully: deleting a rocket or flight also
deletes its PAL 9000 managed checklists, CSV files, and media. Deleting an
imported item removes PAL 9000's stored copy; it does not delete the original
file from the location you imported it from. Export and Download make copies
in a folder you choose.

## Your data and backups

PAL 9000 stores its working data in `Data/` and preferences in `Settings.txt`.
These files are local to the project folder and are not committed to Git by the
provided `.gitignore`. To back up or move your app data, close PAL 9000 and
copy both `Data/` and `Settings.txt` to a safe location. Restore them to the
same relative locations beside `PAL_9000.py`.

| Location | What PAL 9000 stores there |
| --- | --- |
| `Data/fleet.json` | Rocket records and their nested flight records. |
| `Data/checklists.json` | Checklist names, rocket/flight links, and relative PDF paths. |
| `Data/Checklists/` | Copies of imported PDF files. |
| `Data/flight_data.json` | CSV names, rocket/flight links, column names, and relative paths. |
| `Data/FlightData/` | Copies of imported CSV files, organized by rocket and flight. |
| `Data/media.json` | Image/video names, categories, rocket/flight links, and relative paths. |
| `Data/Media/` | Copies of imported JPG and MP4 files, organized by rocket and flight. |
| `Settings.txt` | Language, theme, and scaling, stored as three lines. |

`DB/` is reserved for possible future database work. The current app reads and
writes the JSON files under `Data/`; it does not read or write a SQLite
database.

## Project files

```text
PAL_9000.py                 App entry point, main window, sidebar, and navigation
Translations.py             Text shown in supported interface languages
Settings.txt                User preferences
assets/                     Logos, icons, and other image resources
Data/                       Local catalogs and imported file copies
DB/                         Reserved; not used by the current app
pal9000/
  pages/                    One main-window page module per sidebar destination
  dialogs/                  Settings window, prompts, and destination pickers
  support/core.py           App paths/config, shared widgets, selectors, PDF and charts
  support/stores.py         JSON/file persistence, settings, and export operations
```

For the module responsibilities, data formats, and safe ways to extend the
app, read [PLAN.md](PLAN.md). The [UI replication plan](UI_REPLICATION_PLAN.md)
is retained as historical project context only. Current design and interaction
rules are in [UI_GUIDELINES.md](UI_GUIDELINES.md), which takes precedence over
old screen measurements and mockup-specific choices.
