import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    import sympy as sp

    return mo, np, plt, sp


@app.cell
def _(mo):
    mo.md(r"""
    # Derivatives

    A speedometer does not tell you how far you have travelled, but how fast that distance is changing **right now**.  A derivative does the same for any function: it measures the rate of change at a single point.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    This notebook covers:

    1. The gradient of a curve.
    2. Differentiating from first principles.
    3. The standard results and rules.
    4. Using derivatives to find maxima and minima.
    5. When a derivative does not exist.
    6. Estimating derivatives on a computer.

    For building polynomials from derivatives, see the [Taylor and Maclaurin series notebook](https://koysor.github.io/maths-python/taylor_series.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. The gradient of a curve
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$ | The input of a function |
    | $f(x)$ | The output of the function $f$ at $x$ |
    | $a$ | The particular point we are interested in |
    | $h$ | A small step along the $x$ axis |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A straight line has one gradient: rise divided by run.  A curve's steepness changes from point to point, so we draw a **chord** from the point at $a$ to the point at $a + h$ and take its gradient:

    $$\frac{f(a+h) - f(a)}{h}$$

    As the step $h$ shrinks, the chord turns into the **tangent**, the line that just touches the curve.  Here $f(x) = x^2$.
    """)
    return


@app.cell
def _(mo):
    chord_point = mo.ui.slider(
        -2.0, 2.0, step=0.5, value=1.0, label="Point a", show_value=True
    )
    chord_step = mo.ui.slider(
        steps=[0.001, 0.01, 0.1, 0.5, 1.0, 2.0],
        value=2.0,
        label="Step h",
        show_value=True,
    )
    return chord_point, chord_step


@app.cell
def _(chord_point, chord_step, mo, np, plt):
    _a = chord_point.value
    _h = chord_step.value
    _xs = np.linspace(-3, 4.5, 300)
    _chord = ((_a + _h) ** 2 - _a**2) / _h

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_xs, _xs**2, linewidth=2, label="$x^2$")
    _ax.plot(_xs, _a**2 + _chord * (_xs - _a), color="darkorange", label="Chord")
    _ax.plot(_xs, _a**2 + 2 * _a * (_xs - _a), "--", color="green", label="Tangent")
    _ax.plot([_a, _a + _h], [_a**2, (_a + _h) ** 2], "ko")
    _ax.set_ylim(-4, 16)
    _ax.set_xlabel("$x$")
    _ax.grid(alpha=0.3)
    _ax.legend()
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([chord_point, chord_step], justify="start", wrap=True),
            _fig,
            mo.md(
                f"Chord gradient: **{_chord:.3f}**.  Tangent gradient: **{2 * _a:.3f}**.  "
                f"The difference is exactly the step, {_h:g}."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. First principles
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\lim_{h \to 0}$ | Limit: the value approached as $h$ gets close to 0 |
    | $\to$ | Tends to |
    | $f'(x)$ | The **derivative** of $f$: the gradient of its tangent at $x$ |
    | $y$, $\frac{dy}{dx}$ | If $y = f(x)$, another way to write the same derivative |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The derivative is the value the chord gradient approaches:

    $$f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}$$

    We cannot simply put $h = 0$, because that gives $0$ divided by $0$.  Simplify first, then let $h$ shrink.  For $f(x) = x^2$:

    $$\frac{(x+h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h \to 2x$$

    so $f'(x) = 2x$, or $\dfrac{dy}{dx} = 2x$ when $y = x^2$.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Standard results and rules
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | A fixed power |
    | $e^x$ | The exponential function, with $e$ about 2.71828 |
    | $\ln x$ | Natural logarithm, the inverse of $e^x$ |
    | $\sin x$, $\cos x$ | Sine and cosine, with $x$ in radians |
    | $u$, $v$ | Two functions of $x$ being combined |
    | $u'$, $v'$ | Their derivatives |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    | Function | Derivative |
    |---|---|
    | $x^n$ | $n x^{n-1}$ |
    | $e^x$ | $e^x$ |
    | $\ln x$ (for positive $x$) | $\frac{1}{x}$ |
    | $\sin x$ | $\cos x$ |
    | $\cos x$ | $-\sin x$ |

    | Rule | Use it for | Result |
    |---|---|---|
    | Sum | $u + v$ | $u' + v'$ |
    | Product | $uv$ | $u'v + uv'$ |
    | Quotient | $\frac{u}{v}$ | $\frac{u'v - uv'}{v^2}$ |
    | Chain | a function of a function, $y$ of $u$ of $x$ | $\frac{dy}{dx} = \frac{dy}{du} \times \frac{du}{dx}$ |

    Pick a function below.  Wherever the top curve is rising, the bottom curve is above zero.
    """)
    return


@app.cell
def _(mo, np, sp):
    symbol_x = sp.Symbol("x")
    examples = {
        "Cubic": symbol_x**3 - 3 * symbol_x,
        "Sine": sp.sin(symbol_x),
        "Exponential": sp.exp(symbol_x),
        "Logarithm": sp.log(symbol_x),
        "Product rule": symbol_x * sp.sin(symbol_x),
        "Quotient rule": symbol_x / (1 + symbol_x**2),
        "Chain rule": sp.sin(symbol_x**2),
    }
    example_name = mo.ui.dropdown(
        options=list(examples), value="Cubic", label="Function"
    )
    example_point = mo.ui.slider(
        0.2, 3.0, step=0.1, value=0.5, label="Point", show_value=True
    )
    example_grid = np.linspace(-3, 3, 600)
    return example_grid, example_name, example_point, examples, symbol_x


@app.cell
def _(example_grid, example_name, example_point, examples, mo, np, plt, sp, symbol_x):
    _expr = examples[example_name.value]
    _slope = sp.diff(_expr, symbol_x)
    _f = sp.lambdify(symbol_x, _expr, "numpy")
    _df = sp.lambdify(symbol_x, _slope, "numpy")
    _xs = (
        example_grid[example_grid > 0.05]
        if example_name.value == "Logarithm"
        else example_grid
    )
    _a = example_point.value

    _fig, (_top, _bottom) = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
    _top.plot(_xs, _f(_xs), linewidth=2)
    _top.plot(_xs, _f(_a) + _df(_a) * (_xs - _a), "--", color="darkorange")
    _top.plot(_a, _f(_a), "ko")
    _span = np.ptp(_f(_xs))
    _top.set_ylim(_f(_xs).min() - 0.1 * _span, _f(_xs).max() + 0.1 * _span)
    _top.set_title("Function and tangent")
    _bottom.plot(_xs, _df(_xs), color="green", linewidth=2)
    _bottom.plot(_a, _df(_a), "ko")
    _bottom.axhline(0, color="grey", linewidth=0.8)
    _bottom.set_title("Derivative")
    _bottom.set_xlabel("x")
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([example_name, example_point], justify="start", wrap=True),
            mo.md(
                f"$$f(x) = {sp.latex(_expr, ln_notation=True)}, \\qquad "
                f"f'(x) = {sp.latex(_slope, ln_notation=True)}$$"
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Maxima and minima
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $f''(x)$, $\frac{d^2y}{dx^2}$ | **Second derivative**: the derivative of the derivative |
    | $V(x)$, $V'(x)$, $V''(x)$ | The volume of the box, and its first and second derivatives |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    At the top of a hill or the bottom of a valley the tangent is flat, so $f'(x) = 0$.  These are **stationary points**.  If $f''(x)$ is negative there, the gradient is falling and the point is a maximum.  If it is positive, it is a minimum.

    **Example.**  Cut a square of side $x$ cm from each corner of a 12 cm square sheet and fold up the sides.  The open box has volume

    $$V(x) = x(12 - 2x)^2, \qquad V'(x) = 12(x-2)(x-6).$$

    The gradient is zero at $x = 2$ and $x = 6$.  At $x = 6$ there is no sheet left.  At $x = 2$, $V''(2) = -48$, so this is the maximum: 128 cubic cm.
    """)
    return


@app.cell
def _(mo):
    box_cut = mo.ui.slider(
        0.0, 6.0, step=0.1, value=1.0, label="Corner side (cm)", show_value=True
    )
    return (box_cut,)


@app.cell
def _(box_cut, mo, np, plt):
    _c = box_cut.value
    _xs = np.linspace(0, 6, 300)
    _volume = _c * (12 - 2 * _c) ** 2
    _rate = 12 * (_c - 2) * (_c - 6)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.plot(_xs, _xs * (12 - 2 * _xs) ** 2, linewidth=2)
    _ax.plot(_c, _volume, "ko")
    _near = np.linspace(_c - 1, _c + 1, 2)
    _ax.plot(_near, _volume + _rate * (_near - _c), "--", color="darkorange")
    _ax.set_xlabel("Corner side (cm)")
    _ax.set_ylabel("Volume (cubic cm)")
    _ax.set_ylim(-10, 160)
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack(
        [
            box_cut,
            _fig,
            mo.md(
                f"Volume **{_volume:.1f}** cubic cm, changing at **{_rate:.1f}** per cm."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. When there is no derivative
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\lvert x \rvert$ | Absolute value: the size of $x$, ignoring its sign |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Zoom in far enough on a differentiable curve and it looks like a straight line.  $\lvert x \rvert$ keeps its corner at 0 however close you look: the gradient is $-1$ from the left and $1$ from the right, so no single limit exists.  A function with a jump has no derivative at the jump either.
    """)
    return


@app.cell
def _(mo):
    zoom_name = mo.ui.dropdown(
        options=["Smooth", "Corner", "Jump"], value="Corner", label="Curve"
    )
    zoom_level = mo.ui.slider(
        steps=[1, 3, 10, 30, 100], value=1, label="Zoom", show_value=True
    )
    return zoom_level, zoom_name


@app.cell
def _(mo, np, plt, zoom_level, zoom_name):
    _w = 2 / zoom_level.value
    _xs = np.linspace(-_w, _w, 401)
    if zoom_name.value == "Smooth":
        _ys = np.sin(_xs) + _xs**2
    elif zoom_name.value == "Corner":
        _ys = np.abs(_xs)
    else:
        # A fixed jump: zooming in must not shrink it
        _ys = np.where(_xs < 0, _xs, _xs + 0.5)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.plot(_xs, _ys, ".", markersize=3)
    _ax.set_title(f"{zoom_name.value} curve near 0, zoom {zoom_level.value}")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack([mo.hstack([zoom_name, zoom_level], justify="start", wrap=True), _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. Derivatives on a computer
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\approx$ | Is approximately equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A computer can estimate a gradient by using a small step.  These are **finite differences**:

    $$\text{forward: } f'(x) \approx \frac{f(x+h) - f(x)}{h}$$

    $$\text{central: } f'(x) \approx \frac{f(x+h) - f(x-h)}{2h}$$

    Smaller steps help only up to a point.  The computer stores about 16 significant figures, so when $f(x+h)$ and $f(x)$ are almost equal, their difference is mostly rounding error.  The chart uses $e^x$ at $x = 1$, where the true derivative is $e$.
    """)
    return


@app.cell
def _(np, plt):
    _hs = np.logspace(-15, -1, 60)
    _forward = np.abs((np.exp(1 + _hs) - np.e) / _hs - np.e)
    _central = np.abs((np.exp(1 + _hs) - np.exp(1 - _hs)) / (2 * _hs) - np.e)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.loglog(_hs, _forward, label="Forward difference")
    _ax.loglog(_hs, _central, label="Central difference")
    _ax.set_xlabel("Step $h$")
    _ax.set_ylabel("Size of error")
    _ax.grid(alpha=0.3)
    _ax.legend()
    _fig.tight_layout()
    _fig
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    If $f'(0) = 0$, must the curve have a maximum or a minimum at 0?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    No.  $f(x) = x^3$ has $f'(0) = 0$ and $f''(0) = 0$, but rises on both sides.  It is a **point of inflection**.  When the second derivative is zero, check the sign of $f'(x)$ either side.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - The derivative $f'(x)$ is the gradient of the tangent, found as a limit of chord gradients.
    - A few standard results and the sum, product, quotient and chain rules cover most functions.
    - Maxima and minima of smooth functions have $f'(x) = 0$, but not every such point is one.
    - Corners and jumps have no derivative.
    - On a computer, the step can be too small as well as too large.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
