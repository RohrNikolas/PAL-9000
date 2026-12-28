"""Verify simulated recordings use the managed flight-data catalog."""

import tempfile
import unittest
from pathlib import Path

from pal9000.pages.telemetry import SIMULATED_COLUMNS, simulated_sample
from pal9000.support.core import APP_ROOT
from pal9000.support.stores import FlightDataStore


class RecordingTests(unittest.TestCase):
    def test_full_profile_is_registered_and_round_trips(self):
        with tempfile.TemporaryDirectory(dir=APP_ROOT) as folder:
            root = Path(folder)
            store = FlightDataStore(root / "flight_data.json", root / "FlightData")
            rows = [simulated_sample(t) for t in range(121)]
            record = store.add_recording("SIMULATED - test", "rocket", "flight", SIMULATED_COLUMNS, rows)
            self.assertEqual(record["row_count"], 121)
            self.assertEqual(store.list_files("rocket", "flight"), [record])
            self.assertTrue(store.resolve_file(record).is_file())
            saved = store.read_rows(record)
            self.assertEqual([[row[column] for column in SIMULATED_COLUMNS] for row in saved],
                             [[str(value) for value in row] for row in rows])


if __name__ == "__main__":
    unittest.main()
