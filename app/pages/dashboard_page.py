"""Dashboard module page for WinInspector Ultimate."""

from __future__ import annotations

from PySide6 import QtWidgets

from app.pages.base_page import BasePage
from app.ui.widgets import SectionCard, StatusCard


class DashboardPage(BasePage):
    """Dashboard page with summary cards and live snapshot."""

    def __init__(self) -> None:
        super().__init__("Dashboard", "Live overview of your system health and key metrics")
        self._build_dashboard()

    def _build_dashboard(self) -> None:
        cards = QtWidgets.QGridLayout()
        cards.setHorizontalSpacing(14)
        cards.setVerticalSpacing(14)
        self.cards = {
            "cpu": StatusCard("CPU", "--", "Processor state"),
            "memory": StatusCard("Memory", "--", "RAM usage"),
            "disk": StatusCard("Disk", "--", "Drive usage"),
            "battery": StatusCard("Battery", "--", "Power state"),
            "network": StatusCard("Network", "--", "Connectivity"),
            "health": StatusCard("Health", "--", "System health"),
        }
        positions = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
        for index, card in enumerate(self.cards.values()):
            row, col = positions[index]
            cards.addWidget(card, row, col)
        self.add_section(cards_widget := QtWidgets.QWidget())
        cards_widget.setLayout(cards)

        details = SectionCard("Live snapshot")
        self.snapshot_view = QtWidgets.QPlainTextEdit()
        self.snapshot_view.setReadOnly(True)
        self.snapshot_view.setMinimumHeight(260)
        details.add_widget(self.snapshot_view)
        self.add_section(details)
