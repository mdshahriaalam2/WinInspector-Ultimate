"""Background worker utilities for asynchronous system collection."""

from __future__ import annotations

from PySide6 import QtCore

from app.core.system_info import SystemInfoCollector


class SystemInfoWorker(QtCore.QObject):
    """Collect system diagnostics on a background thread."""

    finished = QtCore.Signal(dict)
    error = QtCore.Signal(str)

    def __init__(self, collector: SystemInfoCollector | None = None) -> None:
        super().__init__()
        self._collector = collector or SystemInfoCollector()

    @QtCore.Slot()
    def run(self) -> None:
        try:
            snapshot = self._collector.collect()
            self.finished.emit(snapshot)
        except Exception as exc:  # pragma: no cover - defensive path
            self.error.emit(str(exc))
