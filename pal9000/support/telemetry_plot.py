"""Live telemetry chart built on the application's flight-data plot."""

from types import SimpleNamespace

from pal9000.support.core import PlotCanvas


class TelemetryPlot(PlotCanvas):
    """Flight-data chart with wheel zoom focused on the pointer's time."""

    def __init__(self, master, **kwargs):
        self._last_hover_position = None
        super().__init__(master, seconds_below=120, bold_ticks=True, **kwargs)
        self.bind("<Motion>", self._track_hover)
        self.bind("<Leave>", self._leave_hover)

    def _track_hover(self, event):
        self._last_hover_position = (event.x, event.y)
        self._hover(event)

    def _leave_hover(self, _event):
        self._last_hover_position = None
        self._hide_hover()

    def set_series(self, series, title="", x_label="Time"):
        # The shared hover handler caches X coordinates. A live producer may
        # reuse and extend its series dictionary, so discard that cache on update.
        fresh = [{key: value for key, value in item.items() if key != "_xs"} for item in series]
        super().set_series(fresh, title=title, x_label=x_label)

    def draw(self):
        super().draw()
        if self._last_hover_position is not None:
            x, y = self._last_hover_position
            self._hover(SimpleNamespace(x=x, y=y))
