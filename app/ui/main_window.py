"""Main application window for WinInspector Ultimate."""

from __future__ import annotations

from PySide6 import QtCore, QtWidgets

from app.core.system_info import SystemInfoCollector
from app.pages.base_page import BasePage
from app.pages.computer_page import ComputerPage
from app.pages.cpu_page import CpuPage
from app.pages.dashboard_page import DashboardPage
from app.pages.gpu_page import GpuPage
from app.pages.memory_page import MemoryPage
from app.pages.network_page import NetworkPage
from app.pages.performance_page import PerformancePage
from app.pages.reports_page import ReportsPage
from app.pages.security_page import SecurityPage
from app.pages.settings_page import SettingsPage
from app.pages.storage_page import StoragePage
from app.ui.widgets import SearchBar
from app.ui.workers import SystemInfoWorker


class MainWindow(QtWidgets.QMainWindow):
    """A polished multi-page desktop shell with animated navigation."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("WinInspector Ultimate")
        self.resize(1480, 920)
        self.setMinimumSize(1100, 760)
        self._collector = SystemInfoCollector()
        self._pages: dict[str, QtWidgets.QWidget] = {}
        self._active_page_key = "dashboard"
        self._worker_thread: QtCore.QThread | None = None
        self._worker: SystemInfoWorker | None = None
        self._build_ui()
        self._load_dashboard_async()

    def _build_ui(self) -> None:
        self.setStyleSheet(
            """
            QMainWindow { background: #07111f; }
            QWidget { color: #f5f7fb; font-family: 'Segoe UI'; }
            QFrame#statusCard { background: #111827; border: 1px solid #273244; border-radius: 16px; }
            QFrame#statusCard:hover { background: #172133; border: 1px solid #3b82f6; }
            QFrame#sectionCard { background: #0f172a; border: 1px solid #243244; border-radius: 16px; }
            QLabel#cardTitle { font-size: 12px; color: #8ea1bb; }
            QLabel#cardValue { font-size: 20px; font-weight: 600; color: #f8fafc; }
            QLabel#cardSubtitle { font-size: 11px; color: #6b7a90; }
            QLabel#sectionTitle { font-size: 14px; font-weight: 600; color: #dbeafe; }
            QListWidget, QTreeWidget, QTableWidget, QPlainTextEdit { background: #0b1220; border: 1px solid #243244; border-radius: 10px; }
            QToolButton, QPushButton { background: #1d4ed8; color: white; border: 1px solid #2563eb; border-radius: 10px; padding: 8px 12px; }
            QToolButton:hover, QPushButton:hover { background: #2563eb; }
            QToolButton:checked { background: #3b82f6; }
            """
        )

        self._create_title_bar()
        self._create_central_layout()
        self._create_status_bar()

    def _create_title_bar(self) -> None:
        title_bar = QtWidgets.QWidget(self)
        title_bar.setObjectName("titleBar")
        title_bar.setFixedHeight(58)
        title_bar.setStyleSheet("background: #0b1220; border-bottom: 1px solid #1f2937;")
        title_bar_layout = QtWidgets.QHBoxLayout(title_bar)
        title_bar_layout.setContentsMargins(14, 8, 14, 8)

        logo = QtWidgets.QLabel("◉ WinInspector Ultimate")
        logo.setStyleSheet("font-size: 18px; font-weight: 700; color: #f8fafc;")
        title_bar_layout.addWidget(logo)

        search = SearchBar("Search modules, hardware, services...")
        search.setFixedWidth(420)
        title_bar_layout.addWidget(search)

        title_bar_layout.addStretch(1)

        for text in ["Refresh", "Export", "Themes", "⚙"]:
            btn = QtWidgets.QToolButton()
            btn.setText(text)
            btn.setFixedHeight(34)
            title_bar_layout.addWidget(btn)

        self.setMenuWidget(title_bar)

    def _create_central_layout(self) -> None:
        container = QtWidgets.QWidget(self)
        self.setCentralWidget(container)

        root_layout = QtWidgets.QHBoxLayout(container)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = QtWidgets.QFrame(self)
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(250)
        sidebar.setStyleSheet("background: #0b1220; border: 1px solid #1f2937; border-left: 0; border-top: 0;")
        sidebar_layout = QtWidgets.QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(12, 18, 12, 12)
        sidebar_layout.setSpacing(8)

        nav_label = QtWidgets.QLabel("Navigation")
        nav_label.setStyleSheet("font-size: 12px; color: #6b7a90; letter-spacing: 1px; text-transform: uppercase;")
        sidebar_layout.addWidget(nav_label)

        self._nav_buttons: list[QtWidgets.QToolButton] = []
        for key, title in [
            ("dashboard", "Dashboard"),
            ("system", "System"),
            ("cpu", "CPU"),
            ("memory", "Memory"),
            ("gpu", "GPU"),
            ("storage", "Storage"),
            ("network", "Network"),
            ("battery", "Battery"),
            ("security", "Security"),
            ("performance", "Performance"),
            ("reports", "Reports"),
            ("settings", "Settings"),
        ]:
            btn = QtWidgets.QToolButton()
            btn.setText(title)
            btn.setCheckable(True)
            btn.setAutoExclusive(True)
            btn.setToolButtonStyle(QtCore.Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            btn.clicked.connect(lambda _, k=key: self._show_page(k))
            if key == self._active_page_key:
                btn.setChecked(True)
            sidebar_layout.addWidget(btn)
            self._nav_buttons.append(btn)

        sidebar_layout.addStretch(1)
        sidebar_layout.addWidget(QtWidgets.QLabel("Status: Online"))

        root_layout.addWidget(sidebar)

        content = QtWidgets.QWidget(self)
        content_layout = QtWidgets.QVBoxLayout(content)
        content_layout.setContentsMargins(20, 18, 20, 18)
        content_layout.setSpacing(16)

        self._page_stack = QtWidgets.QStackedWidget(self)
        content_layout.addWidget(self._page_stack)
        root_layout.addWidget(content, 1)

        self._build_pages()

    def _build_pages(self) -> None:
        self._pages = {
            "dashboard": self._build_dashboard_page(),
            "system": ComputerPage(),
            "cpu": CpuPage(),
            "memory": MemoryPage(),
            "gpu": GpuPage(),
            "storage": StoragePage(),
            "network": NetworkPage(),
            "battery": QtWidgets.QWidget(),
            "security": SecurityPage(),
            "performance": PerformancePage(),
            "reports": ReportsPage(),
            "settings": SettingsPage(),
        }
        for page in self._pages.values():
            self._page_stack.addWidget(page)
        self._page_stack.setCurrentIndex(0)

    def _build_dashboard_page(self) -> QtWidgets.QWidget:
        page = DashboardPage()
        page.refresh_button.clicked.connect(self._load_dashboard_async)
        self._dashboard_page = page
        self._dashboard_cards = page.cards
        self._snapshot_view = page.snapshot_view
        return page

    def _build_system_page(self) -> QtWidgets.QWidget:
        page = ComputerPage()
        return page

    def _build_cpu_page(self) -> QtWidgets.QWidget:
        page = CpuPage()
        return page

    def _build_memory_page(self) -> QtWidgets.QWidget:
        page = MemoryPage()
        return page

    def _build_gpu_page(self) -> QtWidgets.QWidget:
        page = GpuPage()
        return page

    def _build_storage_page(self) -> QtWidgets.QWidget:
        page = StoragePage()
        return page

    def _build_network_page(self) -> QtWidgets.QWidget:
        page = NetworkPage()
        return page

    def _build_battery_page(self) -> QtWidgets.QWidget:
        page = QtWidgets.QWidget(self)
        layout = QtWidgets.QVBoxLayout(page)
        layout.addWidget(QtWidgets.QLabel("Battery page"))
        return page

    def _build_security_page(self) -> QtWidgets.QWidget:
        page = SecurityPage()
        return page

    def _build_performance_page(self) -> QtWidgets.QWidget:
        page = PerformancePage()
        return page

    def _build_reports_page(self) -> QtWidgets.QWidget:
        page = ReportsPage()
        return page

    def _build_settings_page(self) -> QtWidgets.QWidget:
        page = SettingsPage()
        return page

    def _create_status_bar(self) -> None:
        status_bar = QtWidgets.QStatusBar(self)
        status_bar.setStyleSheet("background: #0b1220; color: #cbd5e1;")
        status_bar.showMessage("Ready • Async refresh enabled")
        self.setStatusBar(status_bar)

    def _load_dashboard_async(self) -> None:
        if self._worker_thread is not None and self._worker_thread.isRunning():
            return

        self._worker_thread = QtCore.QThread(self)
        self._worker = SystemInfoWorker(self._collector)
        self._worker.moveToThread(self._worker_thread)
        self._worker_thread.started.connect(self._worker.run)
        self._worker.finished.connect(self._apply_dashboard_snapshot)
        self._worker.error.connect(self._handle_worker_error)
        self._worker.finished.connect(self._worker_thread.quit)
        self._worker.error.connect(self._worker_thread.quit)
        self._worker_thread.start()

    def _apply_dashboard_snapshot(self, snapshot: dict) -> None:
        self._dashboard_cards["hostname"].set_value(snapshot["computer"]["hostname"])
        self._dashboard_cards["hostname"].set_subtitle(snapshot["computer"]["platform"])
        self._dashboard_cards["cpu"].set_value(f"{snapshot['cpu']['usage']}% usage")
        self._dashboard_cards["cpu"].set_subtitle(f"{snapshot['cpu']['cores']} cores / {snapshot['cpu']['threads']} threads")
        self._dashboard_cards["memory"].set_value(f"{snapshot['memory']['percent']}% used")
        self._dashboard_cards["memory"].set_subtitle(f"{snapshot['memory']['used_gb']} GB of {snapshot['memory']['total_gb']} GB")
        self._dashboard_cards["disk"].set_value(f"{snapshot['disk']['percent']}% used")
        self._dashboard_cards["disk"].set_subtitle(f"{snapshot['disk']['used_gb']} GB of {snapshot['disk']['total_gb']} GB")
        self._dashboard_cards["battery"].set_value(f"{snapshot['battery']['percent']}%")
        self._dashboard_cards["battery"].set_subtitle("Plugged in" if snapshot["battery"]["plugged_in"] else "On battery")
        self._dashboard_cards["network"].set_value(snapshot["network"]["ipv4"])
        self._dashboard_cards["network"].set_subtitle(snapshot["network"]["public_ip"])
        self._snapshot_view.setPlainText(str(snapshot))

    def _handle_worker_error(self, message: str) -> None:
        self._snapshot_view.setPlainText(f"Refresh failed: {message}")

    def _show_page(self, key: str) -> None:
        if key in self._pages:
            self._active_page_key = key
            self._page_stack.setCurrentWidget(self._pages[key])


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
