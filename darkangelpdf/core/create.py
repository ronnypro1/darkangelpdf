"""Crear PDF nuevos."""
from pathlib import Path

from PIL import Image, ImageOps


def _load(path):
    image = ImageOps.exif_transpose(Image.open(path))
    if image.mode != "RGB":
        image = image.convert("RGB")  # el PDF no admite transparencia aquí
    return image


def images_to_pdf(paths, out):
    """Un PDF con una imagen por página, en el orden dado."""
    paths = list(paths)
    if not paths:
        raise ValueError("No hay imágenes.")
    images = [_load(path) for path in paths]
    first, rest = images[0], images[1:]
    out = Path(out)
    first.save(out, "PDF", save_all=True, append_images=rest, resolution=150.0)
    return out
