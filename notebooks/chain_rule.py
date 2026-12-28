import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    return mo, np, plt


@app.cell
def _(mo):
    mo.md(r"""
    # The Chain Rule (Function of a Function)

    If a large gear turns a middle gear twice as fast, and the middle gear turns a small one three times as fast, the small gear turns six times as fast as the large one.  Rates of change **multiply** along a chain.  That is the whole of the chain rule.

    This notebook covers:

    1. A function of a function.
    2. Why the rates multiply.
    3. The rule, with a worked example.
    4. Building your own composite functions.
    5. Longer chains, and a common mistake.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. A function of a function
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$ | The starting input |
    | $u = g(x)$ | The **inner** function, and its output $u$ |
    | $y = f(u)$ | The **outer** function, and its output $y$ |
    | $f(g(x))$ | The **composite**: do $g$ first, then $f$ |
    | $\sin x$ | Sine, with $x$ in radians |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A composite feeds one function into another:

    $$x \;\longrightarrow\; u = g(x) \;\longrightarrow\; y = f(u)$$

    Order matters.  With "square" and "sine", $\sin(x^2)$ squares first, while $(\sin x)^2$ takes the sine first.

    ## 2. Why the rates multiply
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\Delta x$ | A small change in $x$ ($\Delta$ is the Greek capital delta) |
    | $\Delta u$, $\Delta y$ | The changes in $u$ and $y$ that it causes |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Nudge $x$ by $\Delta x$.  This moves $u$ by $\Delta u$, which moves $y$ by $\Delta y$.  As long as $\Delta u$ is not zero,

    $$\frac{\Delta y}{\Delta x} = \frac{\Delta y}{\Delta u} \times \frac{\Delta u}{\Delta x}$$

    This is just cancelling fractions.  Here $u = x^2$ and $y = \sin u$.  Shrink the nudge and watch the three ratios.
    """)
    return


@app.cell
def _(mo):
    nudge_point = mo.ui.slider(
        0.2, 2.0, step=0.1, value=1.0, label="Point x", show_value=True
    )
    nudge_size = mo.ui.slider(
        steps=[0.001, 0.01, 0.1, 0.25, 0.5],
        value=0.5,
        label="Nudge Δx",
        show_value=True,
    )
    return nudge_point, nudge_size


@app.cell
def _(mo, np, nudge_point, nudge_size, plt):
    _x = nudge_point.value
    _dx = nudge_size.value
    _u = _x**2
    _du = (_x + _dx) ** 2 - _u
    _dy = np.sin(_u + _du) - np.sin(_u)
    _xs = np.linspace(0, 2.6, 300)
    _us = np.linspace(0, 6.5, 300)

    _fig, (_inner, _outer) = plt.subplots(2, 1, figsize=(8, 6))
    _inner.plot(_xs, _xs**2, linewidth=2)
    _inner.plot([_x, _x + _dx], [_u, _u + _du], "ko")
    _inner.axvspan(_x, _x + _dx, alpha=0.2)
    _inner.axhspan(_u, _u + _du, alpha=0.2, color="C1")
    _inner.set_title("Inner: u = x²")
    _inner.set_xlabel("x")
    _outer.plot(_us, np.sin(_us), color="green", linewidth=2)
    _outer.plot([_u, _u + _du], [np.sin(_u), np.sin(_u + _du)], "ko")
    _outer.axvspan(_u, _u + _du, alpha=0.2, color="C1")
    _outer.set_title("Outer: y = sin u")
    _outer.set_xlabel("u")
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([nudge_point, nudge_size], justify="start", wrap=True),
            mo.md(rf"""
    | Ratio | Value | Limit as the nudge shrinks |
    |---|---|---|
    | $\Delta u / \Delta x$ | {_du / _dx:.4f} | {2 * _x:.4f} |
    | $\Delta y / \Delta u$ | {_dy / _du:.4f} | {np.cos(_u):.4f} |
    | $\Delta y / \Delta x$ | {_dy / _dx:.4f} | {2 * _x * np.cos(_u):.4f} |
    """),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. The rule
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\frac{dy}{dx}$ | Derivative of $y$ with respect to $x$: the limit of $\Delta y / \Delta x$ |
    | $f'$, $g'$ | The derivatives of $f$ and $g$ |
    | $\sqrt{u}$ | Square root of $u$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    $$\frac{dy}{dx} = \frac{dy}{du} \times \frac{du}{dx}$$

    Written another way:

    $$\frac{d}{dx} f(g(x)) = f'(g(x))\, g'(x)$$

    In words: **differentiate the outside, leaving the inside alone, then multiply by the derivative of the inside.**

    **Example:** $y = \sqrt{x^3 + 1}$.

    | Step | Result |
    |---|---|
    | Name the inside | $u = x^3 + 1$, so $y = \sqrt{u}$ |
    | Differentiate each | $\frac{du}{dx} = 3x^2$, $\frac{dy}{du} = \frac{1}{2\sqrt{u}}$ |
    | Multiply | $\frac{dy}{dx} = \frac{3x^2}{2\sqrt{x^3+1}}$ |

    ## 4. Build your own
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $e^u$ | The exponential function, with $e$ about 2.71828 |
    | $\ln u$ | Natural logarithm, only for positive $u$ |
    | $\cos u$ | Cosine, with $u$ in radians |
    | $h$ | A tiny step used to check the answer numerically |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Choose an inner and an outer function.  The product from the chain rule is checked against a direct numerical gradient, $(y(x+h) - y(x-h))/2h$, which knows nothing about the rule.
    """)
    return


@app.cell
def _(mo):
    inner_name = mo.ui.dropdown(
        options=["x²", "3x + 1", "sin x", "x² − 1"], value="x²", label="Inner g(x)"
    )
    outer_name = mo.ui.dropdown(
        options=["sin u", "e^u", "u³", "ln u", "√u"],
        value="sin u",
        label="Outer f(u)",
    )
    chain_point = mo.ui.slider(
        -2.0, 2.0, step=0.1, value=1.0, label="Point x", show_value=True
    )
    return chain_point, inner_name, outer_name


@app.cell
def _(chain_point, inner_name, mo, np, outer_name, plt):
    _g, _dg = {
        "x²": (lambda x: x**2, lambda x: 2 * x),
        "3x + 1": (lambda x: 3 * x + 1, lambda x: 3 + 0 * x),
        "sin x": (np.sin, np.cos),
        "x² − 1": (lambda x: x**2 - 1, lambda x: 2 * x),
    }[inner_name.value]
    _f, _df, _allowed = {
        "sin u": (np.sin, np.cos, lambda u: True),
        "e^u": (np.exp, np.exp, lambda u: True),
        "u³": (lambda u: u**3, lambda u: 3 * u**2, lambda u: True),
        "ln u": (np.log, lambda u: 1 / u, lambda u: u > 0),
        "√u": (np.sqrt, lambda u: 0.5 / np.sqrt(u), lambda u: u > 0),
    }[outer_name.value]
    _x = chain_point.value
    _u = _g(_x)
    _xs = np.linspace(-2, 2, 801)
    with np.errstate(invalid="ignore", divide="ignore"):
        _values = _g(_xs)
        _ys = _f(np.where(_allowed(_values), _values, np.nan))

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_xs, _ys, linewidth=2)
    _ax.set_xlabel("x")
    _ax.set_title("The composite y = f(g(x))")
    _ax.grid(alpha=0.3)

    if _allowed(_u):
        _slope = _df(_u) * _dg(_x)
        _h = min(1e-6, abs(_u) / 100) if outer_name.value in ("ln u", "√u") else 1e-6
        _numeric = (_f(_g(_x + _h)) - _f(_g(_x - _h))) / (2 * _h)
        _near = np.linspace(_x - 0.4, _x + 0.4, 2)
        _ax.plot(_near, _f(_u) + _slope * (_near - _x), "--", color="darkorange")
        _ax.plot(_x, _f(_u), "ko")
        _text = rf"""
    | Quantity | Value |
    |---|---|
    | $u = g(x)$ | {_u:.4f} |
    | $du/dx = g'(x)$ | {_dg(_x):.4f} |
    | $dy/du = f'(u)$ | {_df(_u):.4f} |
    | Product $dy/dx$ | **{_slope:.4f}** |
    | Numerical check | **{_numeric:.4f}** |
    """
    else:
        _text = (
            f"At this point $u = {_u:.4f}$, where the outer function "
            "is not defined or has no gradient.  Move the point."
        )
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack(
                [inner_name, outer_name, chain_point], justify="start", wrap=True
            ),
            mo.md(_text),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Longer chains
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $v$ | A second intermediate variable |
    | $k$ | A constant inside the inner function |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Add a link and you add a factor.  For $y = e^{\sin(x^2)}$, let $v = x^2$, $u = \sin v$ and $y = e^u$:

    $$\frac{dy}{dx} = \frac{dy}{du} \times \frac{du}{dv} \times \frac{dv}{dx}$$

    $$= e^{\sin(x^2)} \times \cos(x^2) \times 2x$$

    **The most common mistake** is to forget the inner derivative: writing $\cos(kx)$ for the derivative of $\sin(kx)$, when it is $k\cos(kx)$.  Change $k$ to see when the mistake happens to be harmless.
    """)
    return


@app.cell
def _(mo):
    wave_factor = mo.ui.slider(
        0.5, 4.0, step=0.5, value=3.0, label="Constant k", show_value=True
    )
    return (wave_factor,)


@app.cell
def _(mo, np, plt, wave_factor):
    _k = wave_factor.value
    _xs = np.linspace(0, 4, 400)
    _ys = np.sin(_k * _xs)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_xs, np.gradient(_ys, _xs), linewidth=5, alpha=0.3, label="Numerical")
    _ax.plot(_xs, _k * np.cos(_k * _xs), label="k cos(kx)")
    _ax.plot(_xs, np.cos(_k * _xs), "--", label="cos(kx), the mistake")
    _ax.set_xlabel("x")
    _ax.set_title("Derivative of sin(kx)")
    _ax.legend()
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack([wave_factor, _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    Run backwards, the chain rule becomes **integration by substitution**: see the [indefinite integral notebook](https://koysor.github.io/maths-python/indefinite_integral.html).
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    What is the derivative of $(3x+1)^5$?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    $15(3x+1)^4$.  The outside gives $5(3x+1)^4$, and the inside contributes a factor of 3.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - A composite applies an inner function and then an outer one.
    - $\frac{dy}{dx} = \frac{dy}{du} \times \frac{du}{dx}$.
    - Differentiate the outside, then multiply by the derivative of the inside.
    - Longer chains have one factor for each link.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
