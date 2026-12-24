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
    mo.md(r"""
    # The Exponential Distribution

    The exponential distribution models **the waiting time until a random event**, when events arrive at a constant average rate: the time to the next phone call, or to a company's default.

    This notebook covers:

    1. Density and cumulative distribution.
    2. Mean, variance and median.
    3. An interactive chart.
    4. The link with the Poisson distribution.
    5. The memoryless property.
    6. A worked example on default risk.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Density and cumulative distribution

    For $X \sim \mathrm{Exp}(\lambda)$ with rate $\lambda > 0$, the density $f$ and cumulative distribution $F$ are

    $$f(x) = \lambda e^{-\lambda x}, \qquad F(x) = P(X \le x) = 1 - e^{-\lambda x}, \qquad x \ge 0.$$

    So the chance of still waiting at time $x$ is $P(X > x) = e^{-\lambda x}$.

    ## 2. Mean, variance and median

    $$\mathbb{E}[X] = \frac{1}{\lambda}, \qquad \text{Var}(X) = \frac{1}{\lambda^2}, \qquad \text{median} = \frac{\ln 2}{\lambda}.$$

    The median is below the mean because the long right tail pulls the mean up.  SciPy and NumPy use the **scale** $1/\lambda$, not the rate.
    """)
    return


@app.cell
def _(mo):
    rate_slider = mo.ui.slider(
        0.1, 3.0, step=0.1, value=0.5, label=r"Rate $\lambda$", show_value=True
    )
    mo.vstack([mo.md("## 3. Exploring the distribution"), rate_slider])
    return (rate_slider,)


@app.cell
def _(np, plt, rate_slider, stats):
    _rate = rate_slider.value
    _x = np.linspace(0, 10, 300)
    _dist = stats.expon(scale=1 / _rate)

    fig_exponential, (ax_pdf, ax_cdf) = plt.subplots(1, 2, figsize=(8, 3.5))
    ax_pdf.plot(_x, _dist.pdf(_x))
    ax_pdf.axvline(1 / _rate, color="C3", linestyle="--", label="Mean")
    ax_pdf.axvline(np.log(2) / _rate, color="C2", linestyle=":", label="Median")
    ax_pdf.set_title("$f(x)$")
    ax_pdf.legend()
    ax_cdf.plot(_x, _dist.cdf(_x))
    ax_cdf.set_title("$F(x) = P(X \\leq x)$")
    for _ax in (ax_pdf, ax_cdf):
        _ax.set_xlabel("$x$")
        _ax.grid(True, alpha=0.3)
    fig_exponential.tight_layout()

    fig_exponential
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. The link with the Poisson distribution

    If events arrive at rate $\lambda$, the number in time $t$ is $\mathrm{Po}(\lambda t)$.  Waiting longer than $t$ for the first event means no events in that time:

    $$P(X > t) = P(\text{no events}) = e^{-\lambda t}.$$

    So the gaps between Poisson events are exponential.  Below, event times are scattered at random along a long line, and the gaps between them are measured.
    """)
    return


@app.cell
def _(mo, np, plt):
    _rng = np.random.default_rng(42)
    event_times = np.sort(_rng.uniform(0, 10_000, size=20_000))
    gaps = np.diff(event_times)
    _x = np.linspace(0, 4, 200)

    fig_gaps, ax_gaps = plt.subplots(figsize=(8, 4))
    ax_gaps.hist(gaps, bins=60, range=(0, 4), density=True, label="Simulated gaps")
    ax_gaps.plot(_x, 2 * np.exp(-2 * _x), color="C3", label="Exp(2) density")
    ax_gaps.set_xlabel("Gap between events")
    ax_gaps.legend()
    fig_gaps.tight_layout()

    mo.show_code(fig_gaps)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. The memoryless property

    $$P(X > s + t \mid X > s) = \frac{e^{-\lambda (s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(X > t).$$

    Having waited $s$ already tells you nothing about how much longer you will wait.  This suits events that strike out of the blue, but not things that wear out: for those, see the Weibull distribution.

    ## 6. Worked example: time to default

    **Problem.**  A firm's time to default, in years, is $\mathrm{Exp}(0.02)$.  Find the probability of default within 5 years.

    **Solution.**  $P(X \le 5) = 1 - e^{-0.02 \times 5} = 1 - e^{-0.1} \approx 0.0952$.

    In credit risk the constant $\lambda$ is called the **hazard rate**.
    """)
    return


@app.cell
def _(mo, stats):
    mo.show_code(mo.md(f"""
    $P(X \\le 5)$ = **{stats.expon.cdf(5, scale=1 / 0.02):.4f}**
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $X \sim \mathrm{Exp}(\lambda)$: $P(X > x) = e^{-\lambda x}$.
    - $\mathbb{E}[X] = 1/\lambda$ and $\text{Var}(X) = 1/\lambda^2$.
    - It gives the gaps between Poisson events.
    - It is memoryless, the continuous counterpart of the geometric distribution.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
