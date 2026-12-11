import pytest
from PIL import Image
from pypdf import PdfReader, PdfWriter

from darkangelpdf.core import create, organize


def make_pdf(path, pages):
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=200, height=300)
    with open(path, "wb") as handle:
        writer.write(handle)
    return path


def test_parse_ranges():
    assert organize.parse_ranges("1-3,5", 5) == [0, 1, 2, 4]
    assert organize.parse_ranges(" 2 ", 5) == [1]


@pytest.mark.parametrize("text", ["", "0", "6", "3-2", "a", "1-", "1-9"])
def test_parse_ranges_invalid(text):
    with pytest.raises(ValueError):
        organize.parse_ranges(text, 5)


def test_merge(tmp_path):
    a = make_pdf(tmp_path / "a.pdf", 2)
    b = make_pdf(tmp_path / "b.pdf", 3)
    out = organize.merge([a, b], tmp_path / "out.pdf")
    assert organize.page_count(out) == 5


def test_merge_needs_two(tmp_path):
    a = make_pdf(tmp_path / "a.pdf", 1)
    with pytest.raises(ValueError):
        organize.merge([a], tmp_path / "out.pdf")


def test_extract(tmp_path):
    src = make_pdf(tmp_path / "src.pdf", 6)
    out = organize.extract(src, "1-2,6", tmp_path / "out.pdf")
    assert organize.page_count(out) == 3


def test_split_each(tmp_path):
    src = make_pdf(tmp_path / "doc.pdf", 3)
    files = organize.split_each(src, tmp_path / "pages")
    assert [f.name for f in files] == ["doc_001.pdf", "doc_002.pdf", "doc_003.pdf"]
    assert all(organize.page_count(f) == 1 for f in files)


def test_rotate(tmp_path):
    src = make_pdf(tmp_path / "src.pdf", 2)
    out = organize.rotate(src, tmp_path / "out.pdf", 90, "2")
    pages = PdfReader(str(out)).pages
    assert (pages[0].rotation, pages[1].rotation) == (0, 90)


def test_rotate_invalid(tmp_path):
    src = make_pdf(tmp_path / "src.pdf", 1)
    with pytest.raises(ValueError):
        organize.rotate(src, tmp_path / "out.pdf", 45)


def test_images_to_pdf(tmp_path):
    first = tmp_path / "a.png"
    second = tmp_path / "b.png"
    Image.new("RGBA", (80, 120), (255, 79, 216, 128)).save(first)  # con transparencia
    Image.new("RGB", (120, 80), "white").save(second)
    out = create.images_to_pdf([first, second], tmp_path / "out.pdf")
    assert organize.page_count(out) == 2


def test_images_to_pdf_empty(tmp_path):
    with pytest.raises(ValueError):
        create.images_to_pdf([], tmp_path / "out.pdf")
