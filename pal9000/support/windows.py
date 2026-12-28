"""Shared theme-aware application windows."""

import ctypes
import sys
from ctypes import wintypes

import customtkinter as ctk


class ThemedToplevel(ctk.CTkToplevel):
    """Apply the Windows title-bar theme without withdrawing the window."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if sys.platform == "win32":
            self.bind("<Map>", self._refresh_titlebar_on_map, add="+")

    def _refresh_titlebar_on_map(self, event):
        if event.widget is self:
            self.after_idle(lambda: self._windows_set_titlebar_color(self._get_appearance_mode()))

    def center_on_screen(self):
        """Center this dialog on the display containing its parent window."""
        self.update_idletasks()
        if sys.platform == "win32":
            class MonitorInfo(ctypes.Structure):
                _fields_ = [("cbSize", wintypes.DWORD), ("rcMonitor", wintypes.RECT),
                            ("rcWork", wintypes.RECT), ("dwFlags", wintypes.DWORD)]

            user32 = ctypes.windll.user32
            user32.GetParent.argtypes = [wintypes.HWND]
            user32.GetParent.restype = wintypes.HWND
            user32.MonitorFromWindow.argtypes = [wintypes.HWND, wintypes.DWORD]
            user32.MonitorFromWindow.restype = wintypes.HANDLE
            user32.GetMonitorInfoW.argtypes = [wintypes.HANDLE, ctypes.POINTER(MonitorInfo)]
            user32.GetMonitorInfoW.restype = wintypes.BOOL
            user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
            user32.GetWindowRect.restype = wintypes.BOOL
            user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int,
                                            ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
            hwnd = user32.GetParent(self.winfo_id())
            parent_hwnd = user32.GetParent(self.master.winfo_toplevel().winfo_id())
            monitor = user32.MonitorFromWindow(parent_hwnd or hwnd, 2)
            info = MonitorInfo()
            info.cbSize = ctypes.sizeof(info)
            rect = wintypes.RECT()
            if hwnd and monitor and user32.GetMonitorInfoW(monitor, ctypes.byref(info)) and user32.GetWindowRect(hwnd, ctypes.byref(rect)):
                work = info.rcWork
                x = work.left + max(0, (work.right - work.left - (rect.right - rect.left)) // 2)
                y = work.top + max(0, (work.bottom - work.top - (rect.bottom - rect.top)) // 2)
                # Move only; retain size, stacking order, and focus.
                user32.SetWindowPos(hwnd, None, x, y, 0, 0, 0x15)
                return
        width, height = self.winfo_width(), self.winfo_height()
        x = max(0, (self.winfo_screenwidth() - width) // 2)
        y = max(0, (self.winfo_screenheight() - height) // 2)
        self.geometry(f"+{x}+{y}")

    def _windows_set_titlebar_color(self, color_mode):
        if sys.platform != "win32":
            return
        user32 = ctypes.windll.user32
        dwmapi = ctypes.windll.dwmapi
        user32.GetParent.argtypes = [wintypes.HWND]
        user32.GetParent.restype = wintypes.HWND
        user32.SetWindowPos.argtypes = [
            wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int,
            ctypes.c_int, ctypes.c_int, wintypes.UINT,
        ]
        dwmapi.DwmSetWindowAttribute.argtypes = [
            wintypes.HWND, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD,
        ]
        hwnd = user32.GetParent(self.winfo_id())
        if not hwnd:
            return
        dark = wintypes.BOOL(color_mode.lower() == "dark")
        for attribute in (20, 19):
            if dwmapi.DwmSetWindowAttribute(hwnd, attribute, ctypes.byref(dark), ctypes.sizeof(dark)) == 0:
                # Repaint the non-client frame without moving, activating, or hiding it.
                user32.SetWindowPos(hwnd, None, 0, 0, 0, 0, 0x37)
                break
