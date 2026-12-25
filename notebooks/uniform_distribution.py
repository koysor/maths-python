import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    from scipy import stats

    return mo, np, plt, stats


@app.cell
def _(mo):
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (seed_input,)


@app.cell
def _(mo):
    mo.md(r"""
    # The Continuous Uniform Distribution

    A continuous uniform variable is **equally likely to fall anywhere** in an interval.  It models complete ignorance within known limits, and it is the raw material from which computers make every other random number.

    This notebook covers:

    1. Density and cumulative distribution.
    2. Mean and variance.
    3. An interactive chart of interval probabilities.
    4. A worked example on waiting times.
    5. Inverse transform sampling.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Density and cumulative distribution
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $X$ | A random variable: a number decided by chance |
    | $X \sim D$ | $X$ is distributed as $D$, that is, it follows distribution $D$ |
    | $U[a, b]$ | Uniform distribution on the interval from $a$ to $b$ |
    | $[c, d]$ | All numbers from $c$ to $d$, endpoints included |
    | $f(x)$ | Probability density at $x$: probability is the area under it |
    | $P(X \le x)$ | Probability that $X$ is at most $x$ |
    | $\le$ | Is less than or equal to (at most) |
    | $F(x)$ | Cumulative distribution function, $P(X \le x)$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    For $X \sim U[a, b]$, the probability density function (PDF) $f$ and cumulative distribution function (CDF) $F$ are

    $$f(x) = \frac{1}{b - a}, \qquad F(x) = P(X \le x) = \frac{x - a}{b - a}, \qquad a \le x \le b.$$

    Outside $[a, b]$ the density is zero.  Probability is area, so $P(c \le X \le d) = (d - c)/(b - a)$ for any $[c, d]$ inside $[a, b]$: only the **width** matters.

    ## 2. Mean and variance
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\mathbb{E}[X]$ | Expectation: the long-run average value of $X$ |
    | $\text{Var}(X)$ | Variance of $X$: the average squared distance from the mean |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    $$\mathbb{E}[X] = \frac{a + b}{2}, \qquad \text{Var}(X) = \frac{(b - a)^2}{12}.$$
    """)
    return


@app.cell
def _(mo):
    interval_slider = mo.ui.range_slider(
        0.0,
        10.0,
        step=0.5,
        value=[2.0, 5.0],
        label="Interval $[c, d]$",
        show_value=True,
    )
    mo.vstack([mo.md("## 3. Probability is area, for $U[0, 10]$"), interval_slider])
    return (interval_slider,)


@app.cell
def _(interval_slider, plt):
    _c, _d = interval_slider.value

    fig_area, ax_area = plt.subplots(figsize=(8, 3.5))
    ax_area.plot([0, 0, 10, 10], [0, 0.1, 0.1, 0], color="C0")
    ax_area.fill_between([_c, _d], 0.1, alpha=0.4, color="C0")
    ax_area.set_ylim(0, 0.15)
    ax_area.set_xlabel("$x$")
    ax_area.set_ylabel("$f(x)$")
    ax_area.set_title(f"$P({_c} \\leq X \\leq {_d})$ = {(_d - _c) / 10:.2f}")
    fig_area.tight_layout()

    fig_area
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Worked example: waiting for a bus
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $P(A \mid B)$ | Probability of $A$ given that $B$ has happened |
    | $\approx$ | Is approximately equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Problem.**  The wait $X$, in minutes, is $U[0, 15]$.  You have already waited 4 minutes.  Find the probability of waiting more than 10 minutes in total.

    **Solution.**

    $$P(X > 10 \mid X > 4) = \frac{P(X > 10)}{P(X > 4)} = \frac{5/15}{11/15} = \frac{5}{11} \approx 0.455.$$

    Before you arrived the answer was $1/3$.  Unlike the exponential distribution, the uniform is **not** memoryless.  Given $X > 4$, the total wait is $U[4, 15]$.
    """)
    return


@app.cell
def _(mo, stats):
    _wait = stats.uniform(loc=0, scale=15)

    mo.show_code(mo.md(f"""
    SciPy takes the start `loc` and the *width* `scale`: $P(X > 10 \\mid X > 4)$ = **{_wait.sf(10) / _wait.sf(4):.4f}**
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Inverse transform sampling
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $u$ | A draw from $U[0, 1]$ |
    | $F^{-1}$ | Inverse of $F$: turns a probability back into a value |
    | $\lambda$ | Rate of the exponential distribution (Greek letter lambda) |
    | $e$ | Euler's number, about 2.71828 |
    | $\ln x$ | Natural logarithm: the power to which $e$ must be raised to give $x$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    If $u$ is a draw from $U[0, 1]$ and $F$ is a CDF, then $x = F^{-1}(u)$ is a draw from the distribution with CDF $F$.  For the exponential distribution $F(x) = 1 - e^{-\lambda x}$, so

    $$x = -\frac{\ln(1 - u)}{\lambda}.$$
    """)
    return


@app.cell
def _(mo, np, plt, seed_input):
    _rng = np.random.default_rng(int(seed_input.value or 0))
    uniform_draws = _rng.random(50_000)
    rate = 0.5
    exponential_draws = -np.log(1 - uniform_draws) / rate
    _grid = np.linspace(0, 12, 200)

    fig_transform, (ax_in, ax_out) = plt.subplots(1, 2, figsize=(8, 3.5))
    ax_in.hist(uniform_draws, bins=20, density=True)
    ax_in.set_title("$u$ from $U[0, 1]$")
    ax_out.hist(exponential_draws, bins=60, range=(0, 12), density=True)
    ax_out.plot(_grid, rate * np.exp(-rate * _grid), color="C3")
    ax_out.set_title(r"$x = -\ln(1 - u)/\lambda$, $\lambda = 0.5$")
    fig_transform.tight_layout()

    mo.show_code(mo.vstack([seed_input, fig_transform]))
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    $X \sim U[0, 10]$.  What is $P(X = 5)$?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Zero.  A single point has no width, so there is no area above it.  Only intervals have positive probability.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $X \sim U[a, b]$ has constant density $1/(b - a)$.
    - Probabilities are proportional to interval width.
    - $\mathbb{E}[X] = (a + b)/2$ and $\text{Var}(X) = (b - a)^2/12$.
    - Applying $F^{-1}$ to uniform draws produces draws from other distributions, the basis of Monte Carlo simulation.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
