"""Application persistence and export operations."""

# Function overview
# +----------------------------------------+----------------------------------------------------------------------+
# | Function                               | Purpose                                                              |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.__init__(...)           | Initialize this component and its state.                             |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.list_checklists(...)    | Manage checklists.                                                   |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.rockets(...)            | Manage rockets.                                                      |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.flights(...)            | Manage flights.                                                      |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.add_checklist(...)      | Add checklist.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.delete_checklist(...)   | Remove a checklist record and its app-managed PDF copy.              |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.delete_for_flight(...)  | Delete all checklist records and PDFs assigned to one flight.        |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore.resolve_file(...)       | Resolve a stored relative PDF path and ensure it remains app-local.  |
# +----------------------------------------+----------------------------------------------------------------------+
# | ChecklistStore._read_catalog(...)      | Read catalog.                                                        |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.__init__(...)               | Initialize this component and its state.                             |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.rockets(...)                | Manage rockets.                                                      |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.get_rocket(...)             | Get rocket.                                                          |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.flights(...)                | Manage flights.                                                      |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.add_rocket(...)             | Add rocket.                                                          |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.add_flight(...)             | Add flight.                                                          |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.rename_rocket(...)          | Manage rocket.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.set_status(...)             | Set status.                                                          |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.rename_flight(...)          | Manage flight.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.remove_flight(...)          | Remove flight.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore.remove_rocket(...)          | Remove rocket.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore._read(...)                  | Read read.                                                           |
# +----------------------------------------+----------------------------------------------------------------------+
# | FleetStore._write(...)                 | Write write.                                                         |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore.__init__(...)          | Initialize this component and its state.                             |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore.list_files(...)        | Manage files.                                                        |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore.add_files(...)         | Add files.                                                           |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore.read_rows(...)         | Read rows.                                                           |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore._read_table(...)       | Find the CSV header and return its columns and data rows.            |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore.resolve_file(...)      | Resolve file.                                                        |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore.delete_for_flight(...) | Delete for flight.                                                   |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore._append(...)           | Manage append.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore._read(...)             | Read read.                                                           |
# +----------------------------------------+----------------------------------------------------------------------+
# | FlightDataStore._write(...)            | Write write.                                                         |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore.__init__(...)               | Initialize this component and its state.                             |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore.list_media(...)             | Manage media.                                                        |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore.add_files(...)              | Add files.                                                           |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore.resolve_file(...)           | Resolve file.                                                        |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore.delete_items(...)           | Delete items.                                                        |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore.delete_for_flight(...)      | Delete for flight.                                                   |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore._append(...)                | Manage append.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore._read(...)                  | Read read.                                                           |
# +----------------------------------------+----------------------------------------------------------------------+
# | MediaStore._write(...)                 | Write write.                                                         |
# +----------------------------------------+----------------------------------------------------------------------+
# | ExportStore.__init__(...)              | Initialize this component and its state.                             |
# +----------------------------------------+----------------------------------------------------------------------+
# | ExportStore.export_rocket(...)         | Export rocket.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | ExportStore.export_flight(...)         | Export flight.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | ExportStore._copy_flight(...)          | Copy flight.                                                         |
# +----------------------------------------+----------------------------------------------------------------------+
# | ExportStore._copy_record(...)          | Copy record.                                                         |
# +----------------------------------------+----------------------------------------------------------------------+
# | ExportStore._safe_name(...)            | Manage name.                                                         |
# +----------------------------------------+----------------------------------------------------------------------+
# | ExportStore._new_folder(...)           | Manage folder.                                                       |
# +----------------------------------------+----------------------------------------------------------------------+
# | load_settings(...)                     | Load settings, filling missing or invalid lines with safe defaults.  |
# +----------------------------------------+----------------------------------------------------------------------+
# | save_settings(...)                     | Persist settings in the Settings.txt format.                           |
# +----------------------------------------+----------------------------------------------------------------------+


import json
import shutil
import uuid
from datetime import datetime
from pathlib import Path
import csv
import os
import re
from Translations import TRANSLATIONS
from pal9000.support.core import (
    APP_ROOT,
    CHECKLIST_CATALOG_FILE,
    CHECKLIST_DOCUMENTS_DIR,
    DEFAULT_SETTINGS,
    FLEET_CATALOG_FILE,
    FLIGHT_DATA_CATALOG_FILE,
    FLIGHT_DATA_DOCUMENTS_DIR,
    MEDIA_CATALOG_FILE,
    MEDIA_DOCUMENTS_DIR,
    SETTINGS_FILE,
)


# ===== checklist_store =====

class ChecklistStore:
    """Store checklist records locally until the SQLite layer is introduced."""

    # Purpose: Initialize this component and its state.
    def __init__(
        self,
        catalog_file: Path = CHECKLIST_CATALOG_FILE,
        documents_dir: Path = CHECKLIST_DOCUMENTS_DIR,
    ):
        self.catalog_file = Path(catalog_file)
        self.documents_dir = Path(documents_dir)

    # Purpose: Manage checklists.
    def list_checklists(self, rocket: str | None = None, flight: str | None = None) -> list[dict]:
        records = self._read_catalog()
        if rocket is not None:
            records = [record for record in records if record.get("rocket") == rocket]
        if flight is not None:
            records = [record for record in records if record.get("flight") == flight]
        return sorted(records, key=lambda record: record.get("imported_at", ""))

    # Purpose: Manage rockets.
    def rockets(self) -> list[str]:
        return sorted({record["rocket"] for record in self._read_catalog() if record.get("rocket")})

    # Purpose: Manage flights.
    def flights(self, rocket: str) -> list[str]:
        return sorted(
            {
                record["flight"]
                for record in self._read_catalog()
                if record.get("rocket") == rocket and record.get("flight")
            }
        )

    # Purpose: Add checklist.
    def add_checklist(self, source_file: str | Path, rocket_id: str, flight_id: str,
                      rocket: str, flight: str) -> dict:
        source = Path(source_file).expanduser().resolve(strict=True)
        if source.suffix.lower() != ".pdf":
            raise ValueError("Checklist files must be PDF documents.")
        if not rocket.strip() or not flight.strip():
            raise ValueError("Choose a rocket and flight for this checklist.")

        record_id = uuid.uuid4().hex
        self.documents_dir.mkdir(parents=True, exist_ok=True)
        self.catalog_file.parent.mkdir(parents=True, exist_ok=True)
        stored_file = self.documents_dir / f"{record_id}.pdf"
        shutil.copy2(source, stored_file)

        record = {
            "id": record_id,
            "rocket": rocket.strip(),
            "flight": flight.strip(),
            "rocket_id": rocket_id,
            "flight_id": flight_id,
            "file_name": source.name,
            "file_path": stored_file.relative_to(APP_ROOT).as_posix(),
            "imported_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        }
        try:
            records = self._read_catalog()
            records.append(record)
            temporary_file = self.catalog_file.with_suffix(".json.tmp")
            temporary_file.write_text(
                json.dumps(records, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            temporary_file.replace(self.catalog_file)
        except Exception:
            stored_file.unlink(missing_ok=True)
            raise
        return record

    # Purpose: Remove a checklist record and its app-managed PDF copy.
    def delete_checklist(self, record_id: str) -> None:
        """Remove a checklist record and its app-managed PDF copy."""
        records = self._read_catalog()
        record = next((item for item in records if item.get("id") == record_id), None)
        if record is None:
            raise ValueError("The selected checklist no longer exists.")

        stored_file = self.resolve_file(record)
        remaining = [item for item in records if item.get("id") != record_id]
        temporary_file = self.catalog_file.with_suffix(".json.tmp")
        self.catalog_file.parent.mkdir(parents=True, exist_ok=True)
        temporary_file.write_text(
            json.dumps(remaining, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        temporary_file.replace(self.catalog_file)
        stored_file.unlink(missing_ok=True)

    # Purpose: Delete all checklist records and PDFs assigned to one flight.
    def delete_for_flight(self, rocket_id: str, flight_id: str) -> None:
        """Delete all checklist records and PDFs assigned to one flight."""
        records = self._read_catalog()
        removed = [record for record in records
                   if record.get("rocket_id") == rocket_id and record.get("flight_id") == flight_id]
        remaining = [record for record in records if record not in removed]
        temporary_file = self.catalog_file.with_suffix(".json.tmp")
        self.catalog_file.parent.mkdir(parents=True, exist_ok=True)
        temporary_file.write_text(
            json.dumps(remaining, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        temporary_file.replace(self.catalog_file)
        for record in removed:
            self.resolve_file(record).unlink(missing_ok=True)

    # Purpose: Resolve a stored relative PDF path and ensure it remains app-local.
    def resolve_file(self, record: dict) -> Path:
        """Resolve a stored relative PDF path and ensure it remains app-local."""
        path = (APP_ROOT / record["file_path"]).resolve()
        if not path.is_relative_to(APP_ROOT):
            raise ValueError("Checklist path is outside the application data folder.")
        return path

    # Purpose: Read catalog.
    def _read_catalog(self) -> list[dict]:
        try:
            contents = self.catalog_file.read_text(encoding="utf-8")
        except FileNotFoundError:
            return []
        records = json.loads(contents)
        if not isinstance(records, list):
            raise ValueError("Checklist catalog must contain a JSON list.")
        return records


# ===== fleet_store =====

class FleetStore:
    # Purpose: Initialize this component and its state.
    def __init__(self, catalog_file: Path = FLEET_CATALOG_FILE):
        self.catalog_file = Path(catalog_file)

    # Purpose: Manage rockets.
    def rockets(self) -> list[dict]:
        return self._read()

    # Purpose: Get rocket.
    def get_rocket(self, rocket_id: str) -> dict | None:
        return next((r for r in self._read() if r["id"] == rocket_id), None)

    # Purpose: Manage flights.
    def flights(self, rocket_id: str) -> list[dict]:
        rocket = self.get_rocket(rocket_id)
        return rocket["flights"] if rocket else []

    # Purpose: Add rocket.
    def add_rocket(self, name: str, status: str = "Flying") -> dict:
        name = name.strip()
        if not name:
            raise ValueError("Enter a rocket name.")
        records = self._read()
        if any(r["name"].casefold() == name.casefold() for r in records):
            raise ValueError("A rocket with that name already exists.")
        rocket = {"id": uuid.uuid4().hex, "name": name, "status": status,
                  "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
                  "flights": []}
        records.append(rocket)
        self._write(records)
        return rocket

    # Purpose: Add flight.
    def add_flight(self, rocket_id: str, name: str, location: str = "") -> dict:
        name = name.strip()
        if not name:
            raise ValueError("Enter a flight name.")
        records = self._read()
        rocket = next((r for r in records if r["id"] == rocket_id), None)
        if rocket is None:
            raise ValueError("Select a rocket first.")
        if any(f["name"].casefold() == name.casefold() for f in rocket["flights"]):
            raise ValueError("That flight already exists for this rocket.")
        flight = {
            "id": uuid.uuid4().hex,
            "name": name,
            "location": location.strip(),
            "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        }
        rocket["flights"].append(flight)
        self._write(records)
        return flight

    # Purpose: Manage rocket.
    def rename_rocket(self, rocket_id: str, name: str) -> dict:
        name = name.strip()
        if not name:
            raise ValueError("Enter a rocket name.")
        records = self._read()
        rocket = next((r for r in records if r["id"] == rocket_id), None)
        if rocket is None:
            raise ValueError("The selected rocket no longer exists.")
        if any(r["id"] != rocket_id and r["name"].casefold() == name.casefold() for r in records):
            raise ValueError("A rocket with that name already exists.")
        rocket["name"] = name
        self._write(records)
        return rocket

    # Purpose: Set status.
    def set_status(self, rocket_id: str, status: str) -> dict:
        if status not in {"Flying", "Retired", "In Repair"}:
            raise ValueError("Choose Flying, Retired, or In Repair.")
        records = self._read()
        rocket = next((r for r in records if r["id"] == rocket_id), None)
        if rocket is None:
            raise ValueError("The selected rocket no longer exists.")
        rocket["status"] = status
        if status == "Retired":
            rocket.setdefault("retired_at", datetime.now().astimezone().isoformat(timespec="seconds"))
        else:
            rocket.pop("retired_at", None)
        self._write(records)
        return rocket

    # Purpose: Manage flight.
    def rename_flight(self, rocket_id: str, flight_id: str, name: str) -> dict:
        name = name.strip()
        if not name:
            raise ValueError("Enter a flight name.")
        records = self._read()
        rocket = next((r for r in records if r["id"] == rocket_id), None)
        if rocket is None:
            raise ValueError("The selected rocket no longer exists.")
        flight = next((f for f in rocket["flights"] if f["id"] == flight_id), None)
        if flight is None:
            raise ValueError("The selected flight no longer exists.")
        if any(f["id"] != flight_id and f["name"].casefold() == name.casefold()
               for f in rocket["flights"]):
            raise ValueError("That flight name already exists for this rocket.")
        flight["name"] = name
        self._write(records)
        return flight

    # Purpose: Remove flight.
    def remove_flight(self, rocket_id: str, flight_id: str) -> dict:
        records = self._read()
        rocket = next((r for r in records if r["id"] == rocket_id), None)
        if rocket is None:
            raise ValueError("The selected rocket no longer exists.")
        index = next((i for i, f in enumerate(rocket["flights"]) if f["id"] == flight_id), None)
        if index is None:
            raise ValueError("The selected flight no longer exists.")
        flight = rocket["flights"].pop(index)
        self._write(records)
        return flight

    # Purpose: Remove rocket.
    def remove_rocket(self, rocket_id: str) -> dict:
        records = self._read()
        rocket = next((r for r in records if r["id"] == rocket_id), None)
        if rocket is None:
            raise ValueError("The selected rocket no longer exists.")
        records = [r for r in records if r["id"] != rocket_id]
        self._write(records)
        return rocket

    # Purpose: Read read.
    def _read(self) -> list[dict]:
        try:
            records = json.loads(self.catalog_file.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        if not isinstance(records, list):
            raise ValueError("Fleet catalog must contain a JSON list.")
        return records

    # Purpose: Write write.
    def _write(self, records: list[dict]) -> None:
        self.catalog_file.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.catalog_file.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        temporary.replace(self.catalog_file)


# ===== flight_data_store =====

class FlightDataStore:
    # Purpose: Initialize this component and its state.
    def __init__(self, catalog_file=FLIGHT_DATA_CATALOG_FILE,
                 documents_dir=FLIGHT_DATA_DOCUMENTS_DIR):
        self.catalog_file = Path(catalog_file)
        self.documents_dir = Path(documents_dir)

    # Purpose: Manage files.
    def list_files(self, rocket_id: str | None = None, flight_id: str | None = None) -> list[dict]:
        records = self._read()
        if rocket_id is not None:
            records = [r for r in records if r.get("rocket_id") == rocket_id]
        if flight_id is not None:
            records = [r for r in records if r.get("flight_id") == flight_id]
        return sorted(records, key=lambda r: r.get("imported_at", ""))

    def add_recording(self, name, rocket_id, flight_id, columns, rows):
        """Finalize time-series rows in the normal managed flight-data catalog."""
        name = Path(name.strip()).name
        if not name or name in (".", ".."):
            raise ValueError("Enter a dataset name.")
        if not name.lower().endswith(".csv"):
            name += ".csv"
        record_id = uuid.uuid4().hex
        folder = self.documents_dir / rocket_id / flight_id
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / f"{record_id}.csv"
        with target.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(columns)
            writer.writerows(rows)
            stream.flush()
            os.fsync(stream.fileno())
        record = {"id": record_id, "rocket_id": rocket_id, "flight_id": flight_id,
                  "file_name": name, "file_path": target.relative_to(APP_ROOT).as_posix(),
                  "columns": list(columns), "row_count": len(rows),
                  "imported_at": datetime.now().astimezone().isoformat(timespec="seconds")}
        self._append(record)
        return record

    # Purpose: Add files.
    def add_files(self, paths, rocket_id: str, flight_id: str) -> list[dict]:
        added = []
        for source_value in paths:
            source = Path(source_value).expanduser().resolve(strict=True)
            if source.suffix.lower() != ".csv":
                raise ValueError("Flight data files must be CSV files.")
            with source.open("r", encoding="utf-8-sig", newline="") as stream:
                columns, rows = self._read_table(stream)
                if not columns:
                    raise ValueError(f"{source.name} does not contain a CSV header row.")

            record_id = uuid.uuid4().hex
            folder = self.documents_dir / rocket_id / flight_id
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / f"{record_id}.csv"
            shutil.copy2(source, target)
            record = {
                "id": record_id,
                "rocket_id": rocket_id,
                "flight_id": flight_id,
                "file_name": source.name,
                "file_path": target.relative_to(APP_ROOT).as_posix(),
                "columns": columns,
                "row_count": len(rows),
                "imported_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            }
            self._append(record)
            added.append(record)
        return added

    # Purpose: Read rows.
    def read_rows(self, record: dict) -> list[dict[str, str]]:
        path = self.resolve_file(record)
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            _, rows = self._read_table(stream)
        return rows

    # Purpose: Find the measurement header and return normalized columns and rows.
    def _read_table(self, stream) -> tuple[list[str], list[dict[str, str]]]:
        source_rows = list(csv.reader(stream))
        header_index = 0
        for index, row in enumerate(source_rows):
            labels = [cell.strip().casefold() for cell in row if cell.strip()]
            has_time_label = any(
                label == "met" or label.startswith("met ") or "time" in label
                for label in labels
            )
            if len(labels) >= 2 and has_time_label:
                header_index = index
                break

        columns = [cell.strip() for cell in source_rows[header_index]] if source_rows else []
        rows = []
        for values in source_rows[header_index + 1:]:
            if not any(value.strip() for value in values):
                continue
            rows.append({
                column: values[column_index].strip() if column_index < len(values) else ""
                for column_index, column in enumerate(columns)
            })
        return columns, rows

    # Purpose: Resolve file.
    def resolve_file(self, record: dict) -> Path:
        path = (APP_ROOT / record["file_path"]).resolve()
        if not path.is_relative_to(APP_ROOT):
            raise ValueError("CSV file path is outside the application data folder.")
        return path

    # Purpose: Remove one dataset from the active catalog without deleting its CSV.
    def delete_dataset(self, record_id: str) -> None:
        records = self._read()
        remaining = [record for record in records if record.get("id") != record_id]
        if len(remaining) != len(records):
            self._write(remaining)

    # Purpose: Delete for flight.
    def delete_for_flight(self, rocket_id: str, flight_id: str) -> None:
        records = self._read()
        removed = [r for r in records
                   if r.get("rocket_id") == rocket_id and r.get("flight_id") == flight_id]
        remaining = [r for r in records if r not in removed]
        self._write(remaining)
        for record in removed:
            self.resolve_file(record).unlink(missing_ok=True)

    # Purpose: Manage append.
    def _append(self, record):
        records = self._read()
        records.append(record)
        self._write(records)

    # Purpose: Read read.
    def _read(self) -> list[dict]:
        try:
            data = json.loads(self.catalog_file.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        if not isinstance(data, list):
            raise ValueError("Flight data catalog must contain a JSON list.")
        return data

    # Purpose: Write write.
    def _write(self, records):
        self.catalog_file.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.catalog_file.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        temporary.replace(self.catalog_file)


# ===== media_store =====

class MediaStore:
    # Purpose: Initialize this component and its state.
    def __init__(self, catalog_file=MEDIA_CATALOG_FILE, documents_dir=MEDIA_DOCUMENTS_DIR):
        self.catalog_file = Path(catalog_file)
        self.documents_dir = Path(documents_dir)

    # Purpose: Manage media.
    def list_media(self, rocket_id: str | None = None, flight_id: str | None = None,
                   kind: str | None = None) -> list[dict]:
        scope = "flight" if flight_id is not None else "rocket" if rocket_id is not None else "all"
        return self.list_collection(scope, rocket_id, flight_id, kind or "Both")

    # Purpose: Query one media collection and its independent media type filter.
    def list_collection(self, scope="all", rocket_id=None, flight_id=None,
                        media_type="Both") -> list[dict]:
        records = self._read()
        if scope == "rocket":
            records = [r for r in records if r.get("rocket_id") == rocket_id]
        elif scope == "flight":
            records = [r for r in records if r.get("rocket_id") == rocket_id
                       and r.get("flight_id") == flight_id]
        elif scope == "unassigned":
            records = [r for r in records if not r.get("rocket_id") or not r.get("flight_id")]
        elif scope != "all":
            raise ValueError(f"Unknown media collection: {scope}")
        if media_type in {"Images", "Videos"}:
            records = [r for r in records if r.get("kind") == media_type]
        elif media_type != "Both":
            raise ValueError(f"Unknown media type filter: {media_type}")
        return sorted(records, key=lambda r: r.get("imported_at", ""))

    # Purpose: Add files.
    def add_files(self, paths, rocket_id: str | None = None,
                  flight_id: str | None = None) -> list[dict]:
        if flight_id is not None and rocket_id is None:
            raise ValueError("A flight must belong to a selected rocket.")
        if rocket_id is not None and flight_id is None:
            raise ValueError("Choose a flight or import the files as unassigned.")
        added = []
        for source_value in paths:
            source = Path(source_value).expanduser().resolve(strict=True)
            suffix = source.suffix.lower()
            if suffix not in {".jpg", ".jpeg", ".png", ".webp", ".mp4"}:
                raise ValueError("Media accepts JPG, PNG, WEBP images and MP4 videos only.")
            record_id = uuid.uuid4().hex
            kind = "Videos" if suffix == ".mp4" else "Images"
            folder = (self.documents_dir / "Unassigned" / kind if rocket_id is None
                      else self.documents_dir / rocket_id / flight_id / kind)
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / f"{record_id}{suffix}"
            shutil.copy2(source, target)
            record = {
                "id": record_id,
                "rocket_id": rocket_id,
                "flight_id": flight_id,
                "kind": kind,
                "file_name": source.name,
                "file_path": target.relative_to(APP_ROOT).as_posix(),
                "imported_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            }
            self._append(record)
            added.append(record)
        return added

    # Purpose: Resolve file.
    def resolve_file(self, record: dict) -> Path:
        path = (APP_ROOT / record["file_path"]).resolve()
        if not path.is_relative_to(APP_ROOT):
            raise ValueError("Media file path is outside the application data folder.")
        return path

    # Purpose: Delete items.
    def delete_items(self, record_ids) -> None:
        wanted = set(record_ids)
        records = self._read()
        removed = [r for r in records if r.get("id") in wanted]
        self._write([r for r in records if r.get("id") not in wanted])
        for record in removed:
            self.resolve_file(record).unlink(missing_ok=True)

    # Purpose: Delete for flight.
    def delete_for_flight(self, rocket_id: str, flight_id: str) -> None:
        records = [r for r in self._read()
                   if r.get("rocket_id") == rocket_id and r.get("flight_id") == flight_id]
        self.delete_items(r["id"] for r in records)

    # Purpose: Manage append.
    def _append(self, record):
        records = self._read()
        records.append(record)
        self._write(records)

    # Purpose: Read read.
    def _read(self) -> list[dict]:
        try:
            data = json.loads(self.catalog_file.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        if not isinstance(data, list):
            raise ValueError("Media catalog must contain a JSON list.")
        return data

    # Purpose: Write write.
    def _write(self, records):
        self.catalog_file.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.catalog_file.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        temporary.replace(self.catalog_file)


# ===== export_store =====

class ExportStore:
    # Purpose: Initialize this component and its state.
    def __init__(self):
        self.fleet = FleetStore()
        self.checklists = ChecklistStore()
        self.media = MediaStore()
        self.flight_data = FlightDataStore()

    # Purpose: Export rocket.
    def export_rocket(self, rocket_id: str, destination: Path) -> Path:
        rocket = self.fleet.get_rocket(rocket_id)
        if rocket is None:
            raise ValueError("The selected rocket no longer exists.")
        folder = self._new_folder(destination, rocket["name"])
        (folder / "Rocket.json").write_text(
            json.dumps(rocket, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        for flight in rocket.get("flights", []):
            self._copy_flight(rocket, flight, folder / self._safe_name(flight["name"]))
        return folder

    # Purpose: Export flight.
    def export_flight(self, rocket_id: str, flight_id: str, destination: Path) -> Path:
        rocket = self.fleet.get_rocket(rocket_id)
        if rocket is None:
            raise ValueError("The selected rocket no longer exists.")
        flight = next((f for f in rocket.get("flights", []) if f["id"] == flight_id), None)
        if flight is None:
            raise ValueError("The selected flight no longer exists.")
        folder = self._new_folder(destination, flight["name"])
        self._copy_flight(rocket, flight, folder)
        return folder

    # Purpose: Copy flight.
    def _copy_flight(self, rocket: dict, flight: dict, folder: Path):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "Flight.json").write_text(
            json.dumps({"rocket": rocket["name"], "flight": flight},
                       indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        checklist_folder = folder / "Checklists"
        for record in self.checklists.list_checklists():
            if record.get("rocket_id") == rocket["id"] and record.get("flight_id") == flight["id"]:
                self._copy_record(self.checklists.resolve_file(record), checklist_folder,
                                  record.get("file_name", "checklist.pdf"), record["id"])

        for record in self.media.list_media(rocket["id"], flight["id"]):
            target = folder / "Media" / record.get("kind", "Media")
            self._copy_record(self.media.resolve_file(record), target,
                              record.get("file_name", "media"), record["id"])

        for record in self.flight_data.list_files(rocket["id"], flight["id"]):
            self._copy_record(self.flight_data.resolve_file(record), folder / "FlightData",
                              record.get("file_name", "flight_data.csv"), record["id"])

    # Purpose: Copy record.
    @staticmethod
    def _copy_record(source: Path, directory: Path, filename: str, record_id: str):
        if not source.is_file():
            return
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / filename
        if target.exists():
            target = directory / f"{target.stem}_{record_id[:6]}{target.suffix}"
        shutil.copy2(source, target)

    # Purpose: Manage name.
    @staticmethod
    def _safe_name(name: str) -> str:
        cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", name).strip(" .")
        return cleaned or "PAL 9000 Export"

    # Purpose: Manage folder.
    def _new_folder(self, destination: Path, name: str) -> Path:
        destination = Path(destination).expanduser().resolve()
        destination.mkdir(parents=True, exist_ok=True)
        base = destination / self._safe_name(name)
        target = base
        index = 2
        while target.exists():
            target = destination / f"{base.name} ({index})"
            index += 1
        target.mkdir()
        return target


# ===== settings_store =====

# Purpose: Load settings, filling missing or invalid lines with safe defaults.
def load_settings() -> dict[str, str]:
    """Load settings, filling missing or invalid lines with safe defaults."""
    try:
        lines = SETTINGS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        lines = []

    language = lines[0] if len(lines) > 0 else DEFAULT_SETTINGS["language"]
    appearance = lines[1] if len(lines) > 1 else DEFAULT_SETTINGS["appearance"]
    scale = lines[2] if len(lines) > 2 else DEFAULT_SETTINGS["scale"]
    confirm_flight_data_removal = lines[3] if len(lines) > 3 else DEFAULT_SETTINGS["confirm_flight_data_removal"]

    if language not in TRANSLATIONS:
        language = DEFAULT_SETTINGS["language"]
    if appearance not in ("Light", "Dark", "System"):
        appearance = DEFAULT_SETTINGS["appearance"]
    if scale not in ("80%", "90%", "100%", "110%", "120%"):
        scale = DEFAULT_SETTINGS["scale"]
    if confirm_flight_data_removal not in ("Yes", "No"):
        confirm_flight_data_removal = DEFAULT_SETTINGS["confirm_flight_data_removal"]

    return {"language": language, "appearance": appearance, "scale": scale,
            "confirm_flight_data_removal": confirm_flight_data_removal}


# Purpose: Persist settings, preserving backward compatibility with older files.
def save_settings(settings: dict[str, str]) -> None:
    """Persist app settings, including the dataset removal confirmation choice."""
    values = (
        settings.get("language", DEFAULT_SETTINGS["language"]),
        settings.get("appearance", DEFAULT_SETTINGS["appearance"]),
        settings.get("scale", DEFAULT_SETTINGS["scale"]),
        settings.get("confirm_flight_data_removal", DEFAULT_SETTINGS["confirm_flight_data_removal"]),
    )
    SETTINGS_FILE.write_text("\n".join(values) + "\n", encoding="utf-8")
