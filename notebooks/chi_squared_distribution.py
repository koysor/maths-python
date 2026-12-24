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
    # The Chi-Squared Distribution

    The chi-squared ($\chi^2$) distribution is what you get by **adding up squared standard Normal variables**.  It appears whenever we measure how far data are from what we expected.

    This notebook covers:

    1. Definition, mean and variance.
    2. An interactive chart.
    3. Sample variances.
    4. A goodness-of-fit test.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Definition

    If $Z_1, \ldots, Z_k$ are independent $\mathcal{N}(0, 1)$ variables, then

    $$Q = Z_1^2 + Z_2^2 + \cdots + Z_k^2 \sim \chi^2_k,$$

    with $k$ **degrees of freedom**.  Then $\mathbb{E}[Q] = k$ and $\text{Var}(Q) = 2k$.  It is a gamma distribution with shape $k/2$ and scale 2.
    """)
    return


@app.cell
def _(mo):
    k_slider = mo.ui.slider(
        1, 30, step=1, value=4, label="Degrees of freedom $k$", show_value=True
    )
    mo.vstack([mo.md("## 2. Exploring the distribution"), k_slider])
    return (k_slider,)


@app.cell
def _(k_slider, np, plt, stats):
    _k = k_slider.value
    _rng = np.random.default_rng(42)
    _sums = (_rng.standard_normal((50_000, _k)) ** 2).sum(axis=1)
    _upper = stats.chi2.ppf(0.995, _k)
    _x = np.linspace(0.05, _upper, 400)

    fig_chi, ax_chi = plt.subplots(figsize=(8, 4))
    ax_chi.hist(
        _sums,
        bins=60,
        range=(0, _upper),
        weights=np.full(_sums.size, 60 / (_upper * _sums.size)),
        alpha=0.5,
        label="Simulated sums of squares",
    )
    ax_chi.plot(_x, stats.chi2.pdf(_x, _k), color="C3", label=f"$\\chi^2_{{{_k}}}$")
    ax_chi.set_ylim(0, 0.5)
    ax_chi.set_xlabel("$x$")
    ax_chi.set_ylabel("Density")
    ax_chi.legend()
    fig_chi.tight_layout()

    fig_chi
    return


@app.cell
def _(mo):
    mo.md(r"""
    The distribution is strongly skewed for small $k$ and becomes more symmetric as $k$ grows.

    ## 3. Sample variances

    For a sample of size $n$ from a Normal population with variance $\sigma^2$, the sample variance $s^2$ satisfies

    $$\frac{(n - 1)s^2}{\sigma^2} \sim \chi^2_{n - 1}.$$

    One degree of freedom is lost because the deviations are measured from the sample mean.  This gives a confidence interval for $\sigma^2$.
    """)
    return


@app.cell
def _(mo, stats):
    _n, _s_squared = 20, 4.0
    _low = (_n - 1) * _s_squared / stats.chi2.ppf(0.975, _n - 1)
    _high = (_n - 1) * _s_squared / stats.chi2.ppf(0.025, _n - 1)

    mo.show_code(mo.md(f"""
    With $n = 20$ and $s^2 = 4$, the 95% confidence interval for $\\sigma^2$ is **{_low:.2f} to {_high:.2f}**.
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Goodness-of-fit test: is the die fair?

    A die is rolled 60 times.  Compare the observed counts $O_i$ with the expected counts $E_i = 10$ using

    $$\chi^2 = \sum_{i} \frac{(O_i - E_i)^2}{E_i}.$$

    - $H_0$: the die is fair.  $H_1$: it is not.
    - Under $H_0$ the statistic is approximately $\chi^2_5$: six categories, less one because the counts must total 60.
    - Large values are evidence against $H_0$.  The approximation needs expected counts of about 5 or more.
    """)
    return


@app.cell
def _(mo, np, stats):
    observed = np.array([8, 12, 9, 11, 6, 14])
    expected = np.full(6, 10)
    statistic = ((observed - expected) ** 2 / expected).sum()

    mo.show_code(mo.md(f"""
    | | Value |
    |---|---|
    | Test statistic | {statistic:.2f} |
    | 5% critical value | {stats.chi2.ppf(0.95, 5):.2f} |
    | $p$-value | {stats.chi2.sf(statistic, 5):.3f} |

    The statistic is below the critical value, so we **do not reject** $H_0$: counts this uneven are quite normal for a fair die.
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $\chi^2_k$ is the sum of $k$ squared standard Normals, with mean $k$ and variance $2k$.
    - It describes sample variances from Normal data.
    - The statistic $\sum (O - E)^2/E$ tests whether observed counts fit a model.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
