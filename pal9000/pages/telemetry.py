"""Deferred telemetry page placeholder."""

# Function overview
# +-----------------------------+----------------------------------------------------------------------+
# | Function                    | Purpose                                                              |
# +-----------------------------+----------------------------------------------------------------------+
# | TelemetryPage.__init__(...) | Initialize this component and its state.                             |
# +-----------------------------+----------------------------------------------------------------------+






import customtkinter as ctk
from pal9000.support.core import FONT_DISPLAY, FONT_SIZES, MUTED, PAGE_GUTTER, TEXT


class TelemetryPage(ctk.CTkFrame):
    # Purpose: Initialize this component and its state.
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self, text="Telemetry", font=(FONT_DISPLAY, FONT_SIZES["page_title"], "bold"),
                     text_color=TEXT).grid(
            row=0, column=0, padx=PAGE_GUTTER, pady=(PAGE_GUTTER, 12), sticky="w"
        )
        ctk.CTkLabel(
            self,
            text="Live flight computer logging is deferred until the core app features and radio hardware are available.",
            text_color=MUTED,
            wraplength=650,
        ).grid(row=1, column=0, padx=PAGE_GUTTER, pady=12, sticky="nw")
