import logging
import sys
from pathlib import Path

from PySide6 import QtCore, QtWidgets

from app.ui.main_window import MainWindow

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "wininspector.log"

logger = logging.getLogger("wininspector")


def _configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
        ],
    )


def _handle_exception(exc_type, exc, tb) -> None:
    logger.exception("Unhandled exception", exc_info=(exc_type, exc, tb))
    if QtWidgets.QApplication.instance() is not None:
        QtWidgets.QMessageBox.critical(
            None,
            "WinInspector Ultimate Error",
            f"An unexpected error occurred:\n{exc}",
        )


def main() -> int:
    _configure_logging()
    sys.excepthook = _handle_exception

    QtCore.QCoreApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    app = QtWidgets.QApplication(sys.argv)
    app.setApplicationName("WinInspector Ultimate")
    app.setApplicationDisplayName("WinInspector Ultimate")
    app.setOrganizationName("WinInspector Ultimate")

    try:
        window = MainWindow()
        window.show()
        return app.exec()
    except Exception as exc:  # pragma: no cover - defensive path
        logger.exception("Failed to start the application", exc_info=exc)
        QtWidgets.QMessageBox.critical(None, "Launch failed", f"Unable to start WinInspector Ultimate:\n{exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
