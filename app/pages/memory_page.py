"""Memory page for the WinInspector Ultimate suite."""

from __future__ import annotations

from PySide6 import QtWidgets

from app.pages.base_page import BasePage
from app.ui.widgets import SectionCard


class MemoryPage(BasePage):
    """Placeholder memory page for future monitoring features."""

    def __init__(self) -> None:
        super().__init__("Memory", "RAM modules, usage, channels, and timings")
        self._build_page()

    def _build_page(self) -> None:
        card = SectionCard("Memory details")
        self.details = QtWidgets.QPlainTextEdit()
        self.details.setReadOnly(True)
        self.details.setMinimumHeight(260)
        card.add_widget(self.details)
        self.add_section(card)
