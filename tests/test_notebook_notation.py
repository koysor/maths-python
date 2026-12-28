"""Every notebook must explain its notation in an info box before first using it.

A notation box is a ``mo.md`` string starting ``**Notation**``, shown with
``.callout(kind="info")``.  The check reads the maths between dollar signs in
source order.  It recognises the symbols listed in ``NOTATION``; it cannot check
letters such as ``n`` or ``X``, which the boxes must still explain.
"""

import ast
import re
from pathlib import Path

import pytest

NOTEBOOKS = sorted((Path(__file__).parent.parent / "notebooks").glob("*.py"))

# Name of each piece of notation, and a pattern that finds it in LaTeX
NOTATION = {
    "sum": r"\\sum",
    "product": r"\\prod",
    "integral": r"\\int(?![a-z])",
    "limit": r"\\lim",
    "tends to": r"\\to(?![a-z])|\\xrightarrow",
    "infinity": r"\\infty",
    "implies": r"\\Longrightarrow",
    "if and only if": r"\\iff",
    "binomial coefficient": r"\\binom",
    "factorial": r"[a-z0-9}]!",
    "distributed as": r"\\sim(?![a-z])",
    "given": r"\\mid",
    "not equal": r"\\neq?(?![a-z])",
    "delta": r"\\delta",
    "absolute value": r"\\lvert",
    "member of": r"\\in(?![a-z])",
    "and so on": r"\\[lc]dots",
    "at most": r"\\leq?(?![a-z])",
    "at least": r"\\geq?(?![a-z])",
    "approximately": r"\\approx",
    "plus or minus": r"\\pm",
    "square root": r"\\sqrt",
    "natural logarithm": r"\\ln(?![a-z])",
    "mean bar": r"\\bar",
    "estimate hat": r"\\hat",
    "expectation": r"\\mathbb\{E\}",
    "variance": r"Var\}",
    "Normal distribution": r"\\mathcal\{N\}",
    "alpha": r"\\alpha",
    "beta": r"\\beta",
    "Gamma": r"\\Gamma",
    "gamma": r"\\gamma",
    "tau": r"\\tau",
    "xi": r"\\xi",
    "theta": r"\\theta",
    "lambda": r"\\lambda",
    "mu": r"\\mu",
    "nu": r"\\nu(?![a-z])",
    "pi": r"\\pi",
    "sigma": r"\\sigma",
    "phi": r"\\phi",
    "Phi": r"\\Phi",
    "chi": r"\\chi",
    "partial derivative": r"\\partial",
    "gradient": r"\\nabla",
    "epsilon": r"\\varepsilon",
}


def _strings(path: Path) -> list[str]:
    """The notebook's strings in the order a reader meets them."""
    source = path.read_text(encoding="utf-8")
    found = []
    for cell, function in enumerate(ast.parse(source).body):
        if not isinstance(function, ast.FunctionDef):
            continue
        labels = {
            id(keyword.value)
            for node in ast.walk(function)
            if isinstance(node, ast.Call)
            for keyword in node.keywords
            if keyword.arg == "label"
        }
        inside_fstring = {
            id(part)
            for node in ast.walk(function)
            if isinstance(node, ast.JoinedStr)
            for part in ast.walk(node)
            if part is not node
        }
        for node in ast.walk(function):
            if id(node) in inside_fstring or not (
                isinstance(node, ast.JoinedStr)
                or (isinstance(node, ast.Constant) and isinstance(node.value, str))
            ):
                continue
            segment = ast.get_source_segment(source, node)
            text = segment.replace("\\\\", "\\")
            text = text.replace("{{", "{").replace("}}", "}")
            # A widget's label is displayed after the prose of its cell
            position = (cell, id(node) in labels, node.lineno, node.col_offset)
            found.append((position, text))
    return [text for _, text in sorted(found)]


def _is_box(text: str) -> bool:
    return re.match(r"""[rf]*("{3}|")\s*\*\*Notation\*\*""", text) is not None


def _maths(text: str) -> str:
    """The LaTeX in a string, ignoring headings, which may name a symbol."""
    body = "\n".join(
        line for line in text.split("\n") if not line.lstrip().startswith("#")
    )
    return " ".join(
        display or inline
        for display, inline in re.findall(r"\$\$(.+?)\$\$|\$(.+?)\$", body, re.DOTALL)
    )


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda path: path.stem)
def test_notation_is_explained_before_first_use(path):
    explained = set()
    unexplained = set()
    for text in _strings(path):
        maths = _maths(text)
        used = {name for name, pattern in NOTATION.items() if re.search(pattern, maths)}
        if _is_box(text):
            explained |= used
        else:
            unexplained |= used - explained

    assert (
        not unexplained
    ), f"{path.name} uses {sorted(unexplained)} before a notation box explains it"
