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
    # Student's $t$-Distribution
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $t$ | The name of the distribution in this notebook |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    When you estimate a mean from a small sample and **do not know the true standard deviation**, you have to estimate that too.  The extra uncertainty is described by Student's $t$-distribution: like a standard Normal, but with fatter tails.

    This notebook covers:

    1. Where the distribution comes from.
    2. How it approaches the Normal.
    3. A confidence interval for a mean.
    4. What goes wrong if you use the Normal instead.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Definition
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $Z \sim D$ | $Z$ is distributed as $D$, that is, it follows distribution $D$ |
    | $\mathcal{N}(0, 1)$ | Standard Normal distribution: mean 0, variance 1 |
    | $\chi^2_\nu$ | Chi-squared distribution (Greek letter chi) |
    | $\nu$ | Degrees of freedom (Greek letter nu) |
    | $\sqrt{x}$ | Square root of $x$ |
    | $t_\nu$ | Student's $t$-distribution with $\nu$ degrees of freedom |
    | $n$ | Sample size |
    | $\mu$ | Population mean (Greek letter mu) |
    | $\bar{X}$ | Sample mean: a bar means an average |
    | $s$ | Sample standard deviation |
    | $\sigma$ | True standard deviation (Greek letter sigma) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Let $Z \sim \mathcal{N}(0, 1)$ and $V \sim \chi^2_\nu$ be independent.  Then

    $$T = \frac{Z}{\sqrt{V/\nu}} \sim t_\nu,$$

    where $\nu$ is the number of **degrees of freedom**.  Its mean is 0 for $\nu > 1$ and its variance is $\nu/(\nu - 2)$ for $\nu > 2$.

    For a sample of size $n$ from a Normal population with mean $\mu$,

    $$\frac{\bar{X} - \mu}{s/\sqrt{n}} \sim t_{n - 1},$$

    where $\bar{X}$ is the sample mean and $s$ the sample standard deviation.
    """)
    return


@app.cell
def _(mo):
    df_slider = mo.ui.slider(
        1, 50, step=1, value=3, label=r"Degrees of freedom $\nu$", show_value=True
    )
    mo.vstack(
        [
            mo.md("## 2. Compared with the Normal"),
            mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $P(\lvert X \rvert > 3)$ | Probability that $X$ is more than 3 from zero; $\lvert X \rvert$ is the size of $X$ ignoring its sign |
    """).callout(kind="info"),
            df_slider,
        ]
    )
    return (df_slider,)


@app.cell
def _(df_slider, mo, np, plt, stats):
    _nu = df_slider.value
    _x = np.linspace(-5, 5, 400)

    fig_t, ax_t = plt.subplots(figsize=(8, 4))
    ax_t.plot(_x, stats.t.pdf(_x, _nu), label=f"$t_{{{_nu}}}$")
    ax_t.plot(_x, stats.norm.pdf(_x), "--", label="Standard Normal")
    ax_t.set_xlabel("$x$")
    ax_t.set_ylabel("Density")
    ax_t.grid(True, alpha=0.3)
    ax_t.legend()
    fig_t.tight_layout()

    mo.vstack(
        [
            fig_t,
            mo.md(f"""
    | | $t_{{{_nu}}}$ | Normal |
    |---|---|---|
    | 97.5% quantile | {stats.t.ppf(0.975, _nu):.3f} | {stats.norm.ppf(0.975):.3f} |
    | $P(\\lvert X \\rvert > 3)$ | {2 * stats.t.sf(3, _nu):.4f} | {2 * stats.norm.sf(3):.4f} |
    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    With few degrees of freedom, extreme values are far more likely than under the Normal.  This is why $t$-distributions are also used to model financial returns.  As $\nu$ grows, $t_\nu$ approaches $\mathcal{N}(0, 1)$.

    ## 3. Worked example: a confidence interval
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\bar{x}$ | Mean of the observed sample |
    | $\pm$ | Plus or minus: gives both ends of an interval |
    | $t^{*}$ | The critical value taken from the $t$-distribution |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Ten bags are weighed, in kilograms.  A 95% confidence interval for the mean weight is

    $$\bar{x} \pm t^{*} \frac{s}{\sqrt{n}},$$

    where $t^{*}$ is the 97.5% quantile of $t_{n-1}$.
    """)
    return


@app.cell
def _(mo, np, stats):
    weights = np.array([5.1, 4.9, 5.3, 5.0, 4.8, 5.2, 5.4, 4.7, 5.1, 5.0])
    _mean = weights.mean()
    _s = weights.std(ddof=1)  # divide by n - 1
    _t_star = stats.t.ppf(0.975, weights.size - 1)
    _half = _t_star * _s / np.sqrt(weights.size)

    mo.show_code(mo.md(f"""
    $\\bar{{x}}$ = {_mean:.3f}, $s$ = {_s:.3f}, $t^{{*}}$ = {_t_star:.3f}

    95% confidence interval: **{_mean - _half:.3f} to {_mean + _half:.3f}** kg
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Why the Normal is not good enough

    Below, 50,000 samples of size $n$ are drawn from a Normal population, and a "95%" interval is built from each, once with $t^{*}$ and once with the Normal value 1.96.  Increase $n$ to see the gap close.
    """)
    return


@app.cell
def _(mo):
    coverage_n_slider = mo.ui.slider(
        2, 50, step=1, value=5, label="Sample size $n$", show_value=True
    )
    return (coverage_n_slider,)


@app.cell
def _(coverage_n_slider, mo, np, seed_input, stats):
    _n = coverage_n_slider.value
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _samples = _rng.standard_normal((50_000, _n))
    _ratio = np.abs(_samples.mean(axis=1)) / (
        _samples.std(axis=1, ddof=1) / np.sqrt(_n)
    )
    _t_star = stats.t.ppf(0.975, _n - 1)

    mo.show_code(
        mo.vstack(
            [
                mo.hstack([coverage_n_slider, seed_input], justify="start"),
                mo.md(f"""
    | Critical value | Intervals containing the true mean |
    |---|---|
    | $t_{{{_n - 1}}}$: {_t_star:.3f} | {(_ratio <= _t_star).mean():.1%} |
    | Normal: 1.960 | {(_ratio <= 1.96).mean():.1%} |
    """),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    Two samples have the same $s$, one with $n = 5$ and one with $n = 50$.  Why is the smaller sample's confidence interval wider?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    For two reasons: $s/\sqrt{n}$ is larger, and $t^{*}$ is larger too.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - Use $t_{n-1}$ for a mean when $\sigma$ is estimated from the sample.
    - It has fatter tails than the Normal, especially for small $\nu$.
    - Using 1.96 with a small sample gives intervals that are too narrow.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
