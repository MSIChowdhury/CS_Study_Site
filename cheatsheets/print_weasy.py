"""Print the 10-side cheat sheet to PDF with WeasyPrint, and report how full each side is.

    PYTHONPATH=<folder with weasyprint> python3 print_weasy.py cs1342-cheatsheet-10.html cs1342-cheatsheet-10.pdf

How full: every side is laid out once more on a very tall page with balanced columns; the height
its two columns need, divided by the height a real page offers, is the fill (over 1.0 = cut off).
"""
import sys

import weasyprint

# WeasyPrint differs from browsers in a few places: size the page box from the page itself.
FIX = """
.page { width: auto !important; height: 11in !important; }
.cols { width: auto !important; }
"""
MEASURE = """
@page { size: 8.5in 60in; margin: 0; }
.page { height: auto !important; display: block !important; }
.cols { column-fill: balance !important; height: auto !important; flex: none !important; }
"""


def find(box, cls):
    if cls in (getattr(box, "element", None) is not None and box.element.get("class", "") or "").split():
        return box
    for child in getattr(box, "children", []) or []:
        hit = find(child, cls)
        if hit is not None:
            return hit
    return None


def main(src, out):
    html = weasyprint.HTML(src)
    # 1. the header and footer heights decide how much room the two columns have
    probe = html.render(stylesheets=[weasyprint.CSS(string=FIX)])
    box = probe.pages[0]._page_box
    top, foot = find(box, "top"), find(box, "foot")
    inner = (11 - 0.28 - 0.22) * 96                     # page height minus the page padding, in CSS px
    room = inner - top.margin_height() - foot.margin_height() - 2
    fixed = FIX + f".cols {{ height: {room:.1f}px !important; flex: none !important; }}"
    doc = html.render(stylesheets=[weasyprint.CSS(string=fixed)])
    doc.write_pdf(out)
    # 2. the same sides on a very tall page with balanced columns: their height / room = how full
    tall = html.render(stylesheets=[weasyprint.CSS(string=FIX.replace("height: 11in !important;", "") + MEASURE)])
    fills = [round(find(p._page_box, "cols").height / room, 3) for p in tall.pages]
    print("pages:", len(doc.pages), "fill per side:", fills)
    if any(f > 0.99 for f in fills) or len(doc.pages) != len(fills):
        print("WARNING: a side is too full")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
