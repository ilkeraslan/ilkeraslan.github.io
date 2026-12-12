"""Build Ilker_Aslan_CV.pdf from cv-source/cv.html.

Requires Python 3 with playwright (and its Chromium) and pymupdf.
Run from the repository root:  python3 cv-source/build.py
"""
import pathlib
import tempfile

import pymupdf
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "cv-source" / "cv.html"
OUT = ROOT / "Ilker_Aslan_CV.pdf"


def main():
    with tempfile.TemporaryDirectory() as tmp:
        raw = pathlib.Path(tmp) / "cv.pdf"
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(SRC.as_uri(), wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            page.pdf(path=str(raw), prefer_css_page_size=True, print_background=True)
            browser.close()
        doc = pymupdf.open(raw)
        doc.set_metadata({"title": "Ilker Aslan, PhD · Curriculum vitae", "author": "Ilker Aslan",
                          "subject": "", "keywords": "", "creator": "", "producer": "",
                          "creationDate": "", "modDate": ""})
        doc.del_xml_metadata()
        doc.save(OUT, garbage=4, deflate=True)
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
