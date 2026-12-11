"""Ventana principal: lector con barra de herramientas."""
from pathlib import Path

from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QFileDialog, QInputDialog, QMainWindow, QMessageBox, QToolBar

from ..core import create, organize
from pypdfium2 import PdfiumError

from ..i18n import tr
from .reader import PdfView
from .theme import ACCENT, glow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DarkAngel PDF")
        self.resize(1100, 760)
        self.current = None

        self.view = PdfView(self)
        self.setCentralWidget(self.view)
        self._build_toolbar()

    def _build_toolbar(self):
        bar = QToolBar(self)
        bar.setMovable(False)
        self.addToolBar(bar)
        self._add(bar, tr("open"), self.choose_pdf, QKeySequence.StandardKey.Open)
        self._add(bar, tr("merge"), self.merge_pdfs)
        self._add(bar, tr("split"), self.split_pdf)
        self._add(bar, tr("images"), self.images_to_pdf)
        night = QAction(tr("night"), self)
        night.setCheckable(True)
        night.setShortcut("Ctrl+D")
        night.toggled.connect(self.view.set_dark)
        bar.addAction(night)
        glow(bar, ACCENT, 20)

    def _add(self, bar, text, slot, shortcut=None):
        action = QAction(text, self)
        if shortcut:
            action.setShortcut(shortcut)
        action.triggered.connect(slot)
        bar.addAction(action)

    # --- lectura -------------------------------------------------------
    def choose_pdf(self):
        path, _ = QFileDialog.getOpenFileName(self, tr("open_title"), "", tr("pdf_files"))
        if path:
            self.open_pdf(path)

    def open_pdf(self, path):
        try:
            self.view.load(path)
        except (PdfiumError, OSError):
            QMessageBox.warning(self, "DarkAngel PDF", tr("open_error"))
            return
        self.current = path
        self.setWindowTitle(f"{Path(path).name} — DarkAngel PDF")

    # --- herramientas --------------------------------------------------
    def _ask_save(self, suggestion):
        path, _ = QFileDialog.getSaveFileName(self, tr("save_title"), suggestion, tr("pdf_files"))
        if path and not path.lower().endswith(".pdf"):
            path += ".pdf"
        return path

    def _run(self, work):
        try:
            result = work()
        except Exception as error:  # se muestra tal cual: el usuario ve qué falló
            QMessageBox.warning(self, "DarkAngel PDF", tr("error", detail=error))
            return
        self.statusBar().showMessage(tr("saved", path=result), 8000)

    def merge_pdfs(self):
        paths, _ = QFileDialog.getOpenFileNames(self, tr("merge_title"), "", tr("pdf_files"))
        if len(paths) < 2:
            if paths:
                QMessageBox.information(self, "DarkAngel PDF", tr("need_two"))
            return
        out = self._ask_save("unido.pdf")
        if out:
            self._run(lambda: organize.merge(paths, out))

    def split_pdf(self):
        if not self.current:
            QMessageBox.information(self, "DarkAngel PDF", tr("need_open"))
            return
        text, ok = QInputDialog.getText(self, tr("split"), tr("ranges_prompt"))
        if not ok:
            return
        out = self._ask_save(f"{Path(self.current).stem}_extracto.pdf")
        if out:
            self._run(lambda: organize.extract(self.current, text, out))

    def images_to_pdf(self):
        paths, _ = QFileDialog.getOpenFileNames(self, tr("images_title"), "", tr("image_files"))
        if not paths:
            return
        out = self._ask_save("imagenes.pdf")
        if out:
            self._run(lambda: create.images_to_pdf(paths, out))
