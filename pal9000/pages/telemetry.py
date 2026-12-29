"""Telemetry dashboard and an explicitly simulated preview."""

import queue
import threading
import time
from datetime import datetime
from tkinter import TclError

import customtkinter as ctk

from pal9000.dialogs.common import ask_yes_no, show_message
from pal9000.dialogs.telemetry_destination import choose_telemetry_destination
from pal9000.support.core import (
    BLUE, BLUE_HOVER, ERROR, FONT_BODY, FONT_DISPLAY, FONT_SIZES,
    MUTED, PAGE_GUTTER, SURFACE_ALT, TEXT,
)
from pal9000.support.stores import FleetStore, FlightDataStore
from pal9000.support.telemetry_dashboard import TelemetryDashboard


def available_serial_ports():
    """Discover OS serial ports without opening or filtering devices."""
    from serial.tools import list_ports
    return sorted(list_ports.comports(), key=lambda item: item.device.casefold())


SIMULATED_COLUMNS = ("MET (sec)", "Altitude (Meters)", "Voltage (V)", "Temperature (C)",
                     "Vertical speed (m/s)", "Mach", "AccX (m/s^2)", "AccY (m/s^2)",
                     "AccZ (m/s^2)", "GyrX (DPS)", "GyrY (DPS)", "GyrZ (DPS)", "WDT (sec)", "Flight state")


def simulated_sample(elapsed):
    """A clearly simulated, smooth ascent and descent lasting 120 seconds."""
    phase = min(max(elapsed, 0), 120)
    altitude = max(0.0, 2 * phase - phase * phase / 60)
    speed = 2 - phase / 30 if phase < 120 else 0.0
    state = "SIM ASCENT" if phase < 60 else "SIM DESCENT" if phase < 120 else "SIM LANDED"
    return (round(elapsed, 3), round(altitude, 3), 8.2, 20.0, round(speed, 3),
            round(abs(speed) / 343, 5), 0.0, 9.777, 0.0, 0.0, 0.0, 0.0, 0.0, state)


class TelemetryPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.fleet = FleetStore()
        self.rocket = self.flight = self.port = None
        self.dataset_name = None
        self._test_job = None
        self._test_started = None
        self._test_points = []
        self._test_samples = []
        self._ports = {}
        self._port_results = queue.Queue()
        self._port_scan_running = False
        self._port_scan_job = None
        self._port_poll_job = None
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        self._toolbar = toolbar
        toolbar.grid(row=0, column=0, padx=PAGE_GUTTER, pady=(16, 8), sticky="ew")
        toolbar.grid_columnconfigure(2, weight=1)
        self.refresh_button = ctk.CTkButton(toolbar, text="Refresh", width=64, fg_color=BLUE, hover_color=BLUE_HOVER,
                      font=(FONT_BODY, FONT_SIZES["body"]),
                      command=self._refresh_ports)
        self.refresh_button.grid(row=0, column=1, padx=(0, 8))
        self.port_selector = ctk.CTkOptionMenu(toolbar, values=["Scanning…"], width=150,
                                               command=self._select_port, state="disabled", dynamic_resizing=False,
                                               fg_color=SURFACE_ALT, button_color=BLUE, button_hover_color=BLUE_HOVER,
                                               text_color=TEXT, font=(FONT_BODY, FONT_SIZES["body"]),
                                               dropdown_font=(FONT_BODY, FONT_SIZES["body"]))
        self.port_selector.set("Scanning…")
        self.port_selector.grid(row=0, column=0, padx=(0, 8))
        self.stop_button = ctk.CTkButton(toolbar, text="Stop receiving", width=128, fg_color="#B42318", hover_color="#8F1B13",
                                         text_color="white", font=(FONT_BODY, FONT_SIZES["body"]),
                                         command=self._stop_test, state="disabled")
        self.stop_button.grid(row=0, column=3, padx=(0, 8), sticky="e")
        self.back_button = ctk.CTkButton(toolbar, text="Back to setup", command=self._show_setup,
                                         state="disabled", width=110, font=(FONT_BODY, FONT_SIZES["body"]))
        self.back_button.grid(row=0, column=4, sticky="e")
        self._compact_toolbar = None
        self.bind("<Configure>", self._fit_toolbar, add="+")
        self.port_message = ctk.CTkLabel(toolbar, text="", text_color=MUTED,
                                          font=(FONT_BODY, FONT_SIZES["supporting"]), anchor="w", justify="left",
                                          wraplength=400)

        self.setup = ctk.CTkFrame(self, fg_color="transparent")
        self.setup.grid(row=1, column=0, padx=PAGE_GUTTER, pady=(8, PAGE_GUTTER), sticky="nsew")
        self.setup.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self.setup, text="Telemetry", font=(FONT_DISPLAY, FONT_SIZES["page_title"]),
                     text_color=TEXT).grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(self.setup, text="Choose a rocket, flight and dataset name before starting.",
                     text_color=TEXT, font=(FONT_BODY, FONT_SIZES["body"]), anchor="w", wraplength=600).grid(row=1, column=0, pady=(16, 8), sticky="ew")
        ctk.CTkButton(self.setup, text="Choose destination", font=(FONT_BODY, FONT_SIZES["body"]), command=self._choose_destination).grid(
            row=2, column=0, pady=8, sticky="w")
        self.destination_label = ctk.CTkLabel(self.setup, text="No destination selected", text_color=MUTED,
                                               font=(FONT_BODY, FONT_SIZES["body"]), anchor="w", justify="left", wraplength=600)
        self.destination_label.grid(row=3, column=0, pady=8, sticky="ew")
        ctk.CTkLabel(self.setup, text="Live USB reception is not connected.\n"
                     "Simulated tests are saved to the selected flight when stopped.", text_color=MUTED, font=(FONT_BODY, FONT_SIZES["body"]), justify="left",
                     anchor="w", wraplength=600).grid(row=4, column=0, pady=(8, 12), sticky="ew")
        self.test_button = ctk.CTkButton(self.setup, text="Start simulated test", font=(FONT_BODY, FONT_SIZES["body"]), command=self._start_test)
        self.test_button.grid(row=5, column=0, pady=8, sticky="w")

        self.live_view = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.live_view.grid_columnconfigure(0, weight=1)
        self.status = ctk.CTkLabel(self.live_view, text="", text_color=MUTED, font=(FONT_BODY, FONT_SIZES["supporting"]), anchor="w", wraplength=650)
        self.status.grid(row=1, column=0, pady=(0, 8), sticky="ew")
        self.dashboard = TelemetryDashboard(self.live_view)
        self.dashboard.grid(row=2, column=0, sticky="nsew")
        self.live_view._parent_canvas.bind("<Configure>", self._fit_dashboard_height, add="+")
        self.status.bind("<Configure>", self._fit_dashboard_height, add="+")
        self._refresh_ports()
        self._port_poll_job = self.after(100, self._poll_ports)

    def _fit_dashboard_height(self, _event=None):
        """Fill the scroll viewport below the status while retaining overflow scrolling."""
        viewport = self.live_view._parent_canvas.winfo_height()
        status_height = self.status.winfo_reqheight()
        status_gap = round(self._apply_widget_scaling(8))
        available = max(0, viewport - status_height - status_gap)
        if self.live_view.grid_rowconfigure(2, "minsize") != available:
            self.live_view.grid_rowconfigure(2, minsize=available)

    def _fit_toolbar(self, event):
        width = self.winfo_width() / self._get_widget_scaling() - 2 * PAGE_GUTTER
        compact = width < 450
        if compact == self._compact_toolbar:
            return
        self._compact_toolbar = compact
        if compact:
            self.port_selector.configure(width=130)
            self.back_button.grid(row=1, column=0, columnspan=5, pady=(8, 0), sticky="e")
        else:
            self.port_selector.configure(width=150)
            self.back_button.grid(row=0, column=4, columnspan=1, pady=0, sticky="e")

    def _choose_destination(self):
        result = choose_telemetry_destination(self.winfo_toplevel(), self.fleet)
        if result is None:
            return
        self.rocket, self.flight, self.dataset_name = result
        self.destination_label.configure(text=f"{self.rocket['name']} / {self.flight['name']} / {self.dataset_name}")

    def _show_setup(self):
        if self._test_started is None:
            self.live_view.grid_remove()
            self.setup.grid()

    def refresh(self):
        """Refresh devices when the user returns to the page."""
        self._refresh_ports()

    def _refresh_ports(self):
        if self._port_scan_running:
            return
        self._port_scan_running = True

        def scan():
            try:
                self._port_results.put((available_serial_ports(), None))
            except Exception as error:
                self._port_results.put((None, error))

        threading.Thread(target=scan, name="telemetry-port-scan", daemon=True).start()

    def _poll_ports(self):
        try:
            ports, error = self._port_results.get_nowait()
        except queue.Empty:
            pass
        else:
            self._port_scan_running = False
            self._apply_ports(ports, error)
            if self._port_scan_job is not None:
                self.after_cancel(self._port_scan_job)
            self._port_scan_job = self.after(3000, self._refresh_ports)
        self._port_poll_job = self.after(100, self._poll_ports)

    def _apply_ports(self, ports, error=None):
        if error is not None:
            message = ("Serial port support is not installed. Install pyserial with the app's Python interpreter."
                       if isinstance(error, ImportError) else f"Could not detect serial ports: {error}")
            self.port_message.configure(text=message, text_color=ERROR)
            self.port_message.grid(row=1, column=0, columnspan=3, pady=(8, 0), sticky="w")
            return
        self.port_message.grid_remove()
        labels = {}
        for item in ports:
            description = (item.description or "").strip()
            if description.casefold() in {"n/a", "unknown", item.device.casefold()}:
                description = ""
            label = f"{item.device} — {description}" if description else item.device
            labels[label] = item.device
        self._ports = labels
        if not labels:
            self.port = None
            self.port_selector.configure(values=["No serial ports"], state="disabled")
            self.port_selector.set("No serial ports")
            self.port_message.configure(text="No serial ports detected. Connect a serial device and refresh.", text_color=MUTED)
            return
        self.port_selector.configure(values=list(labels), state="normal")
        selected = next((label for label, device in labels.items() if device == self.port), None)
        if selected is None:
            self.port = None
            self.port_selector.set("Select port")
        else:
            self.port_selector.set(selected)
        self.port_message.configure(text=f"{len(labels)} serial port(s) found. Selecting a port does not connect it.", text_color=MUTED)

    def _select_port(self, label):
        self.port = self._ports.get(label)

    def destroy(self):
        for job in (self._port_scan_job, self._port_poll_job, self._test_job):
            if job is not None:
                try:
                    self.after_cancel(job)
                except (ValueError, TclError):
                    pass
        super().destroy()

    def _start_test(self):
        if self._test_started is not None:
            return
        if not self.rocket or not self.flight or not self.dataset_name:
            show_message(self.winfo_toplevel(), "Choose a destination",
                         "Select a rocket, flight and dataset name before starting the simulated test.")
            return
        self.setup.grid_remove()
        self.live_view.grid(row=1, column=0, padx=PAGE_GUTTER, sticky="nsew")
        self._test_points = []
        self._test_samples = []
        self._test_started = time.monotonic()
        self.dashboard.plot.reset_zoom()
        self.test_button.configure(state="disabled")
        self.stop_button.configure(text="Stop test", state="normal")
        self.back_button.configure(state="disabled")
        self.dashboard.set_signal_state("simulated")
        self.status.configure(text="SIMULATED TEST — no USB connection; saved when stopped.")
        self._tick_test()

    def _tick_test(self):
        if self._test_started is None:
            return
        elapsed = time.monotonic() - self._test_started
        sample = simulated_sample(elapsed)
        self._test_samples.append(sample)
        altitude, speed = sample[1], sample[4]
        self._test_points.append((elapsed, altitude))
        self.dashboard.set_values({
            "Altitude": f"{altitude:.1f} m", "Battery": "8.2 V", "MET": f"{elapsed:.1f} s",
            "Temperature": "20.0 °C", "State": sample[-1], "Vertical speed": f"{speed:.1f} m/s",
            "Mach": f"{abs(speed)/343:.3f}", "Acc X": "0.00 m/s²", "Acc Y": "9.78 m/s²",
            "Acc Z": "0.00 m/s²", "Gyr X": "0.00 °/s", "Gyr Y": "0.00 °/s",
            "Gyr Z": "0.00 °/s", "WDT": "0.0 s",
        })
        peak_time, peak_altitude = max(self._test_points, key=lambda item: item[1])
        self.dashboard.set_summary({"Maximum altitude": f"{peak_altitude:.1f} m  ·  {peak_time:.1f} s",
                                    "Maximum vertical speed": "2.0 m/s  ·  Mach 0.006", "Maximum acceleration": "1.00 G",
                                    "Average descent speed": "—", "Flight duration": f"{elapsed:.1f} s",
                                    "Flight date": datetime.now().strftime("%Y-%m-%d")})
        self.dashboard.plot.set_series([{"label": "Altitude (m)", "unit": "m", "points": list(self._test_points),
                                         "color": "#5DADE2"}], x_label="MET")
        self._test_job = self.after(250, self._tick_test)

    def _stop_test(self):
        if self._test_started is None:
            return
        if not ask_yes_no(self.winfo_toplevel(), "Stop simulated test?",
                          "Stop the simulated data and save the recording to the selected flight?", yes_text="Stop and save"):
            return
        try:
            rocket = self.fleet.get_rocket(self.rocket["id"])
            if not rocket or not any(f["id"] == self.flight["id"] for f in rocket.get("flights", [])):
                raise ValueError("The selected rocket or flight no longer exists.")
            store = FlightDataStore()
            record = store.add_recording(f"SIMULATED - {self.dataset_name}", self.rocket["id"],
                                         self.flight["id"], SIMULATED_COLUMNS, list(self._test_samples))
        except (OSError, ValueError) as error:
            show_message(self.winfo_toplevel(), "Recording not saved", str(error), kind="error")
            return
        self._test_started = None
        if self._test_job is not None:
            self.after_cancel(self._test_job)
            self._test_job = None
        self.test_button.configure(state="normal")
        self.stop_button.configure(text="Stop receiving", state="disabled")
        self.back_button.configure(state="normal")
        self.dashboard.set_signal_state("idle")
        self.status.configure(text="Simulated test saved. Open Fleet or Flight Data to inspect it.")
        show_message(self.winfo_toplevel(), "Simulated recording saved",
                     f"Simulated telemetry recording saved successfully.\n\nRocket: {self.rocket['name']}\n"
                     f"Flight: {self.flight['name']}\nDataset: {record['file_name']}\n"
                     f"Storage location: {store.resolve_file(record)}")
