# DarkAngel PDF

Lector, editor y creador de PDF con diseño neón para Linux y Windows.
Hermano de [NocheBeat](https://github.com/ronnypro1/nochebeat). La versión
de Android está en [darkangelpdf-android](https://github.com/ronnypro1/darkangelpdf-android).

**Estado:** en desarrollo (v0.1).

## Funciones (v0.1)

- Lector (PDFium) con desplazamiento continuo, ajuste al ancho y modo oscuro (`Ctrl+D`)
- Unir varios PDF en uno
- Extraer páginas (`1-3,5`)
- Crear un PDF a partir de imágenes

## Próximamente

Rotar y reordenar páginas, anotar y resaltar, firmar, convertidores
(PDF → imágenes, Word → PDF con LibreOffice), OCR, comprimir y proteger con contraseña.

## Ejecutar desde el código

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
darkangelpdf            # o: python -m darkangelpdf archivo.pdf
```

Pruebas del núcleo (no abren ventanas):

```bash
pip install pytest && python -m pytest
```

## Estructura

```
darkangelpdf/core/   lógica de PDF (pypdf, Pillow), sin interfaz
darkangelpdf/ui/     ventana y tema neón (PySide6)
tests/               pruebas del núcleo
packaging/           empaquetado (pendiente)
```

## Licencia

GPL-3.0. Ver [LICENSE](LICENSE).

## Contribuciones

Este proyecto no acepta pull requests ni código de terceros.
Los reportes de errores y las ideas son bienvenidos en Issues.
