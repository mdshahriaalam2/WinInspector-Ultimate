"""Reusable UI widgets for the WinInspector Ultimate shell."""

from __future__ import annotations

from PySide6 import QtCore, QtGui, QtWidgets


class StatusCard(QtWidgets.QFrame):
    """A polished metric card with hover and state styling."""

    def __init__(self, title: str, value: str = "--", subtitle: str = "", icon: str = "●") -> None:
        super().__init__()
        self._title = title
        self._icon = icon
        self.setObjectName("statusCard")
        self.setMinimumHeight(120)
        self.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.setCursor(QtCore.Qt.CursorShape.PointingHandCursor)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)

        header = QtWidgets.QHBoxLayout()
        icon_label = QtWidgets.QLabel(icon)
        icon_label.setObjectName("cardIcon")
        icon_label.setStyleSheet("font-size: 18px;")
        header.addWidget(icon_label)
        title_label = QtWidgets.QLabel(title)
        title_label.setObjectName("cardTitle")
        header.addWidget(title_label)
        header.addStretch(1)
        layout.addLayout(header)

        self._value_label = QtWidgets.QLabel(value)
        self._value_label.setObjectName("cardValue")
        self._value_label.setWordWrap(True)
        layout.addWidget(self._value_label)

        self._subtitle_label = QtWidgets.QLabel(subtitle)
        self._subtitle_label.setObjectName("cardSubtitle")
        self._subtitle_label.setWordWrap(True)
        layout.addWidget(self._subtitle_label)

    def set_value(self, value: str) -> None:
        self._value_label.setText(value)

    def set_subtitle(self, subtitle: str) -> None:
        self._subtitle_label.setText(subtitle)

    def enterEvent(self, event: QtCore.QEvent) -> None:
        self.setProperty("hovered", True)
        self.style().unpolish(self)
        self.style().polish(self)
        super().enterEvent(event)

    def leaveEvent(self, event: QtCore.QEvent) -> None:
        self.setProperty("hovered", False)
        self.style().unpolish(self)
        self.style().polish(self)
        super().leaveEvent(event)


class SearchBar(QtWidgets.QLineEdit):
    """A compact search field with a placeholder and clear button."""

    def __init__(self, placeholder: str = "Search") -> None:
        super().__init__()
        self.setPlaceholderText(placeholder)
        self.setClearButtonEnabled(True)
        self.setFixedHeight(36)


class SectionCard(QtWidgets.QFrame):
    """A framed section used inside pages."""

    def __init__(self, title: str) -> None:
        super().__init__()
        self.setObjectName("sectionCard")
        self.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        self.title_label = QtWidgets.QLabel(title)
        self.title_label.setObjectName("sectionTitle")
        layout.addWidget(self.title_label)

        self.body = QtWidgets.QVBoxLayout()
        layout.addLayout(self.body)

    def add_widget(self, widget: QtWidgets.QWidget) -> None:
        self.body.addWidget(widget)
