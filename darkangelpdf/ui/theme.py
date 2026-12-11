"""Tema neón (los mismos colores que NocheBeat). Todo lo visual vive aquí."""
from pathlib import Path

from PySide6.QtGui import QColor
from PySide6.QtWidgets import QGraphicsDropShadowEffect

BASE = "#0c0714"
PANEL = "#120a1e"
MENU = "#1a1028"
TEXT = "#f6f1fb"
MUTED = "#c9bcdc"
ON_ACCENT = "#14081f"
ACCENT = "#ff4fd8"

ICON_PATH = Path(__file__).resolve().parent.parent / "assets" / "darkangelpdf.svg"


def glow(widget, color=ACCENT, radius=28):
    """Resplandor alrededor de un elemento."""
    effect = QGraphicsDropShadowEffect(widget)
    effect.setOffset(0, 0)
    effect.setBlurRadius(radius)
    effect.setColor(QColor(color))
    widget.setGraphicsEffect(effect)


def style(accent=ACCENT):
    r, g, b = QColor(accent).getRgb()[:3]
    soft = f"rgba({r}, {g}, {b}, 45)"
    return f"""
QWidget {{ background: transparent; color: {TEXT}; font-size: 14px; }}
QMainWindow, QDialog, QMessageBox, QInputDialog, QFileDialog {{ background: {BASE}; }}
QToolBar {{ background: {PANEL}; border: 0; padding: 8px; spacing: 8px; }}
QToolButton {{ background: {soft}; color: {TEXT}; border: 1px solid {accent};
    border-radius: 12px; padding: 8px 16px; }}
QToolButton:hover {{ background: {accent}; color: {ON_ACCENT}; }}
QPushButton {{ background: {soft}; border: 1px solid {accent}; border-radius: 12px; padding: 7px 18px; }}
QPushButton:hover {{ background: {accent}; color: {ON_ACCENT}; }}
QLineEdit {{ background: {MENU}; border: 1px solid {accent}; border-radius: 10px; padding: 6px 10px; }}
QMenu {{ background: {MENU}; border: 1px solid {accent}; border-radius: 14px; padding: 6px; }}
QMenu::item {{ padding: 8px 22px; border-radius: 9px; }}
QMenu::item:selected {{ background: {soft}; }}
QStatusBar {{ background: {PANEL}; color: {MUTED}; }}
QScrollBar:vertical {{ background: transparent; width: 10px; }}
QScrollBar::handle:vertical {{ background: {accent}; border-radius: 5px; min-height: 30px; }}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
"""
