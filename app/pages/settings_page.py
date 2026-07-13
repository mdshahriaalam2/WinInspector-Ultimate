"""Settings page for the WinInspector Ultimate suite."""

from __future__ import annotations

from PySide6 import QtWidgets

from app.pages.base_page import BasePage
from app.ui.widgets import SectionCard


class SettingsPage(BasePage):
    """Placeholder settings page for future configuration controls."""

    def __init__(self) -> None:
        super().__init__("Settings", "Themes, refresh intervals, logging, and preferences")
        self._build_page()

    def _build_page(self) -> None:
        card = SectionCard("Preferences")
        self.details = QtWidgets.QPlainTextEdit()
        self.details.setReadOnly(True)
        self.details.setMinimumHeight(260)
        card.add_widget(self.details)
        self.add_section(card)
