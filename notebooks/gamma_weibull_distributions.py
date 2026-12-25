import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    from math import gamma
    from scipy import stats

    return gamma, mo, np, plt, stats


@app.cell
def _(mo):
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (seed_input,)


@app.cell
def _(mo):
    mo.md(r"""
    # The Gamma and Weibull Distributions
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $k$ | The shape parameter of a distribution |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Both distributions generalise the exponential by adding a **shape** parameter, and both describe positive quantities such as waiting times and lifetimes.  They do it in different ways:

    - **Gamma:** the time until the $k$-th random event.
    - **Weibull:** the time until failure when the risk of failing changes with age.

    With shape $k = 1$, each of them is exponential.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. The densities
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\theta$ | The scale parameter (Greek letter theta) |
    | $x$ | A value of the random variable |
    | $f(x)$ | Probability density at $x$: probability is the area under it |
    | $F(x)$ | Probability of a value of at most $x$ |
    | $e$ | Euler's number, about 2.71828 |
    | $\Gamma(k)$ | The gamma function, defined below (Greek capital gamma) |
    | $\int_0^\infty$ | Integral: the area under a curve from 0 onwards without end |
    | $n!$ | Factorial: $n \times (n - 1) \times \cdots \times 1$ |
    | $\ldots$ | And so on, following the same pattern |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Both have a shape $k > 0$ and a scale $\theta > 0$, and are defined for $x > 0$.

    $$\text{Gamma:} \quad f(x) = \frac{x^{k - 1} e^{-x/\theta}}{\Gamma(k)\,\theta^k}$$

    $$\text{Weibull:} \quad f(x) = \frac{k}{\theta}\left(\frac{x}{\theta}\right)^{k - 1} e^{-(x/\theta)^k}, \qquad F(x) = 1 - e^{-(x/\theta)^k}$$

    Here $\Gamma(k) = \int_0^\infty t^{k-1}e^{-t}\,dt$ is the **gamma function**, with $\Gamma(k) = (k - 1)!$ for whole numbers $k$.

    | | Mean | Variance |
    |---|---|---|
    | Gamma | $k\theta$ | $k\theta^2$ |
    | Weibull | $\theta\,\Gamma(1 + 1/k)$ | $\theta^2\left[\Gamma(1 + 2/k) - \Gamma(1 + 1/k)^2\right]$ |
    """)
    return


@app.cell
def _(mo):
    shape_slider = mo.ui.slider(
        0.5, 8.0, step=0.1, value=2.0, label="Shape $k$", show_value=True
    )
    scale_slider = mo.ui.slider(
        0.5, 4.0, step=0.1, value=2.0, label=r"Scale $\theta$", show_value=True
    )
    mo.vstack([mo.md("## 2. Exploring the shapes"), shape_slider, scale_slider])
    return scale_slider, shape_slider


@app.cell
def _(gamma, mo, np, plt, scale_slider, shape_slider, stats):
    _k = shape_slider.value
    _theta = scale_slider.value
    _x = np.linspace(0.05, 30, 500)
    _gamma = stats.gamma(a=_k, scale=_theta)
    _weibull = stats.weibull_min(c=_k, scale=_theta)

    fig_shapes, ax_shapes = plt.subplots(figsize=(8, 4))
    ax_shapes.plot(_x, _gamma.pdf(_x), label="Gamma")
    ax_shapes.plot(_x, _weibull.pdf(_x), label="Weibull")
    ax_shapes.set_xlabel("$x$")
    ax_shapes.set_ylabel("$f(x)$")
    ax_shapes.set_title(f"$k$ = {_k:.1f}, $\\theta$ = {_theta:.1f}")
    ax_shapes.grid(True, alpha=0.3)
    ax_shapes.legend()
    fig_shapes.tight_layout()

    mo.vstack(
        [
            fig_shapes,
            mo.md(f"""
    | | Mean | Variance |
    |---|---|---|
    | Gamma | {_k * _theta:.3f} | {_k * _theta**2:.3f} |
    | Weibull | {_theta * gamma(1 + 1 / _k):.3f} | {_theta**2 * (gamma(1 + 2 / _k) - gamma(1 + 1 / _k) ** 2):.3f} |
    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Gamma: waiting for the $k$-th event
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\lambda$ | Rate of events (Greek letter lambda) |
    | $T$ | Time of the 4th call |
    | $P(T > 2)$ | Probability that $T$ is greater than 2 |
    | $\mathrm{Po}(6)$ | Poisson distribution with mean 6 |
    | $\approx$ | Is approximately equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Add $k$ independent exponential waiting times, each with rate $\lambda$, and the total is gamma with shape $k$ and scale $\theta = 1/\lambda$.

    **Worked example.**  Calls arrive at 3 per minute.  Find the probability that the 4th call takes more than 2 minutes.

    The 4th call is later than 2 minutes exactly when at most 3 calls arrive in those 2 minutes.  That count is $\mathrm{Po}(6)$, so

    $$P(T > 2) = e^{-6}\left(1 + 6 + \frac{6^2}{2!} + \frac{6^3}{3!}\right) = 61e^{-6} \approx 0.1512.$$
    """)
    return


@app.cell
def _(mo, np, stats, seed_input):
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _totals = _rng.exponential(1 / 3, size=(200_000, 4)).sum(axis=1)

    mo.show_code(
        mo.vstack(
            [
                seed_input,
                mo.md(f"""
    | Method | $P(T > 2)$ |
    |---|---|
    | Gamma(4, 1/3) | {stats.gamma.sf(2, a=4, scale=1 / 3):.4f} |
    | Poisson(6), at most 3 | {stats.poisson.cdf(3, 6):.4f} |
    | Sum of 4 simulated exponentials | {(_totals > 2).mean():.4f} |
    """),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Weibull: risk that changes with age

    The **hazard rate** is the rate of failure at age $x$ among items that have survived that long:

    $$\frac{f(x)}{P(X > x)} = \frac{k}{\theta}\left(\frac{x}{\theta}\right)^{k - 1}.$$

    - $k < 1$: falling hazard, such as early faults in new electronics.
    - $k = 1$: constant hazard, the exponential.
    - $k > 1$: rising hazard, such as wear and tear.
    """)
    return


@app.cell
def _(mo, np, plt):
    _x = np.linspace(0.1, 3, 200)

    fig_hazard, ax_hazard = plt.subplots(figsize=(8, 4))
    for _k in [0.5, 1, 2, 3]:
        ax_hazard.plot(_x, _k * _x ** (_k - 1), label=f"$k$ = {_k}")
    ax_hazard.set_xlabel(r"Age $x$, with $\theta = 1$")
    ax_hazard.set_ylabel("Hazard rate")
    ax_hazard.set_ylim(0, 8)
    ax_hazard.grid(True, alpha=0.3)
    ax_hazard.legend()
    fig_hazard.tight_layout()

    mo.show_code(fig_hazard)
    return


@app.cell
def _(mo, stats):
    mo.show_code(mo.md(f"""
    **Worked example.**  A part's lifetime in years is Weibull with $k = 2$ and $\\theta = 10$.  The probability that it lasts more than 5 years is $e^{{-(5/10)^2}} = e^{{-0.25}}$ = **{stats.weibull_min.sf(5, c=2, scale=10):.4f}**
    """))
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    A part has a Weibull lifetime with $k = 3$.  Is a 5-year-old part more or less likely than a new one to fail in the next year?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    More likely.  With $k > 1$ the hazard rate rises with age.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - Gamma with shape $k$ and scale $\theta$ has mean $k\theta$, and is a sum of exponentials when $k$ is a whole number.
    - Weibull has the simple survival probability $P(X > x) = e^{-(x/\theta)^k}$.
    - The Weibull shape says whether the hazard falls, stays flat or rises.
    - Both reduce to the exponential when $k = 1$.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
