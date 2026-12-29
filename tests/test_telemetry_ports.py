"""Regression tests for telemetry serial discovery and selection."""

import unittest
import time
from types import SimpleNamespace
from unittest.mock import patch

import customtkinter as ctk
from serial.tools import list_ports

from pal9000.pages.telemetry import TelemetryPage, available_serial_ports
from pal9000.support.core import ERROR, SUCCESS, SURFACE, PlotCanvas
from pal9000.support.telemetry_dashboard import TelemetryDashboard
from pal9000.support.telemetry_plot import TelemetryPlot


def port(device, description="n/a"):
    return SimpleNamespace(device=device, description=description)


class DiscoveryTests(unittest.TestCase):
    def test_discovery_returns_all_ports_and_propagates_errors(self):
        with patch.object(list_ports, "comports", return_value=[port("COM9"), port("COM3"), port("COM7")]):
            self.assertEqual([p.device for p in available_serial_ports()], ["COM3", "COM7", "COM9"])
        with patch.object(list_ports, "comports", return_value=[]):
            self.assertEqual(available_serial_ports(), [])
        with patch.object(list_ports, "comports", side_effect=OSError("enumeration failed")):
            with self.assertRaisesRegex(OSError, "enumeration failed"):
                available_serial_ports()


class PortSelectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = ctk.CTk()

    @classmethod
    def tearDownClass(cls):
        cls.root.destroy()

    def setUp(self):
        with patch("pal9000.pages.telemetry.available_serial_ports", return_value=[]):
            self.page = TelemetryPage(self.root)

    def tearDown(self):
        self.page.destroy()

    def test_refresh_preserves_selected_port_and_handles_device_changes(self):
        self.page._apply_ports([port("COM3", "Receiver"), port("COM7"), port("COM9", "Adapter")])
        self.assertEqual(len(self.page._ports), 3)
        self.page._select_port("COM7")
        self.page._apply_ports([port("COM7", "Updated description"), port("COM10", "New")])
        self.assertEqual(self.page.port, "COM7")
        self.assertEqual(self.page.port_selector.get(), "COM7 — Updated description")
        self.page._apply_ports([port("COM10", "New")])
        self.assertIsNone(self.page.port)
        self.assertEqual(self.page.port_selector.get(), "Select port")
        self.page._apply_ports([])
        self.assertEqual(self.page.port_selector.cget("state"), "disabled")
        self.assertIn("No serial ports", self.page.port_message.cget("text"))

    def test_error_is_visible_without_erasing_last_known_selection(self):
        self.page._apply_ports([port("COM3")])
        self.page._select_port("COM3")
        self.page._apply_ports(None, OSError("access denied"))
        self.assertEqual(self.page.port, "COM3")
        self.assertIn("access denied", self.page.port_message.cget("text"))

    def test_background_refresh_updates_dropdown(self):
        deadline = time.monotonic() + 3
        while self.page._port_scan_running and time.monotonic() < deadline:
            self.root.update()
            time.sleep(0.01)
        self.assertFalse(self.page._port_scan_running)
        with patch("pal9000.pages.telemetry.available_serial_ports", return_value=[port("COM8", "Receiver")]):
            self.page._refresh_ports()
            deadline = time.monotonic() + 3
            while self.page._port_scan_running and time.monotonic() < deadline:
                self.root.update()
                time.sleep(0.01)
        self.assertFalse(self.page._port_scan_running)
        self.assertEqual(list(self.page._ports.values()), ["COM8"])
        self.assertEqual(self.page.port_selector.cget("state"), "normal")

    def test_dashboard_signal_state_and_responsive_readings(self):
        dashboard = TelemetryDashboard(self.root)
        dashboard.pack(fill="both", expand=True)
        self.root.geometry("1100x700")
        self.root.update()
        altitude_label = dashboard._reading_text[0]
        altitude_value = dashboard.values["Altitude"]
        self.assertEqual(altitude_label.cget("font"), altitude_value.cget("font"))
        self.assertGreater(altitude_label.cget("font")[1], dashboard.values["MET"].cget("font")[1])
        wdt = dashboard.values["WDT"]
        first_y = wdt.winfo_y()
        self.root.geometry("1100x900")
        self.root.update()
        self.assertGreater(wdt.winfo_y(), first_y)
        self.assertLessEqual(dashboard._readings.winfo_height() - (wdt.winfo_y() + wdt.winfo_height()), 24)
        for state, expected in (("simulated", SUCCESS), ("lost", ERROR), ("idle", SURFACE)):
            dashboard.set_signal_state(state)
            self.assertEqual(dashboard._readings.cget("fg_color"), expected)
        self.assertEqual(dashboard._separator.winfo_x(), altitude_label.winfo_x())
        self.assertEqual(dashboard._separator.winfo_x() + dashboard._separator.winfo_width(),
                         altitude_value.winfo_x() + altitude_value.winfo_width())
        self.assertTrue(all(widget.cget("font")[2] == "bold" for widget in dashboard._reading_text))
        self.assertEqual(altitude_value.cget("font")[1], 35)
        self.assertEqual(altitude_value.grid_info()["pady"], (36, 0))
        battery = dashboard.values["Battery"]
        self.assertGreaterEqual(battery.winfo_y() - (altitude_value.winfo_y() + altitude_value.winfo_height()), 0)
        for key, widget in dashboard.values.items():
            if key != "Altitude":
                self.assertEqual(widget.cget("font")[1], 25)
        mach, accx = dashboard.values["Mach"], dashboard.values["Acc X"]
        self.assertEqual(accx.winfo_y() - (mach.winfo_y() + mach.winfo_height()), 50)
        self.assertAlmostEqual(dashboard._separator.winfo_y() + dashboard._separator.winfo_height() / 2,
                               (mach.winfo_y() + mach.winfo_height() + accx.winfo_y()) / 2, delta=1)
        self.assertAlmostEqual(dashboard._separator.winfo_y() + dashboard._separator.winfo_height() / 2,
                               dashboard._readings.winfo_height() / 2, delta=1)
        for group in (("Battery", "MET", "Temperature", "State", "Vertical speed", "Mach"),
                      ("Acc X", "Acc Y", "Acc Z", "Gyr X", "Gyr Y", "Gyr Z")):
            positions = [dashboard.values[key].winfo_y() for key in group]
            self.assertEqual([b - a for a, b in zip(positions, positions[1:])], [32] * 5)
        summary = dashboard._summary
        for value in dashboard.summary.values():
            self.assertGreater(value.winfo_y(), 0)
            self.assertLess(value.winfo_y() + value.winfo_height(), summary.winfo_height())
        self.assertFalse(any(isinstance(widget, ctk.CTkFrame) for widget in summary.winfo_children()))
        dashboard.destroy()

    def test_live_dashboard_fills_viewport_on_resize(self):
        self.page.pack(fill="both", expand=True)
        self.page.setup.grid_remove()
        self.page.live_view.grid(row=1, column=0, padx=24, sticky="nsew")
        self.page.status.configure(text="Simulated test saved. Open Fleet or Flight Data to inspect it.")
        measurements = []
        for size in ("1400x800", "1400x1000", "1400x900"):
            self.root.geometry(size)
            self.root.update()
            self.root.update_idletasks()
            dashboard = self.page.dashboard
            viewport = self.page.live_view._parent_canvas
            self.assertFalse(dashboard._stacked)
            self.assertAlmostEqual(dashboard.winfo_rooty() + dashboard.winfo_height(),
                                   viewport.winfo_rooty() + viewport.winfo_height(), delta=2)
            self.assertEqual(dashboard._readings.winfo_height(), dashboard.winfo_height())
            self.assertEqual(dashboard._summary.winfo_y() + dashboard._summary.winfo_height(),
                             dashboard.winfo_height())
            measurements.append((dashboard.plot.winfo_height(), dashboard._summary.winfo_height(),
                                 dashboard._readings.winfo_width(), dashboard._chart.winfo_width(),
                                 dashboard._summary.winfo_width()))
        self.assertGreater(measurements[1][0], measurements[0][0])
        self.assertGreater(measurements[1][0], measurements[2][0])
        self.assertEqual(len({m[1:] for m in measurements}), 1)

    def test_live_plot_reuses_flight_hover_during_redraw_and_zoom(self):
        self.root.geometry("900x700")
        flight_plot = PlotCanvas(self.root, height=300)
        live_plot = TelemetryPlot(self.root, height=300)
        flight_plot.pack(fill="both", expand=True)
        live_plot.pack(fill="both", expand=True)
        self.root.update()
        points = [(0, 0), (5, 10), (10, 0)]
        def update(plot, samples):
            plot.set_series([{"label": "Altitude (m)", "unit": "m", "points": samples}])
            self.root.update()
        def pointer(plot):
            left, top, right, bottom = plot._plot_rect
            xmin, xmax, _, _ = plot._bounds_cache
            ymin, ymax = plot.series[0]["_axis_range"]
            return SimpleNamespace(x=round(left + (5 - xmin) / (xmax - xmin) * (right - left)),
                                   y=round(bottom - (10 - ymin) / (ymax - ymin) * (bottom - top)))
        update(flight_plot, points)
        update(live_plot, points)
        flight_plot._hover(pointer(flight_plot))
        live_plot._track_hover(pointer(live_plot))
        self.assertEqual(flight_plot.itemcget(flight_plot._hover_items[2], "text"),
                         live_plot.itemcget(live_plot._hover_items[2], "text"))
        update(live_plot, points + [(10, 0)])
        self.assertEqual(live_plot.itemcget(live_plot._hover_items[0], "state"), "normal")
        event = pointer(live_plot)
        live_plot._wheel_zoom(SimpleNamespace(x=event.x, y=event.y, num=None, delta=120))
        live_plot._track_hover(pointer(live_plot))
        self.assertEqual(live_plot.itemcget(live_plot._hover_items[0], "state"), "normal")
        live_plot.reset_zoom()
        live_plot._track_hover(pointer(live_plot))
        self.assertEqual(live_plot.itemcget(live_plot._hover_items[0], "state"), "normal")
        flight_plot.destroy()
        live_plot.destroy()

    def test_both_plots_wheel_pan_and_reset(self):
        self.root.geometry("900x700")
        for plot_type in (PlotCanvas, TelemetryPlot):
            plot = plot_type(self.root, height=300)
            plot.pack(fill="both", expand=True)
            plot.set_series([{"label": "Altitude", "points": [(0, 0), (50, 10), (100, 0)]}])
            self.root.update()
            left, top, right, bottom = plot._plot_rect
            x, y = int(left + (right-left)*0.4), int((top+bottom)/2)
            self.assertEqual(plot._wheel_zoom(SimpleNamespace(x=x, y=y, num=None, delta=120)), "break")
            lo, hi = plot.view
            self.assertAlmostEqual(lo + .4*(hi-lo), 40, delta=0.3)
            plot._begin_pan(SimpleNamespace(x=x, y=y))
            plot._drag_pan(SimpleNamespace(x=x-100, y=y))
            self.assertGreater(plot.view[0], lo)
            self.assertLessEqual(plot.view[1], 100)
            plot.reset_zoom()
            self.assertIsNone(plot.view)
            self.assertIsNone(plot.drag_origin)
            self.assertIsNone(plot._wheel_zoom(SimpleNamespace(x=0, y=0, num=None, delta=120)))
            plot.destroy()


if __name__ == "__main__":
    unittest.main()
