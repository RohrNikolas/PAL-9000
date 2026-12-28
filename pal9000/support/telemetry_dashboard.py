"""Responsive instrumentation panels for the telemetry page."""

import customtkinter as ctk

from pal9000.support.core import (
    BLUE, BLUE_HOVER, BORDER, ERROR, FONT_BODY, FONT_SIZES, MUTED,
    SUCCESS, SURFACE, TEXT,
)
from pal9000.support.telemetry_plot import TelemetryPlot


class TelemetryDashboard(ctk.CTkFrame):
    """Live readings at left, altitude and flight summary at right."""

    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=2, uniform="telemetry")
        self.grid_columnconfigure(1, weight=5, uniform="telemetry")
        self.grid_rowconfigure(0, weight=1)

        readings = self._panel(self)
        readings.grid(row=0, column=0, rowspan=2, padx=(0, 8), sticky="nsew")
        readings.grid_columnconfigure(1, weight=1)
        self.values = {}
        self._reading_text = []
        fields = (("Altitude", "ALT", 0), ("Battery", "BAT", 2), ("MET", "MET", 3),
                  ("Temperature", "TEMP", 4), ("State", "State", 5),
                  ("Vertical speed", "VEL", 6), ("Mach", "MACH", 7),
                  ("Acc X", "AccX", 9), ("Acc Y", "AccY", 10), ("Acc Z", "AccZ", 11),
                  ("Gyr X", "GyrX", 12), ("Gyr Y", "GyrY", 13), ("Gyr Z", "GyrZ", 14), ("WDT", "WDT", 16))
        # Both groups share the existing 32 px sensor-row pitch.
        for row in (*range(2, 8), *range(9, 15)):
            readings.grid_rowconfigure(row, minsize=32, uniform="measurement-rows")
        readings.grid_rowconfigure(1, minsize=12, weight=1)
        readings.grid_rowconfigure(8, minsize=50)
        readings.grid_rowconfigure(15, minsize=43, weight=1)
        inset = 26  # 16 px previous panel inset plus the requested 10 px.
        self._separator = ctk.CTkFrame(readings, height=2, fg_color=BORDER, corner_radius=0)
        self._separator.grid(row=8, column=0, columnspan=2, padx=inset, sticky="ew")
        for key, label, row in fields:
            altitude = key == "Altitude"
            last = key == "WDT"
            font = (FONT_BODY, 35 if altitude else 25, "bold")
            row_padding = (36, 0) if altitude else (0, 16) if last else 0
            caption = ctk.CTkLabel(readings, text=label, text_color=TEXT, anchor="w", font=font)
            caption.grid(row=row, column=0, padx=(inset, 8),
                         pady=row_padding,
                         sticky="nw" if altitude else "sw" if last else "nsew")
            value = ctk.CTkLabel(readings, text="—", text_color=TEXT, anchor="e", font=font)
            value.grid(row=row, column=1, padx=(8, inset),
                       pady=row_padding,
                       sticky="new" if altitude else "sew" if last else "nsew")
            self.values[key] = value
            self._reading_text.extend((caption, value))

        chart = self._panel(self)
        chart.grid(row=0, column=1, sticky="nsew", pady=(0, 8))
        chart.grid_columnconfigure(0, weight=1)
        chart.grid_rowconfigure(1, weight=1)
        title = ctk.CTkFrame(chart, fg_color="transparent")
        title.grid(row=0, column=0, padx=16, pady=(12, 0), sticky="ew")
        title.grid_columnconfigure(0, weight=1)
        self._heading(title, "ALTITUDE / TIME").grid(row=0, column=0, sticky="w")
        ctk.CTkButton(title, text="Reset zoom", width=100, height=30, fg_color=BLUE,
                      hover_color=BLUE_HOVER, font=(FONT_BODY, FONT_SIZES["body"], "bold"),
                      command=lambda: self.plot.reset_zoom()).grid(row=0, column=1, sticky="e")
        self.plot = TelemetryPlot(chart, height=270)
        self.plot.grid(row=1, column=0, padx=8, pady=(4, 12), sticky="nsew")

        summary = self._panel(self)
        summary.grid(row=1, column=1, sticky="nsew")
        summary.grid_columnconfigure(1, weight=1)
        self._heading(summary, "FLIGHT SUMMARY").grid(row=0, column=0, columnspan=2, padx=16, pady=(12, 8), sticky="w")
        self.summary = {}
        summary_labels = ("Maximum altitude", "Maximum vertical speed", "Maximum acceleration",
                          "Average descent speed", "Flight duration", "Flight date")
        for row, label in enumerate(summary_labels, 1):
            row_padding = (2, 12) if row == len(summary_labels) else 2
            ctk.CTkLabel(summary, text=label, text_color=MUTED, anchor="w",
                         font=(FONT_BODY, FONT_SIZES["body"], "bold")).grid(row=row, column=0, padx=(16, 8), pady=row_padding, sticky="w")
            value = ctk.CTkLabel(summary, text="—", text_color=TEXT, anchor="e",
                                 font=(FONT_BODY, FONT_SIZES["body"], "bold"))
            value.grid(row=row, column=1, padx=(8, 16), pady=row_padding, sticky="ew")
            self.summary[label] = value
        self._readings, self._chart, self._summary = readings, chart, summary
        self._center_gaps = None
        readings.bind("<Configure>", self._center_block, add="+")
        self._stacked = False
        self.bind("<Configure>", self._reflow, add="+")

    def _center_block(self, _event=None):
        scale = self._get_widget_scaling()
        top = self.values["Altitude"].winfo_reqheight() + round(36 * scale)
        bottom = self.values["WDT"].winfo_reqheight() + round(16 * scale)
        difference = top - bottom
        gaps = (12 + max(0, -difference), 12 + max(0, difference))
        if gaps != self._center_gaps:
            self._center_gaps = gaps
            self._readings.grid_rowconfigure(1, minsize=gaps[0], weight=1)
            self._readings.grid_rowconfigure(15, minsize=gaps[1], weight=1)

    @staticmethod
    def _panel(master):
        return ctk.CTkFrame(master, fg_color=SURFACE, corner_radius=8, border_width=1, border_color=BORDER)

    @staticmethod
    def _heading(master, text):
        return ctk.CTkLabel(master, text=text, text_color=TEXT, anchor="w",
                            font=(FONT_BODY, FONT_SIZES["supporting"], "bold"))

    def _reflow(self, _event=None):
        scale = self._get_widget_scaling()
        width = self.winfo_width() / scale
        if width <= 1:
            return
        # The 2:5 column split must leave enough space for both reading
        # columns, including the current values, before using side-by-side.
        minimum = max(720, (self._readings.winfo_reqwidth() / scale + 8) * 7 / 2)
        stacked = width < minimum
        if stacked == self._stacked:
            return
        self._stacked = stacked
        if stacked:
            self.grid_columnconfigure(1, weight=0, uniform="")
            self._readings.grid(row=0, column=0, rowspan=1, columnspan=2, padx=0, pady=(0, 8), sticky="nsew")
            self._chart.grid(row=1, column=0, columnspan=2, pady=(0, 8), sticky="nsew")
            self._summary.grid(row=2, column=0, columnspan=2, sticky="nsew")
        else:
            self.grid_columnconfigure(1, weight=5, uniform="telemetry")
            self._readings.grid(row=0, column=0, rowspan=2, columnspan=1, padx=(0, 8), pady=0, sticky="nsew")
            self._chart.grid(row=0, column=1, columnspan=1, pady=(0, 8), sticky="nsew")
            self._summary.grid(row=1, column=1, columnspan=1, sticky="nsew")

    def set_values(self, values):
        for key, value in values.items():
            if key in self.values:
                self.values[key].configure(text=value)
        self._reflow()

    def set_signal_state(self, state):
        """Set display state; the future receiver must supply real health events."""
        if state in ("receiving", "simulated"):
            color, text = SUCCESS, ("#FFFFFF", "#102418")
        elif state == "lost":
            color, text = ERROR, ("#FFFFFF", "#35100E")
        elif state == "idle":
            color, text = SURFACE, TEXT
        else:
            raise ValueError(f"Unknown telemetry signal state: {state}")
        self._readings.configure(fg_color=color)
        for widget in self._reading_text:
            widget.configure(text_color=text)

    def set_summary(self, values):
        for key, value in values.items():
            if key in self.summary:
                self.summary[key].configure(text=value)
