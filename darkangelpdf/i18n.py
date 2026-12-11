"""Textos en español e inglés. El idioma se toma del sistema."""
import locale

_ES = {
    "open": "Abrir",
    "night": "Modo oscuro",
    "merge": "Unir",
    "split": "Dividir",
    "images": "Imagen → PDF",
    "open_title": "Abrir PDF",
    "merge_title": "Elegir los PDF a unir (en orden)",
    "images_title": "Elegir imágenes",
    "save_title": "Guardar PDF",
    "ranges_prompt": "Páginas a extraer (ejemplo: 1-3,5):",
    "need_two": "Elige al menos dos PDF.",
    "need_open": "Abre un PDF primero.",
    "saved": "Guardado: {path}",
    "error": "No se pudo completar la operación:\n{detail}",
    "open_error": "No se pudo abrir el archivo.",
    "pdf_files": "Archivos PDF (*.pdf)",
    "image_files": "Imágenes (*.png *.jpg *.jpeg *.webp *.bmp)",
}

_EN = {
    "open": "Open",
    "night": "Dark mode",
    "merge": "Merge",
    "split": "Split",
    "images": "Image → PDF",
    "open_title": "Open PDF",
    "merge_title": "Choose the PDFs to merge (in order)",
    "images_title": "Choose images",
    "save_title": "Save PDF",
    "ranges_prompt": "Pages to extract (example: 1-3,5):",
    "need_two": "Choose at least two PDFs.",
    "need_open": "Open a PDF first.",
    "saved": "Saved: {path}",
    "error": "The operation could not be completed:\n{detail}",
    "open_error": "The file could not be opened.",
    "pdf_files": "PDF files (*.pdf)",
    "image_files": "Images (*.png *.jpg *.jpeg *.webp *.bmp)",
}


def _language():
    code = (locale.getlocale()[0] or "").lower()
    return "es" if code.startswith("es") else "en"


_TABLE = _ES if _language() == "es" else _EN


def tr(key, **values):
    text = _TABLE.get(key) or _ES[key]
    return text.format(**values) if values else text
