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
    # Higher Derivatives

    A car's speedometer measures how fast your position is changing.  The push you feel in your seat measures how fast that **speed** is changing.  A derivative is itself a function, so it can be differentiated again, and again.

    This notebook covers:

    1. Differentiating more than once.
    2. What the second derivative says about the shape of a curve.
    3. Maxima, minima and points of inflection.
    4. Position, velocity and acceleration.
    5. Patterns in the $n$-th derivative, where $n$ counts how many times we differentiate.
    6. Estimating a second derivative on a computer.

    It follows on from the [derivatives notebook](https://koysor.github.io/maths-python/derivatives.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Differentiating again
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$, $y = f(x)$ | The input, and the output of the function $f$ |
    | $f'(x)$, $\frac{dy}{dx}$ | **First derivative**: the gradient of the curve |
    | $f''(x)$, $\frac{d^2y}{dx^2}$ | **Second derivative**: the derivative of $f'(x)$ |
    | $f'''(x)$ | Third derivative |
    | $f^{(n)}(x)$, $\frac{d^ny}{dx^n}$ | The $n$-th derivative.  The brackets show it is not a power |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Each derivative is the derivative of the one before it.  For $f(x) = x^4 - 3x^2$:

    | Derivative | Result |
    |---|---|
    | $f'(x)$ | $4x^3 - 6x$ |
    | $f''(x)$ | $12x^2 - 6$ |
    | $f'''(x)$ | $24x$ |
    | $f^{(4)}(x)$ | $24$ |
    | $f^{(5)}(x)$ | $0$ |

    SymPy does the same, given the number of times to differentiate:
    """)
    return


@app.cell
def _(mo, sp):
    _x = sp.Symbol("x")
    _f = _x**4 - 3 * _x**2
    _rows = [
        {"Times differentiated": _n, "Result": str(sp.diff(_f, _x, _n))}
        for _n in range(1, 6)
    ]
    mo.show_code(mo.ui.table(_rows, selection=None))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. The shape of a curve

    The first derivative says whether a curve is rising or falling.  The second says whether the **gradient** is rising or falling.

    - $f''(x) > 0$: the curve bends upwards, like a cup.  It is **convex**.
    - $f''(x) < 0$: the curve bends downwards, like a cap.  It is **concave**.

    Move the point and compare the three curves.
    """)
    return


@app.cell
def _(mo):
    shape_name = mo.ui.dropdown(
        options=["x³ − 3x", "x⁴ − 3x²", "sin x", "Bell curve"],
        value="x³ − 3x",
        label="Function",
    )
    shape_point = mo.ui.slider(
        -2.0, 2.0, step=0.1, value=0.5, label="Point x", show_value=True
    )
    return shape_name, shape_point


@app.cell
def _(mo, np, plt, shape_name, shape_point):
    _functions = {
        "x³ − 3x": (
            lambda x: x**3 - 3 * x,
            lambda x: 3 * x**2 - 3,
            lambda x: 6 * x,
        ),
        "x⁴ − 3x²": (
            lambda x: x**4 - 3 * x**2,
            lambda x: 4 * x**3 - 6 * x,
            lambda x: 12 * x**2 - 6,
        ),
        "sin x": (np.sin, np.cos, lambda x: -np.sin(x)),
        "Bell curve": (
            lambda x: np.exp(-(x**2)),
            lambda x: -2 * x * np.exp(-(x**2)),
            lambda x: (4 * x**2 - 2) * np.exp(-(x**2)),
        ),
    }
    _f, _df, _d2f = _functions[shape_name.value]
    _a = shape_point.value
    _xs = np.linspace(-2.2, 2.2, 400)

    _fig, _axes = plt.subplots(3, 1, figsize=(8, 6), sharex=True)
    for _ax, _g, _title, _colour in zip(
        _axes,
        (_f, _df, _d2f),
        ("Function and tangent", "First derivative", "Second derivative"),
        ("C0", "C1", "C2"),
    ):
        _ax.plot(_xs, _g(_xs), color=_colour, linewidth=2)
        _ax.plot(_a, _g(_a), "ko")
        _ax.axhline(0, color="grey", linewidth=0.8)
        _ax.set_title(_title)
        _ax.grid(alpha=0.3)
    _span = np.ptp(_f(_xs))
    _axes[0].plot(_xs, _f(_a) + _df(_a) * (_xs - _a), "k--", linewidth=1)
    _axes[0].set_ylim(_f(_xs).min() - 0.2 * _span, _f(_xs).max() + 0.2 * _span)
    _axes[2].set_xlabel("x")
    _fig.tight_layout()

    _second = float(_d2f(_a))
    if np.isclose(_second, 0):
        _shape = "neither way at this instant"
    elif _second > 0:
        _shape = "upwards (convex)"
    else:
        _shape = "downwards (concave)"

    mo.vstack(
        [
            mo.hstack([shape_name, shape_point], justify="start", wrap=True),
            mo.md(
                f"Gradient **{float(_df(_a)):.3f}**, second derivative "
                f"**{_second:.3f}**: the curve bends **{_shape}**."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Maxima, minima and inflection

    Where $f'(x) = 0$ the curve is flat for an instant.  The **second-derivative test** then asks which way it bends:

    | At a flat point | Conclusion |
    |---|---|
    | $f''(x) > 0$ | Minimum |
    | $f''(x) < 0$ | Maximum |
    | $f''(x) = 0$ | The test says nothing |

    A **point of inflection** is where the curve changes from bending one way to bending the other, so $f''(x)$ changes sign.  All three curves below have $f'(0) = 0$ and $f''(0) = 0$.
    """)
    return


@app.cell
def _(mo):
    flat_name = mo.ui.dropdown(options=["x⁴", "−x⁴", "x³"], value="x⁴", label="Curve")
    return (flat_name,)


@app.cell
def _(flat_name, mo, np, plt):
    _xs = np.linspace(-1.2, 1.2, 300)
    _ys, _verdict = {
        "x⁴": (_xs**4, "a **minimum**"),
        "−x⁴": (-(_xs**4), "a **maximum**"),
        "x³": (_xs**3, "a **point of inflection**"),
    }[flat_name.value]

    _fig, _ax = plt.subplots(figsize=(8, 3))
    _ax.plot(_xs, _ys, linewidth=2)
    _ax.plot(0, 0, "ko")
    _ax.grid(alpha=0.3)
    _ax.set_xlabel("x")
    _fig.tight_layout()

    mo.vstack([flat_name, mo.md(f"Here 0 is {_verdict}."), _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Position, velocity and acceleration
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $t$ | Time in seconds |
    | $s(t)$ | Height in metres at time $t$ |
    | $u$ | Speed of the throw, in metres per second |
    | $g$ | Acceleration due to gravity |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Throw a ball straight up, ignoring air resistance:

    $$s(t) = ut - \frac{1}{2}gt^2$$

    Its **velocity** is $s'(t) = u - gt$, and its **acceleration** is $s''(t) = -g$.  The acceleration never changes, even at the top where the velocity is zero.
    """)
    return


@app.cell
def _(mo):
    throw_speed = mo.ui.slider(
        5, 30, step=1, value=20, label="Throw speed (m/s)", show_value=True
    )
    gravity_name = mo.ui.dropdown(
        options={"Earth": 9.81, "Mars": 3.72, "Moon": 1.62},
        value="Earth",
        label="Gravity",
    )
    return gravity_name, throw_speed


@app.cell
def _(gravity_name, mo, np, plt, throw_speed):
    _u = throw_speed.value
    _g = gravity_name.value
    _ts = np.linspace(0, 2 * _u / _g, 200)

    _fig, _axes = plt.subplots(3, 1, figsize=(8, 6), sharex=True)
    for _ax, _ys, _title, _colour in zip(
        _axes,
        (_u * _ts - 0.5 * _g * _ts**2, _u - _g * _ts, np.full_like(_ts, -_g)),
        ("Height (m)", "Velocity (m/s)", "Acceleration (m/s²)"),
        ("C0", "C1", "C2"),
    ):
        _ax.plot(_ts, _ys, color=_colour, linewidth=2)
        _ax.axvline(_u / _g, color="grey", linestyle=":")
        _ax.set_title(_title)
        _ax.grid(alpha=0.3)
    _axes[2].set_ylim(-12, 0)
    _axes[2].set_xlabel("Time (s)")
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([throw_speed, gravity_name], justify="start", wrap=True),
            mo.md(
                f"Highest point **{_u**2 / (2 * _g):.1f} m**, after "
                f"**{_u / _g:.2f} s**.  Back on the ground after **{2 * _u / _g:.2f} s**."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Patterns in higher derivatives
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $e^x$ | The exponential function, with $e$ about 2.71828 |
    | $\ln x$ | Natural logarithm, the inverse of $e^x$ |
    | $\sin x$, $\cos x$ | Sine and cosine, with $x$ in radians |
    | $n!$ | $n$ factorial: $n(n-1)$ and so on down to 1 |
    | $a$ | A constant |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    | Function | $n$-th derivative |
    |---|---|
    | $e^{ax}$ | $a^n e^{ax}$ |
    | $x^n$ | $n!$, and one more gives $0$ |
    | $\sin x$ | Repeats every four: $\cos x$, $-\sin x$, $-\cos x$, $\sin x$ |

    Choose a function and keep differentiating.  Polynomials die out, sine goes round in a circle and $\ln x$ grows factorially.
    """)
    return


@app.cell
def _(mo):
    pattern_name = mo.ui.dropdown(
        options=["x⁵", "e^(2x)", "sin x", "ln x", "x·e^x"],
        value="x⁵",
        label="Function",
    )
    pattern_order = mo.ui.slider(
        1, 8, step=1, value=1, label="Times differentiated", show_value=True
    )
    return pattern_name, pattern_order


@app.cell
def _(mo, pattern_name, pattern_order, sp):
    _x = sp.Symbol("x")
    _expr = {
        "x⁵": _x**5,
        "e^(2x)": sp.exp(2 * _x),
        "sin x": sp.sin(_x),
        "ln x": sp.log(_x),
        "x·e^x": _x * sp.exp(_x),
    }[pattern_name.value]
    _result = sp.diff(_expr, _x, pattern_order.value)

    mo.vstack(
        [
            mo.hstack([pattern_name, pattern_order], justify="start", wrap=True),
            mo.md(
                f"$$f^{{({pattern_order.value})}}(x) = "
                f"{sp.latex(_result, ln_notation=True)}$$"
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    These patterns are what make the [Taylor series](https://koysor.github.io/maths-python/taylor_series.html) work.

    ## 6. Second derivatives on a computer
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $h$ | A small step along the $x$ axis |
    | $\approx$ | Is approximately equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Compare the change on the right of $x$ with the change on the left:

    $$f''(x) \approx \frac{f(x+h) - 2f(x) + f(x-h)}{h^2}$$

    A smaller step helps at first.  Then rounding error takes over, because we divide a tiny difference by the even tinier $h^2$.  The chart uses $e^x$ at $x = 1$.
    """)
    return


@app.cell
def _(np, plt):
    _hs = np.logspace(-8, 0, 60)
    _estimate = (np.exp(1 + _hs) - 2 * np.e + np.exp(1 - _hs)) / _hs**2

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.loglog(_hs, np.abs(_estimate - np.e))
    _ax.set_xlabel("Step $h$")
    _ax.set_ylabel("Size of error")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()
    _fig
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    A firm's profits are still rising, but by less each year.  What are the signs of the first and second derivatives of profit?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    The first derivative is **positive**, because profit is rising.  The second is **negative**, because the rate of rise is falling.  The curve is concave.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - Differentiating repeatedly gives $f''(x)$, $f'''(x)$ and in general $f^{(n)}(x)$.
    - The sign of $f''(x)$ says which way a curve bends.
    - At a flat point, $f''(x)$ can identify a maximum or minimum, but a zero value settles nothing.
    - Velocity and acceleration are the first and second derivatives of position.
    - On a computer, too small a step makes a second derivative much worse.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
