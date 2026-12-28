import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    from math import erf, pi, sqrt

    return erf, mo, np, pi, plt, sqrt


@app.cell
def _(mo):
    mo.md(r"""
    # Integration

    If you know how fast a tank is filling at every moment, how much water is in it?  Integration answers this kind of question: it **adds up a changing quantity**, and on a graph the total is the area under the curve.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    This notebook covers:

    1. Area as a limit of rectangles.
    2. The fundamental theorem of calculus.
    3. Three methods of integration.
    4. Areas below the axis.
    5. Numerical integration.
    6. When the usual method gives nonsense.

    It builds on the [derivatives notebook](https://koysor.github.io/maths-python/derivatives.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Area as a limit of rectangles
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$, $f(x)$ | The input of a function, and its output |
    | $a$, $b$ | The left and right ends of the interval, called the **limits** |
    | $n$ | The number of strips |
    | $h$ | The width of each strip, $(b-a)/n$ |
    | $x_i$ | A point in strip number $i$ |
    | $\sum_{i=1}^{n}$ | Sum: add up the terms for $i = 1, 2$ and so on up to $n$ |
    | $\lim_{n \to \infty}$ | Limit: the value approached as $n$ grows without end |
    | $\to$, $\infty$ | Tends to, and infinity |
    | $\int_a^b f(x)\,dx$ | The **definite integral** of $f$ from $a$ to $b$; $dx$ shows that $x$ is the variable |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Cut the area into thin strips and treat each as a rectangle of height $f(x_i)$.  As the strips get thinner, the total approaches the exact area:

    $$\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,h$$

    The example below is $f(x) = x^2$ from 0 to 1, whose exact area is one third.
    """)
    return


@app.cell
def _(mo):
    strip_count = mo.ui.slider(
        1, 100, value=5, label="Number of strips", show_value=True
    )
    strip_rule = mo.ui.dropdown(
        options=["Left", "Middle", "Right"], value="Left", label="Height taken at"
    )
    return strip_count, strip_rule


@app.cell
def _(mo, np, plt, strip_count, strip_rule):
    _n = strip_count.value
    _h = 1 / _n
    _offset = {"Left": 0.0, "Middle": 0.5, "Right": 1.0}[strip_rule.value]
    _points = (np.arange(_n) + _offset) * _h
    _total = np.sum(_points**2) * _h
    _xs = np.linspace(0, 1, 200)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.bar(
        np.arange(_n) * _h,
        _points**2,
        width=_h,
        align="edge",
        alpha=0.4,
        edgecolor="black",
    )
    _ax.plot(_xs, _xs**2, color="darkorange", linewidth=2)
    _ax.set_xlabel("$x$")
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([strip_count, strip_rule], justify="start", wrap=True),
            _fig,
            mo.md(
                f"Rectangle total **{_total:.5f}**, exact area **0.33333**, error **{_total - 1 / 3:+.5f}**."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. The fundamental theorem of calculus
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $t$ | A stand-in variable inside an integral |
    | $A(x)$ | The area under $f$ from 0 up to $x$ |
    | $A'(x)$ | The derivative of $A$: how fast the area grows |
    | $F(x)$, $F'(x)$ | An **antiderivative**, any function whose derivative is $f$; and that derivative |
    | $\left[F(x)\right]_a^b$ | Shorthand for $F(b) - F(a)$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Let $A(x) = \int_0^x f(t)\,dt$.  Moving $x$ a little to the right adds a thin strip of height $f(x)$, so the area grows at the rate $f(x)$:

    $$A'(x) = f(x)$$

    Integration undoes differentiation.  So to find an area we do not need rectangles, only an antiderivative:

    $$\int_a^b f(x)\,dx = \left[F(x)\right]_a^b = F(b) - F(a)$$

    $$F'(x) = f(x)$$

    For $x^2$, $F(x) = \dfrac{x^3}{3}$, which gives one third from 0 to 1.
    """)
    return


@app.cell
def _(mo):
    area_end = mo.ui.slider(
        0.0, 6.0, step=0.1, value=2.0, label="Right end x", show_value=True
    )
    return (area_end,)


@app.cell
def _(area_end, mo, np, plt):
    _x = area_end.value
    _ts = np.linspace(0, 6, 300)
    _f = 1 + np.sin(_ts)
    _area = _ts + 1 - np.cos(_ts)
    _here = _x + 1 - np.cos(_x)
    _height = 1 + np.sin(_x)

    _fig, (_top, _bottom) = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
    _top.plot(_ts, _f, linewidth=2)
    _top.fill_between(_ts, _f, where=_ts <= _x, alpha=0.3)
    _top.set_title("f(t) = 1 + sin t")
    _bottom.plot(_ts, _area, color="green", linewidth=2)
    _near = np.linspace(_x - 0.7, _x + 0.7, 2)
    _bottom.plot(_near, _here + _height * (_near - _x), "--", color="darkorange")
    _bottom.plot(_x, _here, "ko")
    _bottom.set_title("Area so far, A(x)")
    _bottom.set_xlabel("x")
    _fig.tight_layout()

    mo.vstack(
        [
            area_end,
            _fig,
            mo.md(
                f"Area **{_here:.3f}**.  Gradient of the area curve **{_height:.3f}**, the height of the top curve."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Methods of integration
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\int f(x)\,dx$ | **Indefinite integral**: all the antiderivatives of $f$ |
    | $C$ | Constant of integration: any fixed number |
    | $\ln x$ | Natural logarithm |
    | $\lvert x \rvert$ | Absolute value: the size of $x$, ignoring its sign |
    | $e^x$ | The exponential function |
    | $\sin x$, $\cos x$ | Sine and cosine, in radians |
    | $\neq$ | Is not equal to |
    | $u$, $v$ | New variables or parts chosen to simplify an integral |
    | $du$, $dv$ | The matching small changes in $u$ and $v$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A constant differentiates to zero, so an indefinite integral always carries $+\,C$.

    | $f(x)$ | $\int f(x)\,dx$ |
    |---|---|
    | $x^n$, for $n \neq -1$ | $\frac{x^{n+1}}{n+1} + C$ |
    | $\frac{1}{x}$ | $\ln \lvert x \rvert + C$ |
    | $e^x$ | $e^x + C$ |
    | $\sin x$ | $-\cos x + C$ |
    | $\cos x$ | $\sin x + C$ |

    Try each example yourself before opening it.
    """)
    return


@app.cell
def _(mo):
    mo.accordion(
        {
            "Reading it off the table: the integral of 3x² + 2": mo.md(r"""
    $$\int (3x^2 + 2)\,dx = x^3 + 2x + C$$
    """),
            "Substitution (the chain rule backwards): the integral of 2x cos(x²)": mo.md(
                r"""
    Let $u = x^2$, so $du = 2x\,dx$.  Then

    $$\int 2x \cos(x^2)\,dx = \int \cos u\,du = \sin u + C = \sin(x^2) + C.$$
    """
            ),
            "By parts (the product rule backwards): the integral of x eˣ": mo.md(r"""
    The rule is $\int u\,dv = uv - \int v\,du$.  Take $u = x$ and $dv = e^x\,dx$, so $du = dx$ and $v = e^x$:

    $$\int x e^x\,dx = x e^x - \int e^x\,dx = x e^x - e^x + C.$$
    """),
        }
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Areas below the axis
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\pi$ (pi) | About 3.14159; half a turn in radians |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    An integral counts area below the axis as **negative**.  From 0 to $2\pi$, the two halves of $\sin x$ cancel and the integral is 0, although the area enclosed is 4.
    """)
    return


@app.cell
def _(mo):
    signed_limits = mo.ui.range_slider(
        0.0, 6.3, step=0.1, value=[0.0, 6.3], label="Limits", show_value=True
    )
    return (signed_limits,)


@app.cell
def _(mo, np, plt, signed_limits):
    _a, _b = signed_limits.value
    _xs = np.linspace(_a, _b, 2001)
    _ys = np.sin(_xs)
    _signed = np.cos(_a) - np.cos(_b)
    _total = np.trapezoid(np.abs(_ys), _xs)
    _all = np.linspace(0, 6.3, 300)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.plot(_all, np.sin(_all), color="black")
    _ax.fill_between(_xs, _ys, where=_ys >= 0, alpha=0.4, label="Counts as positive")
    _ax.fill_between(
        _xs,
        _ys,
        where=_ys < 0,
        alpha=0.4,
        color="darkorange",
        label="Counts as negative",
    )
    _ax.axhline(0, color="grey", linewidth=0.8)
    _ax.legend()
    _fig.tight_layout()

    mo.vstack(
        [
            signed_limits,
            _fig,
            mo.md(f"Integral **{_signed:.3f}**.  Total shaded area **{_total:.3f}**."),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Numerical integration
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $y_0, y_1, \ldots, y_n$ | Heights of the curve at equally spaced points |
    | $\ldots$, $\cdots$ | And so on, following the same pattern |
    | $\approx$ | Is approximately equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Some functions, such as $e^{-x^2}$, have no antiderivative that can be written with the usual functions, so we approximate.

    - **Trapezium rule:** join the tops of the strips with straight lines.

    $$\int_a^b f(x)\,dx \approx \frac{h}{2}\left(y_0 + 2y_1 + 2y_2 + \cdots + 2y_{n-1} + y_n\right)$$

    - **Simpson's rule:** fit a parabola to each pair of strips, so $n$ must be even.

    $$\begin{aligned}
    \int_a^b f(x)\,dx \approx \frac{h}{3}\big(&y_0 + 4y_1 + 2y_2 + 4y_3 \\
    &+ \cdots + 4y_{n-1} + y_n\big)
    \end{aligned}$$
    """)
    return


@app.cell
def _(mo):
    rule_strips = mo.ui.slider(
        2, 40, step=2, value=4, label="Number of strips", show_value=True
    )
    return (rule_strips,)


@app.cell
def _(erf, mo, np, pi, plt, rule_strips, sqrt):
    _exact = sqrt(pi) / 2 * erf(1)

    def _estimates(n):
        _y = np.exp(-np.linspace(0, 1, n + 1) ** 2)
        _h = 1 / n
        _trapezium = _h * (_y.sum() - (_y[0] + _y[-1]) / 2)
        _simpson = (
            _h / 3 * (_y[0] + _y[-1] + 4 * _y[1:-1:2].sum() + 2 * _y[2:-1:2].sum())
        )
        return _trapezium, _simpson

    _ns = np.arange(2, 41, 2)
    _errors = np.abs(np.array([_estimates(_k) for _k in _ns]) - _exact)
    _t, _s = _estimates(rule_strips.value)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.semilogy(_ns, _errors[:, 0], "o-", label="Trapezium")
    _ax.semilogy(_ns, _errors[:, 1], "s-", label="Simpson")
    _ax.axvline(rule_strips.value, color="grey", linestyle=":")
    _ax.set_xlabel("Number of strips")
    _ax.set_ylabel("Size of error")
    _ax.legend()
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack(
        [
            rule_strips,
            mo.md(
                f"Area of $e^{{-x^2}}$ from 0 to 1: trapezium **{_t:.7f}**, Simpson **{_s:.7f}**, true value **{_exact:.7f}**."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. When the usual method gives nonsense
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    An antiderivative of $x^{-2}$ is $-x^{-1}$, so it seems that

    $$\int_{-1}^{1} x^{-2}\,dx = \left[-x^{-1}\right]_{-1}^{1} = -2.$$

    But $x^{-2}$ is never negative.  What has gone wrong?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    The function is not defined at 0, which lies inside the interval, so the fundamental theorem does not apply.  The area near 0 is infinite: the integral does not exist.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\varepsilon$ (epsilon) | A small positive number: how close to 0 we stop |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    gap_size = mo.ui.slider(
        steps=[0.001, 0.01, 0.1, 0.5],
        value=0.5,
        label="Stop at distance",
        show_value=True,
    )
    return (gap_size,)


@app.cell
def _(gap_size, mo):
    _e = gap_size.value
    mo.vstack(
        [
            mo.md(r"""
    Stop short of the trouble and integrate from $\varepsilon$ to 1.  The area is $\dfrac{1}{\varepsilon} - 1$, which grows without limit as $\varepsilon$ shrinks.
    """),
            gap_size,
            mo.md(f"With $\\varepsilon = {_e:g}$ the area is **{1 / _e - 1:,.0f}**."),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - A definite integral is the limit of a sum of thin rectangles.
    - The fundamental theorem turns that limit into $F(b) - F(a)$.
    - Substitution reverses the chain rule, and integration by parts reverses the product rule.
    - Area below the axis counts as negative.
    - Numerical rules work when no formula exists.
    - Check that the function is defined everywhere between the limits.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
