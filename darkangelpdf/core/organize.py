"""Unir, dividir y rotar páginas."""
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def _save(writer, out):
    out = Path(out)
    with open(out, "wb") as handle:
        writer.write(handle)
    return out


def parse_ranges(text, total):
    """'1-3,5' -> [0, 1, 2, 4] (índices desde 0). Lanza ValueError si algo no vale."""
    pages = []
    for part in text.replace(" ", "").split(","):
        if not part:
            continue
        start, dash, end = part.partition("-")
        if not start.isdigit() or (dash and not end.isdigit()):
            raise ValueError(f"Rango no válido: {part!r}")
        first = int(start)
        last = int(end) if dash else first
        if first < 1 or last < first or last > total:
            raise ValueError(f"Fuera de rango (1-{total}): {part!r}")
        pages.extend(range(first - 1, last))
    if not pages:
        raise ValueError("No se indicó ninguna página.")
    return pages


def page_count(path):
    return len(PdfReader(str(path)).pages)


def merge(paths, out):
    """Une los PDF en el orden dado."""
    paths = list(paths)
    if len(paths) < 2:
        raise ValueError("Hacen falta al menos dos PDF.")
    writer = PdfWriter()
    for path in paths:
        writer.append(str(path))
    return _save(writer, out)


def extract(path, ranges_text, out):
    """Crea un PDF solo con las páginas indicadas."""
    reader = PdfReader(str(path))
    writer = PdfWriter()
    for index in parse_ranges(ranges_text, len(reader.pages)):
        writer.add_page(reader.pages[index])
    return _save(writer, out)


def split_each(path, out_dir):
    """Una página por archivo: nombre_001.pdf, nombre_002.pdf..."""
    path = Path(path)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(path))
    files = []
    for number, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        files.append(_save(writer, out_dir / f"{path.stem}_{number:03d}.pdf"))
    return files


def rotate(path, out, degrees, ranges_text=None):
    """Gira páginas (todas, o las indicadas) en múltiplos de 90 grados."""
    if degrees % 90:
        raise ValueError("Los grados deben ser múltiplo de 90.")
    reader = PdfReader(str(path))
    chosen = set(parse_ranges(ranges_text, len(reader.pages))) if ranges_text else None
    writer = PdfWriter()
    for index, page in enumerate(reader.pages):
        if chosen is None or index in chosen:
            page.rotate(degrees)
        writer.add_page(page)
    return _save(writer, out)
