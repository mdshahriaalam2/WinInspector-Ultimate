"""Base page class for all modules in WinInspector Ultimate."""

from __future__ import annotations

from PySide6 import QtWidgets


class BasePage(QtWidgets.QWidget):
    """Common base for every feature page with shared controls."""

    def __init__(self, title: str, subtitle: str = "") -> None:
        super().__init__()
        self.title = title
        self.subtitle = subtitle
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)

        header = QtWidgets.QHBoxLayout()
        title_label = QtWidgets.QLabel(self.title)
        title_label.setStyleSheet("font-size: 22px; font-weight: 700;")
        header.addWidget(title_label)
        header.addStretch(1)

        self.refresh_button = QtWidgets.QPushButton("Refresh")
        self.refresh_button.setFixedHeight(34)
        header.addWidget(self.refresh_button)
        layout.addLayout(header)

        if self.subtitle:
            subtitle_label = QtWidgets.QLabel(self.subtitle)
            subtitle_label.setStyleSheet("color: #8ea1bb; font-size: 12px;")
            layout.addWidget(subtitle_label)

        self.content = QtWidgets.QVBoxLayout()
        layout.addLayout(self.content)

    def add_section(self, widget: QtWidgets.QWidget) -> None:
        self.content.addWidget(widget)
