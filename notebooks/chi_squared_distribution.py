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
    # The Chi-Squared Distribution
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\chi^2$ | Chi-squared (chi is a Greek letter) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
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
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $Z_1, \ldots, Z_k$ | A list of $k$ random variables |
    | $\ldots$ | And so on, following the same pattern |
    | $\cdots$ | And so on, in a sum |
    | $\mathcal{N}(0, 1)$ | Standard Normal distribution: mean 0, variance 1 |
    | $Q \sim \chi^2_k$ | $Q$ is distributed as chi-squared with $k$ degrees of freedom |
    | $\mathbb{E}[Q]$ | Expectation: the long-run average of $Q$ |
    | $\text{Var}(Q)$ | Variance: the average squared distance from the mean |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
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
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | Sample size |
    | $\sigma^2$ | Population variance (Greek letter sigma) |
    | $s^2$ | Sample variance |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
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
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $O_i$, $E_i$ | Observed and expected counts in category $i$ |
    | $\sum_i$ | Add up over every category $i$ |
    | $H_0$, $H_1$ | Null and alternative hypotheses |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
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
    load_slider = mo.ui.slider(
        0.0,
        0.20,
        step=0.01,
        value=0.05,
        label="Extra probability of a six",
        show_value=True,
    )
    rolls_slider = mo.ui.slider(
        steps=[30, 60, 120, 300, 600, 1200, 3000],
        value=60,
        label="Number of rolls",
        show_value=True,
    )
    mo.md(r"""
    ### Can the test catch a loaded die?

    Load the die so that a six comes up more often, with the other five faces sharing the rest equally.  Then change the number of rolls.  The share of repeated experiments that reject $H_0$ is called the **power** of the test.
    """)
    return load_slider, rolls_slider


@app.cell
def _(load_slider, mo, np, rolls_slider, seed_input, stats):
    _six = 1 / 6 + load_slider.value
    _faces = np.append(np.full(5, (1 - _six) / 5), _six)
    _rolls = rolls_slider.value
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _counts = _rng.multinomial(_rolls, _faces, size=2000)
    _statistics = ((_counts - _rolls / 6) ** 2 / (_rolls / 6)).sum(axis=1)
    _power = (_statistics > stats.chi2.ppf(0.95, 5)).mean()
    _p_value = stats.chi2.sf(_statistics[0], 5)
    _verdict = "reject" if _p_value < 0.05 else "do not reject"

    mo.show_code(
        mo.vstack(
            [
                mo.hstack([load_slider, rolls_slider, seed_input], justify="start"),
                mo.md(f"""
    One experiment of {_rolls} rolls, faces 1 to 6: {", ".join(map(str, _counts[0]))}

    Test statistic {_statistics[0]:.2f}, $p$-value {_p_value:.3f}: **{_verdict}** $H_0$.

    Across 2,000 such experiments, $H_0$ is rejected in **{_power:.1%}**.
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

    A die rolled 60 times shows each face exactly 10 times.  Is that evidence against it being fair?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    The test says no: the statistic is 0, the best possible fit.  A fit this perfect is very unusual, though, and a suspicious reader might ask whether the data are genuine.
    """)}),
        ]
    )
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
