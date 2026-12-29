# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Educational Streamlit web application providing interactive Python code snippets for mathematics and statistics.

**Live deployments:**

- AWS EC2: https://koysor.duckdns.org/maths/
- GitHub Pages (marimo notebooks): https://koysor.github.io/maths-python/ — `.github/workflows/deploy-marimo.yml` exports each `notebooks/*.py` twice, as `<name>.html` (read-only, no code) and `<name>-edit.html` (editable code). The site's front page is the hand-written `landing/index.html`, which must link every notebook (`tests/test_landing_page.py`). **Whenever you create a notebook, by any route, add its card to the relevant section of that page**, following "Landing page" in `.claude/skills/new-notebook/SKILL.md`; update or remove the card when a notebook is renamed or deleted. Notebooks run in Pyodide in the browser, so they cannot import `maths_lib`. On a push to `main`, that workflow runs only when notebooks, `landing/`, dependencies or the workflow itself change, and `deploy-ec2.yml` is skipped when only notebooks, `docs/`, `tests/` or Markdown change (either can be run by hand from the Actions tab). Add a new one with the `new-notebook` skill (`/new-notebook <name> <topic>`); general marimo rules are in the shared `koysor-skills:marimo-helper` skill (from `repo-tools`).

## Commands

**Run the application:**

```bash
./launch_streamlit_app.sh
# or directly:
uv run streamlit run app/maths_python.py
```

**Format code:**

```bash
uv run black .
```

**Lint code:**

```bash
uv run ruff check .
```

**Type check the library:**

```bash
uv run mypy src/maths_lib
uv run mypy --check-untyped-defs app/  # pages
```

**CI runs the format and lint checks on the entire repo** (not just `app/`), so format and lint from the root.

**Docker (local):**

```bash
cd docker
docker-compose up --build
# or directly:
docker build -f docker/Dockerfile -t maths-python .
docker run -p 8505:8501 maths-python
```

**Run tests:**

```bash
uv run pytest                          # Run all tests
uv run pytest tests/test_calculus.py   # Run a single test file
```

**Dependency management (uses uv):**

```bash
uv sync           # Install dependencies
uv add <package>  # Add new dependency
```

**Pre-commit hooks** (Black, Ruff, detect-secrets) run automatically on `git commit`. Black will auto-reformat files and abort the commit — re-stage the reformatted files and commit again.

## Architecture

**Multi-page Streamlit app** where each `.py` file in `app/pages/` becomes a navigable page.

**Entry point:** `app/maths_python.py`

**Page organization:** Numeric prefixes control sidebar order (e.g., `100_calculus.py`, `200_integration.py`). Prefixes are auto-hidden in the UI.

**Topic clusters:**

- 100s: Calculus/Differentiation
- 200s: Integration techniques
- 700s: Linear algebra
- 800s: Probability & statistics
- 850s–860s: Algebra (logarithms, completing the square)
- 999s: Reference pages

**Library:** `src/maths_lib/` is an installable package (`calculus`, `algebra`, `logarithms`, `plotting`). Put code here if the reader never sees it or several pages share it, and import it with `from maths_lib.calculus import ...`. Code displayed on a page as part of a lesson stays in that page. `tests/test_pages.py` runs every page with the `sys.path` that `streamlit run` sets, so imports from `app.` fail.

**Dependencies:** anything the app needs at runtime belongs in `[project].dependencies`, because the Docker image installs with `--no-dev`. `tests/test_dependencies.py` checks this.

## Page Pattern

Each page follows this structure:

1. `st.set_page_config(layout="wide")`
2. Markdown content with LaTeX math notation
3. Code snippets, using the pattern below
4. Interactive components (sliders, inputs) for visualization

**Code snippets:** there is one pattern. Define the code once as a string, then pass that same string to both `st.code` and `exec`, so the code shown is the code run. Use columns to place it:

```python
snippet = """
import numpy as np
import streamlit as st
...
st.write(result)
"""
col_code, _ = st.columns([4, 2])  # standalone snippet with its output below
with col_code:
    st.code(snippet, language="python")
    exec(snippet)
```

For code beside its output (such as a chart), call `st.code` in one column and `exec` in the other. A snippet must import everything it uses. Longer snippets may live in `app/pages/code_snippets/`, read into a string; `tests/test_snippets.py` runs those.

## Key Libraries

### Symbolic Mathematics

- **SymPy** - Computer algebra system for symbolic mathematics
  - Symbolic differentiation and integration
  - Equation solving and simplification
  - LaTeX output via `sympy.latex()` for mathematical rendering
  - Limit calculations and series expansions

### Numerical Computing

- **NumPy** - Fundamental numerical computing
  - Array operations for numerical examples
  - Linear algebra operations for matrix calculations
  - Random number generation for probability demonstrations

- **SciPy** - Scientific computing and advanced numerical methods
  - `scipy.stats` - Probability distributions and statistical functions
  - `scipy.integrate` - Numerical integration methods
  - `scipy.linalg` - Advanced linear algebra operations
  - `scipy.special` - Special mathematical functions

- **pandas** - Data manipulation and tabular data
  - DataFrame structures for organising computational results
  - Data presentation in interactive examples

### Visualisation

- **Matplotlib** - Plotting and visualisations
  - Function plots for calculus demonstrations
  - Distribution plots for probability topics
  - 3D surface plots for multivariable calculus

### Web Application

- **Streamlit** - Interactive web application framework
  - Multi-page navigation for topic organisation
  - Interactive widgets (sliders, inputs) for parameter adjustment
  - LaTeX rendering via `st.latex()`

### Development Tools

- **JupyterLab / Marimo** - Interactive notebook environments
- **pytest** - Testing framework
- **Black** - Code formatting
- **Ruff** - Linting

## Conventions

- Use British English spellings (e.g., "colour", "centre", "organised", "behaviour")
- Use two spaces after a full stop in new prose strings (`st.info`, `st.markdown`, etc.); older pages are mixed
- New draft pages use `*_.py` pattern and are gitignored; pages without a numeric prefix appear in the sidebar but have no guaranteed ordering
- Use `st.latex()` for math notation with SymPy's `latex()` function
- Wide layout is standard: `st.set_page_config(layout="wide")`
- Column-based layouts for side-by-side content
- Heatmaps: use `cmap="Blues"` with `vmin=0, vmax=abs_max*2` for non-negative matrices; use `cmap="RdBu_r"` with symmetric `vmin=-abs_max, vmax=abs_max` when the matrix contains negative values

## Notation boxes in notebooks

**Every notebook in `notebooks/` must explain its mathematical notation in an info box immediately before the first use of that notation.**  This applies to new notebooks and to edits of existing ones.

- A box is its own `mo.md` element (a cell, or an item in the `mo.vstack` where the notation appears), shown with `.callout(kind="info")`:

  ```python
  mo.md(r"""
  **Notation**

  | Symbol | Meaning |
  |---|---|
  | $\mathbb{E}[X]$ | Expectation: the long-run average value of $X$ |
  """).callout(kind="info")
  ```

- Explain everything beyond basic arithmetic: letters and what they stand for, Greek letters (with their names), operators such as $\sum$, $\le$, $\mid$ and $!$, functions such as $\ln$, and distribution names.  Write the symbol in the box in LaTeX, exactly as it is used.
- List only notation that is new at that point, in plain English.  A heading may name a symbol, provided the box comes before its first use in the text.
- `tests/test_notebook_notation.py` enforces this for the symbols in its `NOTATION` list, so run `uv run pytest tests/test_notebook_notation.py` after any notebook change.  Add a new symbol to that list when a notebook first uses one.  The test cannot check plain letters such as $n$ or $X$, so check those by reading the notebook.

## Interactive features in notebooks

Add an interactive feature where it helps the reader learn something, not for its own sake.  Consider these for every new notebook and for substantial edits:

- **Change an assumption and see the conclusion break.**  This is worth the most: correlation between defaults, a loaded die, a small sample, non-Normal data.  A control that only redraws a density is worth much less if the notebook already has one.
- **Turn a fixed worked case into controls** when its numbers are worth exploring, such as strike and volatility.
- **Make an abstract property visible**, such as memorylessness, by drawing both sides of the identity.
- **Let the reader choose the seed** of a simulation, so that one fixed run is not mistaken for the answer: `mo.ui.number(start=0, stop=99999, step=1, value=42, label="Random seed")`, used as `int(seed_input.value or 0)` and shown beside the output.
- **Predict, then reveal:** one question before the summary, with the answer inside `mo.accordion({"Show the answer": ...})`.

Leave a feature out if it adds nothing.  Keep computation light enough for the browser, check the controls at their extreme values, and make sure the surrounding prose stays true at every setting.  Notation boxes apply to the new content too.

## Notation guide

`docs/notation.md` is the guide to all mathematical notation used in maths-python, quant-finance and a private study-notes repo (named in `CLAUDE.private.md` in the repos folder). **Every code change in this repo must check it.** If the change adds a symbol, removes the last use of one, or gives a symbol a new meaning, update the guide in the same branch and commit. If nothing changed, say so when reporting the change. The same rule is in the `CLAUDE.md` of quant-finance and of the private repo; changes there update this file in a separate commit here.

- Keep the guide's *Used in* column to `MP` (maths-python) and `QF` (quant-finance); a symbol used only in the private repo gets `—`.
- **This repo is public: never name the private repo, its modules, lectures or exams anywhere in it**, including `docs/`, commit messages and pull requests, and never link to or quote its files. Refer to it only as "the private notes".
- When a change uses a symbol in a way that clashes with another repo, add it to the "Overloaded symbols" or "Differences between repos" table rather than renaming code to match.
