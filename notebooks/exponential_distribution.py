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
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $X$ | A random variable: here, a waiting time |
    | $X \sim D$ | $X$ is distributed as $D$, that is, it follows distribution $D$ |
    | $\mathrm{Exp}(\lambda)$ | Exponential distribution |
    | $\lambda$ | Rate: average number of events per unit of time (Greek letter lambda) |
    | $f(x)$ | Probability density at $x$: probability is the area under it |
    | $F(x)$ | Cumulative distribution function, the probability that $X$ is at most $x$ |
    | $P(X > x)$ | Probability that $X$ is greater than $x$ |
    | $\le$ | Is less than or equal to (at most) |
    | $\ge$ | Is greater than or equal to (at least) |
    | $e$ | Euler's number, about 2.71828 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    For $X \sim \mathrm{Exp}(\lambda)$ with rate $\lambda > 0$, the density $f$ and cumulative distribution $F$ are

    $$f(x) = \lambda e^{-\lambda x}, \qquad F(x) = P(X \le x) = 1 - e^{-\lambda x}, \qquad x \ge 0.$$

    So the chance of still waiting at time $x$ is $P(X > x) = e^{-\lambda x}$.

    ## 2. Mean, variance and median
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
    | $\ln x$ | Natural logarithm: the power to which $e$ must be raised to give $x$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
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
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $t$ | A length of time |
    | $\mathrm{Po}(\lambda t)$ | Poisson distribution with mean $\lambda t$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    If events arrive at rate $\lambda$, the number in time $t$ is $\mathrm{Po}(\lambda t)$.  Waiting longer than $t$ for the first event means no events in that time:

    $$P(X > t) = P(\text{no events}) = e^{-\lambda t}.$$

    So the gaps between Poisson events are exponential.  Below, event times are scattered at random along a long line, and the gaps between them are measured.
    """)
    return


@app.cell
def _(mo, np, plt, seed_input):
    _rng = np.random.default_rng(int(seed_input.value or 0))
    event_times = np.sort(_rng.uniform(0, 10_000, size=20_000))
    gaps = np.diff(event_times)
    _x = np.linspace(0, 4, 200)

    fig_gaps, ax_gaps = plt.subplots(figsize=(8, 4))
    ax_gaps.hist(gaps, bins=60, range=(0, 4), density=True, label="Simulated gaps")
    ax_gaps.plot(_x, 2 * np.exp(-2 * _x), color="C3", label="Exp(2) density")
    ax_gaps.set_xlabel("Gap between events")
    ax_gaps.legend()
    fig_gaps.tight_layout()

    mo.show_code(mo.vstack([seed_input, fig_gaps]))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. The memoryless property
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $s$ | Time already waited |
    | $P(A \mid B)$ | Probability of $A$ given that $B$ has happened |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    waited_slider = mo.ui.slider(
        0.0, 8.0, step=0.5, value=2.0, label="Time already waited $s$", show_value=True
    )
    waited_slider
    return (waited_slider,)


@app.cell
def _(np, plt, rate_slider, stats, waited_slider):
    _s = waited_slider.value
    _dist = stats.expon(scale=1 / rate_slider.value)
    _x = np.linspace(0, 14, 500)
    _t = np.linspace(0, 6, 300)

    fig_memory, (ax_before, ax_after) = plt.subplots(1, 2, figsize=(8, 3.5))
    ax_before.plot(_x, _dist.pdf(_x))
    ax_before.fill_between(_x, _dist.pdf(_x), where=_x >= _s, alpha=0.4)
    ax_before.set_title(f"From the start: shaded is $X > {_s}$")
    ax_before.set_xlabel("$x$")
    ax_after.plot(
        _t,
        _dist.pdf(_s + _t) / _dist.sf(_s),
        lw=5,
        alpha=0.4,
        label=f"Given a wait of {_s}",
    )
    ax_after.plot(_t, _dist.pdf(_t), "--", color="C3", label="Fresh start")
    ax_after.set_title("Further waiting time $t$")
    ax_after.set_xlabel("$t$")
    ax_after.legend()
    fig_memory.tight_layout()

    fig_memory
    return


@app.cell
def _(mo):
    mo.md(r"""
    $$P(X > s + t \mid X > s) = \frac{e^{-\lambda (s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(X > t).$$

    Having waited $s$ already tells you nothing about how much longer you will wait.  This suits events that strike out of the blue, but not things that wear out: for those, see the Weibull distribution.

    ## 6. Worked example: time to default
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
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    A lifetime is exponential with a mean of 10 years.  Is the chance of lasting more than 10 years above or below one half?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Below: it is $e^{-1}$, about 0.37.  The long right tail puts the mean above the median.
    """)}),
        ]
    )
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
