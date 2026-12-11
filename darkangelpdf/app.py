"""Punto de entrada de la aplicación."""
import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from . import __version__
from .ui.theme import ACCENT, ICON_PATH, style
from .ui.window import MainWindow


def main(argv=None):
    argv = sys.argv if argv is None else argv
    app = QApplication(argv)
    app.setApplicationName("DarkAngel PDF")
    app.setApplicationVersion(__version__)
    app.setWindowIcon(QIcon(str(ICON_PATH)))
    app.setStyleSheet(style(ACCENT))
    window = MainWindow()
    window.show()
    if len(argv) > 1:
        window.open_pdf(argv[1])
    return app.exec()
