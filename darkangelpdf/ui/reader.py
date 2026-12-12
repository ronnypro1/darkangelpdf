"""Visor de PDF: desplazamiento continuo, ajuste al ancho y modo oscuro.

PySide6 no incluye QtPdf, así que se dibuja con PDFium (pypdfium2). Solo se
renderizan las páginas cercanas a la zona visible.
"""
import pypdfium2 as pdfium
from PIL import Image, ImageOps
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QLabel, QScrollArea, QVBoxLayout, QWidget

MARGIN = 24
MAX_WIDTH = 1100


def _darken(image):
    """Invierte la luminosidad y gira el tono 180° para no dejar la página en negativo."""
    hue, sat, val = ImageOps.invert(image).convert("HSV").split()
    hue = hue.point(lambda x: (x + 128) % 256)
    return Image.merge("HSV", (hue, sat, val)).convert("RGB")


class PdfView(QScrollArea):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        self.setFrameShape(QScrollArea.Shape.NoFrame)
        self.pdf = None
        self.dark = False
        self.zoom = 1.0
        self._labels = []
        self._sizes = []  # (ancho, alto) de cada página en puntos
        self._done = set()

        self._box = QWidget()
        self._layout = QVBoxLayout(self._box)
        self._layout.setContentsMargins(MARGIN, MARGIN, MARGIN, MARGIN)
        self._layout.setSpacing(16)
        self._layout.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
        self.setWidget(self._box)
        self.verticalScrollBar().valueChanged.connect(self._render_visible)

    # --- API ------------------------------------------------------------
    def page_count(self):
        return len(self.pdf) if self.pdf else 0

    def load(self, path):
        """Abre un PDF. Lanza pdfium.PdfiumError si no se puede."""
        document = pdfium.PdfDocument(str(path))
        self.close_document()
        self.pdf = document
        self._sizes = [document[i].get_size() for i in range(len(document))]
        for _ in self._sizes:
            label = QLabel()
            self._layout.addWidget(label)
            self._labels.append(label)
        self._relayout()

    def close_document(self):
        for label in self._labels:
            label.deleteLater()
        self._labels, self._sizes = [], []
        self._done.clear()
        if self.pdf:
            self.pdf.close()
        self.pdf = None

    def set_dark(self, on):
        self.dark = on
        self._done.clear()
        self._render_visible()

    # --- interno --------------------------------------------------------
    def _page_width(self):
        available = self.viewport().width() - 2 * MARGIN - 2
        return max(120, int(min(available, MAX_WIDTH) * self.zoom))

    def _relayout(self):
        width = self._page_width()
        for label, (w, h) in zip(self._labels, self._sizes):
            label.setFixedSize(width, int(width * h / w))
            label.setPixmap(QPixmap())
            label.setStyleSheet("background: #1a1028; border-radius: 4px;")
        self._done.clear()
        QTimer.singleShot(0, self._render_visible)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.pdf:
            self._relayout()

    def _render_visible(self):
        if not self.pdf:
            return
        top = self.verticalScrollBar().value()
        height = self.viewport().height()
        low, high = top - height, top + 2 * height
        for index, label in enumerate(self._labels):
            if index in self._done:
                continue
            if label.y() + label.height() < low or label.y() > high:
                continue
            self._render(index, label)

    def _render(self, index, label):
        page = self.pdf[index]
        scale = label.width() / self._sizes[index][0]
        image = page.render(scale=scale).to_pil().convert("RGB")
        if self.dark:
            image = _darken(image)
        qimage = QImage(image.tobytes(), image.width, image.height, 3 * image.width,
                        QImage.Format.Format_RGB888).copy()
        label.setPixmap(QPixmap.fromImage(qimage))
        label.setStyleSheet("")
        self._done.add(index)
