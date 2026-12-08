"""Welcome page displayed when PAL 9000 starts."""

# Function overview
# +----------------------------+----------------------------------------------------------------------+
# | Function                   | Purpose                                                              |
# +----------------------------+----------------------------------------------------------------------+
# | HomePage.__init__(...)     | Initialize this component and its state.                             |
# +----------------------------+----------------------------------------------------------------------+
# | HomePage.set_language(...) | Set language.                                                        |
# +----------------------------+----------------------------------------------------------------------+






import customtkinter as ctk
from PIL import Image

from pal9000.support.core import (
    APP_NAME, ASSETS_DIR, FONT_DISPLAY, FONT_SIZES, TEXT, VERSION,
)


class HomePage(ctk.CTkFrame):
    # Purpose: Initialize this component and its state.
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1), weight=1)

        logo = ctk.CTkImage(
            light_image=Image.open(ASSETS_DIR / "Logo White.jpg"),
            dark_image=Image.open(ASSETS_DIR / "Logo Dark.jpg"),
            size=(250, 250),
        )
        self.logo_label = ctk.CTkLabel(self, image=logo, text="")
        self.logo_label.grid(row=0, column=0, pady=(10, 0), padx=10, sticky="s")
        self.logo_label.image = logo

        self.welcome_label = ctk.CTkLabel(
            self,
            text=f"Welcome to {APP_NAME}\n{VERSION}",
            text_color=TEXT,
            font=(FONT_DISPLAY, FONT_SIZES["section_title"], "bold"),
        )
        self.welcome_label.grid(row=1, column=0, pady=(10, 20), padx=10, sticky="n")

    # Purpose: Set language.
    def set_language(self, translation: dict[str, str]) -> None:
        self.welcome_label.configure(text=f"{translation['Welc']} PAL 9000\nV 1.0.0")
