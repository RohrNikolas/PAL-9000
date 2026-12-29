"""Exercise shared plot gestures with imported and simulated flight data."""

import csv
import tempfile
import unittest
from pathlib import Path

import customtkinter as ctk

from pal9000.pages.telemetry import simulated_sample
from pal9000.support.core import APP_ROOT, DatasetPlots
from pal9000.support.stores import FlightDataStore
from pal9000.support.telemetry_plot import TelemetryPlot


class PlotInteractionTests(unittest.TestCase):
    def setUp(self):
        try:
            self.root = ctk.CTk()
        except Exception as exc:
            self.skipTest(f"Tk display unavailable: {exc}")
        self.root.geometry("1000x800+0+0")
        self.root.update()

    def tearDown(self):
        if hasattr(self, "root"):
            self.root.destroy()

    def exercise_plot(self, plot):
        self.root.update()
        left, top, right, bottom = plot._plot_rect
        y = int((top + bottom) / 2)
        x0 = int(left + (right - left) * .2)
        x1 = int(left + (right - left) * .8)
        ranges = [s["_axis_range"] for s in plot.series]
        plot.event_generate("<ButtonPress-1>", x=x0, y=y)
        plot.event_generate("<B1-Motion>", x=x1, y=y)
        self.root.update()
        rect = plot.find_withtag("zoom-selection")
        self.assertEqual(len(rect), 1)
        self.assertEqual(plot.coords(rect[0])[1::2], [float(top), float(bottom)])
        plot.draw()  # Live telemetry updates redraw while the button is held.
        self.assertEqual(len(plot.find_withtag("zoom-selection")), 1)
        plot.event_generate("<ButtonRelease-1>", x=x1, y=y)
        self.root.update()
        self.assertFalse(plot.find_withtag("zoom-selection"))
        self.assertIsNotNone(plot.view)
        self.assertEqual(ranges, [s["_axis_range"] for s in plot.series])
        initial = plot.view
        plot.event_generate("<MouseWheel>", x=x1, y=y, delta=120)
        self.root.update()
        self.assertLess(plot.view[1] - plot.view[0], initial[1] - initial[0])
        before_pan = plot.view
        plot.event_generate("<ButtonPress-3>", x=x1, y=y)
        plot.event_generate("<B3-Motion>", x=x0, y=y)
        plot.event_generate("<ButtonRelease-3>", x=x0, y=y)
        self.root.update()
        self.assertNotEqual(plot.view, before_pan)
        before_shift_pan = plot.view
        plot.event_generate("<ButtonPress-1>", x=x0, y=y, state=1)
        plot.event_generate("<B1-Motion>", x=x1, y=y, state=257)
        plot.event_generate("<ButtonRelease-1>", x=x1, y=y, state=1)
        self.root.update()
        self.assertNotEqual(plot.view, before_shift_pan)
        before_wheel_out = plot.view[1] - plot.view[0]
        plot.event_generate("<MouseWheel>", x=x1, y=y, delta=-120)
        self.root.update()
        self.assertGreater(plot.view[1] - plot.view[0], before_wheel_out)
        xmin, xmax = plot.view
        point = min(plot.series[0]["points"], key=lambda p: abs(p[0] - (xmin + xmax) / 2))
        lo, hi = plot.series[0]["_axis_range"]
        px = int(left + (point[0] - xmin) / (xmax - xmin) * (right - left))
        py = int(bottom - (point[1] - lo) / (hi - lo) * (bottom - top))
        plot.event_generate("<Motion>", x=px, y=py)
        self.root.update()
        self.assertIn(f"MET: {point[0]:.1f} s", plot.itemcget(plot._hover_items[2], "text"))
        plot.reset_zoom()
        self.assertIsNone(plot.view)
        plot.event_generate("<ButtonPress-1>", x=x0, y=y)
        plot.event_generate("<B1-Motion>", x=int(right + 100), y=y)
        plot.event_generate("<ButtonRelease-1>", x=int(right + 100), y=y)
        self.assertAlmostEqual(plot.view[1], plot._time_extent()[1])
        plot.reset_zoom()
        plot.event_generate("<ButtonPress-1>", x=x0, y=y)
        plot.event_generate("<ButtonRelease-1>", x=x0 + 2, y=y)
        self.assertIsNone(plot.view)
        point = plot.series[0]["points"][len(plot.series[0]["points"]) // 2]
        lo, hi = plot.series[0]["_axis_range"]
        xmin, xmax, _, _ = plot._bounds_cache
        px = int(left + (point[0] - xmin) / (xmax - xmin) * (right - left))
        py = int(bottom - (point[1] - lo) / (hi - lo) * (bottom - top))
        plot.event_generate("<Motion>", x=px, y=py)
        self.root.update()
        self.assertIsNotNone(plot._hover_items)
        self.assertEqual(plot.itemcget(plot._hover_items[2], "state"), "normal")

    def test_imported_flight_csv(self):
        with tempfile.TemporaryDirectory(dir=APP_ROOT) as folder:
            path = Path(folder)
            source = path / "flight.csv"
            with source.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["Time (s)", "Altitude (m)", "Speed (m/s)"])
                writer.writerows((i, i * 2, i * 3) for i in range(101))
            store = FlightDataStore(path / "index.json", path / "data")
            record = store.add_files([source], "rocket", "flight")[0]
            dataset = DatasetPlots(self.root, record, store.read_rows(record))
            dataset.pack(fill="both", expand=True)
            dataset.main_plot.set_series(list(dataset.series.values()))
            self.exercise_plot(dataset.main_plot)

    def test_simulated_telemetry(self):
        plot = TelemetryPlot(self.root, height=500)
        plot.pack(fill="both", expand=True)
        samples = [simulated_sample(t) for t in range(101)]
        plot.set_series([{"label": "Altitude", "unit": "m", "points": [(t, float(row[1])) for t, row in enumerate(samples)]}])
        self.exercise_plot(plot)


if __name__ == "__main__":
    unittest.main()
