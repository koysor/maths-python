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
    # The Definite Integral

    How far has a car travelled if its speed keeps changing?  Add up speed multiplied by time over many tiny intervals.  The definite integral is what that sum settles down to, and on a graph it is an area.

    This notebook covers:

    1. The integral as a limit of sums.
    2. The fundamental theorem of calculus.
    3. Properties, including areas below the axis.
    4. The average value of a function.
    5. Integrals that stretch to infinity.
    6. Estimating an integral with random numbers.

    Finding antiderivatives is covered in the [indefinite integral notebook](https://koysor.github.io/maths-python/indefinite_integral.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. A limit of sums
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$, $f(x)$ | The input of a function, and its output |
    | $a$, $b$ | The ends of the interval, called the **limits** of integration |
    | $n$ | The number of strips |
    | $h$ | The width of each strip, $(b-a)/n$ |
    | $x_i$ | A point in strip number $i$ |
    | $\sum_{i=1}^{n}$ | Add up the terms for $i = 1, 2$ and so on up to $n$ |
    | $\lim_{n \to \infty}$ | The value approached as $n$ grows without bound ($\infty$ is infinity, $\to$ means tends to) |
    | $\int_a^b f(x)\,dx$ | **Definite integral** of $f$ from $a$ to $b$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Each strip is a thin rectangle of height $f(x_i)$ and width $h$:

    $$\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i)\,h$$

    A definite integral is a **number**, not a function.  Below the axis the heights are negative, so those strips subtract.
    """)
    return


@app.cell
def _(mo):
    curve_limits = mo.ui.range_slider(
        -3.0, 3.0, step=0.25, value=[0.0, 2.0], label="Limits", show_value=True
    )
    curve_strips = mo.ui.slider(
        2, 100, step=2, value=10, label="Strips", show_value=True
    )
    return curve_limits, curve_strips


@app.cell
def _(curve_limits, curve_strips, mo, np, plt):
    _a, _b = curve_limits.value
    _n = curve_strips.value
    _h = (_b - _a) / _n
    _mid = _a + (np.arange(_n) + 0.5) * _h
    _sum = float(np.sum((_mid**2 - 1) * _h))
    _exact = (_b**3 - _a**3) / 3 - (_b - _a)
    _xs = np.linspace(-3, 3, 400)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.bar(
        _mid,
        _mid**2 - 1,
        width=_h,
        color=np.where(_mid**2 - 1 >= 0, "C0", "C3"),
        alpha=0.4,
        edgecolor="grey",
    )
    _ax.plot(_xs, _xs**2 - 1, "k")
    _ax.axhline(0, color="grey", linewidth=0.8)
    _ax.set_xlabel("x")
    _ax.set_title("f(x) = x² − 1, blue strips add and red strips subtract")
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([curve_limits, curve_strips], justify="start", wrap=True),
            mo.md(
                f"Sum of strips **{_sum:.5f}**, exact integral **{_exact:.5f}**, "
                f"error **{_sum - _exact:+.5f}**."
            ),
            _fig,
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
    | $F(x)$ | An **antiderivative** of $f$: its derivative is $f$ |
    | $\left[F(x)\right]_a^b$ | Shorthand for $F(b) - F(a)$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    We do not need the limit of a sum if we can find an antiderivative:

    $$\int_a^b f(x)\,dx = \left[F(x)\right]_a^b$$

    For the curve above, $F(x) = \frac{x^3}{3} - x$.  From 0 to 2:

    $$\int_0^2 (x^2 - 1)\,dx = \frac{8}{3} - 2 = \frac{2}{3}$$

    There is no constant of integration, because it would cancel in $F(b) - F(a)$.

    ## 3. Properties
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $c$ | A third point used to split the interval |
    | $\lvert f(x) \rvert$ | Absolute value: the size of $f(x)$, ignoring its sign |
    | $g(x)$, $k$ | A second function, and a constant |
    | $\sin x$ | Sine, with $x$ in radians |
    | $\pi$ (pi) | About 3.14159 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    | Property | Formula |
    |---|---|
    | No width | $\int_a^a f\,dx = 0$ |
    | Reversing the limits | $\int_b^a f\,dx = -\int_a^b f\,dx$ |
    | Splitting | $\int_a^c f\,dx + \int_c^b f\,dx = \int_a^b f\,dx$ |
    | Constants | $\int_a^b kf\,dx = k\int_a^b f\,dx$ |
    | Sums | $\int_a^b (f+g)\,dx = \int_a^b f\,dx + \int_a^b g\,dx$ |

    The **total area** between a curve and the axis is $\int_a^b \lvert f(x) \rvert\,dx$, which is not the same as the integral.  Move the right-hand end along $\sin x$:
    """)
    return


@app.cell
def _(mo, np):
    sine_end = mo.ui.slider(
        0.0,
        float(2 * np.pi),
        step=float(np.pi / 12),
        value=float(2 * np.pi),
        label="Right end b",
    )
    return (sine_end,)


@app.cell
def _(mo, np, plt, sine_end):
    _b = sine_end.value
    _xs = np.linspace(0, 2 * np.pi, 400)
    _inside = np.linspace(0, _b, 400)
    _signed = 1 - np.cos(_b)
    _total = _signed if _b <= np.pi else 3 + np.cos(_b)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.plot(_xs, np.sin(_xs), "k")
    _ax.fill_between(
        _inside, np.sin(_inside), where=np.sin(_inside) >= 0, color="C0", alpha=0.4
    )
    _ax.fill_between(
        _inside, np.sin(_inside), where=np.sin(_inside) < 0, color="C3", alpha=0.4
    )
    _ax.axhline(0, color="grey", linewidth=0.8)
    _ax.set_xlabel("x")
    _fig.tight_layout()

    mo.vstack(
        [
            sine_end,
            mo.md(
                f"$b = {_b:.3f}$.  Integral **{abs(_signed):.3f}**, "
                f"total shaded area **{_total:.3f}**."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. The average value
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\bar{f}$ | The average value of $f$ between $a$ and $b$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Spread the area evenly across the interval and you get a rectangle.  Its height is the average:

    $$\bar{f} = \frac{1}{b-a}\int_a^b f(x)\,dx$$

    The example is a temperature, in degrees, over part of a day.
    """)
    return


@app.cell
def _(mo):
    day_hours = mo.ui.range_slider(
        0, 24, step=1, value=[6, 18], label="Hours", show_value=True
    )
    return (day_hours,)


@app.cell
def _(day_hours, mo, np, plt):
    _a, _b = day_hours.value
    _b = max(_b, _a + 1)
    _a = min(_a, 23)
    _b = min(_b, 24)
    _ts = np.linspace(0, 24, 400)
    _temp = 12 + 6 * np.sin((_ts - 9) * np.pi / 12)
    _area = 12 * (_b - _a) - (72 / np.pi) * (
        np.cos((_b - 9) * np.pi / 12) - np.cos((_a - 9) * np.pi / 12)
    )
    _average = _area / (_b - _a)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.plot(_ts, _temp, "k")
    _ax.fill_between(_ts, _temp, where=(_ts >= _a) & (_ts <= _b), alpha=0.25)
    _ax.hlines(_average, _a, _b, color="darkorange", linewidth=2)
    _ax.set_ylim(0, 20)
    _ax.set_xlabel("Hour")
    _ax.set_ylabel("Degrees")
    _fig.tight_layout()

    mo.vstack(
        [
            day_hours,
            mo.md(
                f"From hour {_a} to hour {_b} the average is **{_average:.2f}** degrees."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Stretching to infinity
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $T$ | A large right-hand limit that we let grow |
    | $p$ | The power in $1/x^p$ |
    | $\ln T$ | Natural logarithm of $T$ |
    | $\le$ | Is less than or equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    An integral with an infinite limit means a limit of ordinary ones:

    $$\int_1^\infty \frac{1}{x^p}\,dx = \lim_{T \to \infty} \int_1^T \frac{1}{x^p}\,dx$$

    It settles at $\frac{1}{p-1}$ when $p > 1$.  When $p \le 1$ it grows for ever: at $p = 1$ the area up to $T$ is $\ln T$.
    """)
    return


@app.cell
def _(mo):
    tail_power = mo.ui.slider(
        0.5, 3.0, step=0.1, value=2.0, label="Power p", show_value=True
    )
    return (tail_power,)


@app.cell
def _(mo, np, plt, tail_power):
    _p = tail_power.value
    _ends = np.logspace(0, 6, 200)
    if np.isclose(_p, 1):
        _areas = np.log(_ends)
    else:
        _areas = (1 - _ends ** (1 - _p)) / (_p - 1)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.semilogx(_ends, _areas, linewidth=2)
    if _p > 1:
        _ax.axhline(1 / (_p - 1), color="grey", linestyle="--")
    _ax.set_xlabel("Right-hand limit T")
    _ax.set_ylabel("Area from 1 to T")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    _message = (
        f"The area approaches **{1 / (_p - 1):.3f}**."
        if _p > 1
        else "The area grows **without limit**."
    )
    mo.vstack([tail_power, mo.md(_message), _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. Integrating with random numbers
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $U_i$ | Random number number $i$, equally likely to be anywhere from 0 to 1 |
    | $N$ | How many random numbers we use |
    | $\approx$ | Is approximately equal to |
    | $e^x$ | The exponential function, with $e$ about 2.71828 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Over an interval of width 1, the integral **is** the average value.  So average the function at random points.  This is **Monte Carlo** integration:

    $$\int_0^1 e^{-x^2}\,dx \approx \frac{1}{N}\sum_{i=1}^{N} e^{-U_i^2}$$

    Change the seed to draw different points.  It takes about 100 times as many points to gain one more correct decimal place.
    """)
    return


@app.cell
def _(mo):
    point_count = mo.ui.slider(
        steps=[10, 100, 1000, 10000, 100000],
        value=100,
        label="Points N",
        show_value=True,
    )
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return point_count, seed_input


@app.cell
def _(mo, np, point_count, seed_input):
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _estimate = float(np.mean(np.exp(-(_rng.random(point_count.value) ** 2))))

    mo.vstack(
        [
            mo.hstack([point_count, seed_input], justify="start", wrap=True),
            mo.md(
                f"Estimate **{_estimate:.5f}**, true value **0.74682**, "
                f"error **{_estimate - 0.7468241:+.5f}**."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    What is $\int_{-5}^{5} x^3\,dx$?  Try to answer without finding an antiderivative.
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    **Zero.**  $(-x)^3 = -x^3$, so the area below the axis on the left exactly cancels the area above on the right.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - A definite integral is the limit of a sum, and it is a number.
    - The fundamental theorem evaluates it as $F(b) - F(a)$.
    - Area below the axis counts as negative.
    - Dividing by the width gives the average value.
    - An integral to infinity may settle at a number or grow for ever.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
