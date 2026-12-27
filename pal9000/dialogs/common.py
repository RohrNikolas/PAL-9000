"""Reusable, theme-aware CustomTkinter prompts and messages."""

# Function overview
# +---------------------------------+----------------------------------------------------------------------+
# | Function                        | Purpose                                                              |
# +---------------------------------+----------------------------------------------------------------------+
# | MessageDialog.__init__(...)     | Initialize this component and its state.                             |
# +---------------------------------+----------------------------------------------------------------------+
# | MessageDialog._accept(...)      | Manage accept.                                                       |
# +---------------------------------+----------------------------------------------------------------------+
# | MessageDialog._center_over(...) | Manage over.                                                         |
# +---------------------------------+----------------------------------------------------------------------+
# | TextPrompt.__init__(...)        | Initialize this component and its state.                             |
# +---------------------------------+----------------------------------------------------------------------+
# | TextPrompt._save(...)           | Save save.                                                           |
# +---------------------------------+----------------------------------------------------------------------+
# | TextPrompt._center_over(...)    | Manage over.                                                         |
# +---------------------------------+----------------------------------------------------------------------+
# | show_message(...)               | Show message.                                                        |
# +---------------------------------+----------------------------------------------------------------------+
# | ask_yes_no(...)                 | Ask for yes no.                                                      |
# +---------------------------------+----------------------------------------------------------------------+
# | ask_text(...)                   | Ask for text.                                                        |
# +---------------------------------+----------------------------------------------------------------------+
# | FormPrompt.__init__(...)        | Initialize this component and its state.                             |
# +---------------------------------+----------------------------------------------------------------------+
# | FormPrompt._save(...)           | Save save.                                                           |
# +---------------------------------+----------------------------------------------------------------------+
# | FormPrompt._center_over(...)    | Manage over.                                                         |
# +---------------------------------+----------------------------------------------------------------------+
# | ask_form(...)                   | Ask for form.                                                        |
# +---------------------------------+----------------------------------------------------------------------+
# | choose_files(...)               | Open the standard Windows file picker for one or more files.         |
# +---------------------------------+----------------------------------------------------------------------+
# | choose_save_path(...)           | Open the standard Windows Save As dialog.                            |
# +---------------------------------+----------------------------------------------------------------------+
# | choose_folder(...)              | Open the standard Windows folder picker.                             |
# +---------------------------------+----------------------------------------------------------------------+






from pathlib import Path
from tkinter import filedialog

import customtkinter as ctk
from pal9000.support.core import ERROR, PAGE_GUTTER, BLUE, BLUE_HOVER, TEXT, MUTED

class MessageDialog(ctk.CTkToplevel):
    # Purpose: Initialize this component and its state.
    def __init__(self, parent, title: str, message: str, *, kind: str = "info",
                 buttons: tuple[str, str] | None = None):
        super().__init__(parent)
        self.title(title)
        self.resizable(False, False)
        self.transient(parent)
        self.result = False
        self.grid_columnconfigure(0, weight=1)

        color = ERROR if kind == "error" else None
        ctk.CTkLabel(
            self,
            text=message,
            text_color=color,
            wraplength=400,
            justify="left",
        ).grid(row=0, column=0, padx=PAGE_GUTTER, pady=(PAGE_GUTTER, 20), sticky="ew")

        button_row = ctk.CTkFrame(self, fg_color="transparent")
        button_row.grid(row=1, column=0, padx=PAGE_GUTTER, pady=(0, PAGE_GUTTER), sticky="e")
        if buttons is None:
            ctk.CTkButton(button_row, text="OK", command=self._accept).grid(row=0, column=0)
        else:
            ctk.CTkButton(button_row, text=buttons[0], command=self.destroy).grid(
                row=0, column=0, padx=(0, 8)
            )
            ctk.CTkButton(button_row, text=buttons[1], command=self._accept).grid(
                row=0, column=1
            )

        self.bind("<Escape>", lambda _event: self.destroy())
        self.bind("<Return>", lambda _event: self._accept())
        self.grab_set()
        self._center_over(parent)

    # Purpose: Manage accept.
    def _accept(self):
        self.result = True
        self.destroy()

    # Purpose: Manage over.
    def _center_over(self, parent):
        self.update_idletasks()
        width, height = max(360, self.winfo_reqwidth()), self.winfo_reqheight()
        x = parent.winfo_rootx() + (parent.winfo_width() - width) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - height) // 2
        self.geometry(f"{width}x{height}+{max(0, x)}+{max(0, y)}")


class TextPrompt(ctk.CTkToplevel):
    # Purpose: Initialize this component and its state.
    def __init__(self, parent, title: str, prompt: str):
        super().__init__(parent)
        self.title(title)
        self.geometry("400x190")
        self.resizable(False, False)
        self.transient(parent)
        self.result = None
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self, text=prompt, wraplength=350, justify="left").grid(
            row=0, column=0, padx=24, pady=(24, 10), sticky="w"
        )
        self.entry = ctk.CTkEntry(self, width=350)
        self.entry.grid(row=1, column=0, padx=24, sticky="ew")
        button_row = ctk.CTkFrame(self, fg_color="transparent")
        button_row.grid(row=2, column=0, padx=24, pady=18, sticky="e")
        ctk.CTkButton(button_row, text="Cancel", command=self.destroy).grid(
            row=0, column=0, padx=(0, 8)
        )
        ctk.CTkButton(button_row, text="Save", command=self._save).grid(row=0, column=1)
        self.bind("<Escape>", lambda _event: self.destroy())
        self.bind("<Return>", lambda _event: self._save())
        self.grab_set()
        self.entry.focus_set()
        self._center_over(parent)

    # Purpose: Save save.
    def _save(self):
        self.result = self.entry.get().strip()
        self.destroy()

    # Purpose: Manage over.
    def _center_over(self, parent):
        self.update_idletasks()
        width, height = self.winfo_width(), self.winfo_height()
        x = parent.winfo_rootx() + (parent.winfo_width() - width) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - height) // 2
        self.geometry(f"+{max(0, x)}+{max(0, y)}")


# Purpose: Show message.
def show_message(parent, title: str, message: str, *, kind: str = "info") -> None:
    dialog = MessageDialog(parent, title, message, kind=kind)
    parent.wait_window(dialog)


# Purpose: Ask for yes no.
def ask_yes_no(parent, title: str, message: str,
               *, yes_text: str = "Yes", no_text: str = "Cancel") -> bool:
    dialog = MessageDialog(parent, title, message, buttons=(no_text, yes_text))
    parent.wait_window(dialog)
    return dialog.result


class DatasetRemovalDialog(ctk.CTkToplevel):
    """First confirmation for removing a CSV panel from the current view."""
    def __init__(self, parent, filename: str):
        super().__init__(parent)
        self.title("Remove flight data")
        self.resizable(False, False)
        self.transient(parent)
        self.result = False
        self.skip_future = False
        self.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            self,
            text=f"Are you sure you want to remove {filename} from the Flight Data visualization?\n\nThe stored CSV file will remain untouched.",
            text_color=TEXT, wraplength=440, justify="left",
        ).grid(row=0, column=0, padx=PAGE_GUTTER, pady=(PAGE_GUTTER, 12), sticky="ew")
        self.skip_var = ctk.BooleanVar(value=False)
        ctk.CTkCheckBox(
            self, text="Don't show this confirmation again", variable=self.skip_var,
            text_color=MUTED,
        ).grid(row=1, column=0, padx=PAGE_GUTTER, pady=(0, 14), sticky="w")
        buttons=ctk.CTkFrame(self,fg_color="transparent")
        buttons.grid(row=2,column=0,padx=PAGE_GUTTER,pady=(0,PAGE_GUTTER),sticky="e")
        ctk.CTkButton(buttons,text="Cancel",fg_color="transparent",border_width=1,border_color=BLUE,text_color=TEXT,hover_color=BLUE_HOVER,command=self.destroy).grid(row=0,column=0,padx=(0,8))
        ctk.CTkButton(buttons,text="Remove",fg_color=BLUE,hover_color=BLUE_HOVER,command=self._accept).grid(row=0,column=1)
        self.bind("<Escape>",lambda _event:self.destroy())
        self.bind("<Return>",lambda _event:self._accept())
        self.grab_set()
        self.update_idletasks()
        width,height=max(440,self.winfo_reqwidth()),self.winfo_reqheight()
        x=parent.winfo_rootx()+(parent.winfo_width()-width)//2
        y=parent.winfo_rooty()+(parent.winfo_height()-height)//2
        self.geometry(f"{width}x{height}+{max(0,x)}+{max(0,y)}")

    def _accept(self):
        self.result=True
        self.skip_future=self.skip_var.get()
        self.destroy()


def confirm_dataset_removal(parent, filename: str) -> bool:
    """Run one removal confirmation and persist future opt-out."""
    app=parent.winfo_toplevel()
    settings=getattr(app,"settings",{})
    if settings.get("confirm_flight_data_removal","Yes") != "Yes":
        return True
    first=DatasetRemovalDialog(parent,filename)
    parent.wait_window(first)
    if not first.result:
        return False
    if first.skip_future:
        settings["confirm_flight_data_removal"]="No"
        try:
            from pal9000.support.stores import save_settings
            save_settings(settings)
        except OSError:
            settings["confirm_flight_data_removal"]="Yes"
            show_message(parent,"Settings could not be saved","The confirmation preference could not be saved. Both confirmations will remain enabled.",kind="error")
    return True


# Purpose: Ask for text.
def ask_text(parent, title: str, prompt: str) -> str | None:
    dialog = TextPrompt(parent, title, prompt)
    parent.wait_window(dialog)
    return dialog.result


class FormPrompt(ctk.CTkToplevel):
    # Purpose: Initialize this component and its state.
    def __init__(self, parent, title: str, fields: tuple[tuple[str, str], ...]):
        super().__init__(parent)
        self.title(title)
        self.resizable(False, False)
        self.transient(parent)
        self.result = None
        self.entries = {}
        self.grid_columnconfigure(0, weight=1)
        for row, (key, label) in enumerate(fields):
            ctk.CTkLabel(self, text=label, anchor="w").grid(
                row=row * 2, column=0, padx=24, pady=(18 if row == 0 else 8, 3), sticky="w"
            )
            entry = ctk.CTkEntry(self, width=360)
            entry.grid(row=row * 2 + 1, column=0, padx=24, sticky="ew")
            self.entries[key] = entry
        buttons = ctk.CTkFrame(self, fg_color="transparent")
        buttons.grid(row=len(fields) * 2, column=0, padx=24, pady=18, sticky="e")
        ctk.CTkButton(buttons, text="Cancel", command=self.destroy).grid(
            row=0, column=0, padx=(0, 8)
        )
        ctk.CTkButton(buttons, text="Save", command=self._save).grid(row=0, column=1)
        self.bind("<Escape>", lambda _event: self.destroy())
        self.bind("<Return>", lambda _event: self._save())
        self.grab_set()
        self._center_over(parent)
        if self.entries:
            next(iter(self.entries.values())).focus_set()

    # Purpose: Save save.
    def _save(self):
        self.result = {key: entry.get().strip() for key, entry in self.entries.items()}
        self.destroy()

    # Purpose: Manage over.
    def _center_over(self, parent):
        self.update_idletasks()
        width, height = max(420, self.winfo_reqwidth()), self.winfo_reqheight()
        x = parent.winfo_rootx() + (parent.winfo_width() - width) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - height) // 2
        self.geometry(f"{width}x{height}+{max(0, x)}+{max(0, y)}")


# Purpose: Ask for form.
def ask_form(parent, title: str, fields: tuple[tuple[str, str], ...]) -> dict | None:
    dialog = FormPrompt(parent, title, fields)
    parent.wait_window(dialog)
    return dialog.result


# Purpose: Open the standard Windows file picker for one or more files.
def choose_files(parent, title: str, extensions: tuple[str, ...], *, multiple: bool = False):
    """Open the standard Windows file picker for one or more files."""
    patterns = " ".join(f"*{extension}" for extension in extensions)
    filetypes = [("Supported files", patterns)] if patterns else []
    filetypes.append(("All files", "*.*"))
    options = {"parent": parent, "title": title, "filetypes": filetypes}
    if multiple:
        return list(filedialog.askopenfilenames(**options))
    return filedialog.askopenfilename(**options) or None


# Purpose: Open the standard Windows Save As dialog.
def choose_save_path(parent, title: str, initial_name: str, extension: str, *, initial_dir=None,
                     preserve_user_extension: bool = False):
    """Open the standard Windows Save As dialog."""
    extension = extension if extension.startswith(".") else f".{extension}"
    options = dict(
        parent=parent,
        title=title,
        initialfile=initial_name,
        defaultextension=extension,
        filetypes=[
            ("Supported files", f"*{extension} *{extension.upper()}"),
            ("All files", "*.*"),
        ],
    )
    if initial_dir is not None:
        options["initialdir"] = str(initial_dir)
    selected_path = filedialog.asksaveasfilename(**options)
    if not selected_path:
        return None
    path = Path(selected_path)
    if not preserve_user_extension and path.suffix.casefold() != extension.casefold():
        path = path.with_suffix(extension) if path.suffix else path.with_name(path.name + extension)
    elif not path.suffix:
        path = path.with_name(path.name + extension)
    return str(path)


# Purpose: Open the standard Windows folder picker.
def choose_folder(parent, title: str):
    """Open the standard Windows folder picker."""
    return filedialog.askdirectory(parent=parent, title=title, mustexist=True) or None


