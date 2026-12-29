"""The GitHub Pages landing page is written by hand, so check its links."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
PAGE = (ROOT / "landing" / "index.html").read_text(encoding="utf-8")
LINKS = set(re.findall(r'href="([^"]+)"', PAGE))
NOTEBOOKS = sorted(path.stem for path in (ROOT / "notebooks").glob("*.py"))


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_every_notebook_is_linked(name):
    assert {f"{name}.html", f"{name}-edit.html"} <= LINKS


def test_every_notebook_link_exists():
    linked = {
        link.removesuffix(".html").removesuffix("-edit")
        for link in LINKS
        if link.endswith(".html") and "://" not in link
    }
    assert linked <= set(NOTEBOOKS)
