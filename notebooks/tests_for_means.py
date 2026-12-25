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
    # Tests for Means

    Most everyday tests ask about an average: is it what was claimed, or do two groups differ?

    This notebook covers:

    1. The $z$-test, when the standard deviation is known.
    2. The one-sample $t$-test, and its link to confidence intervals.
    3. Two-sample and paired $t$-tests.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $H_0$, $H_1$ | Null hypothesis (the default) and alternative hypothesis |
    | $\mu$ | True mean (Greek letter mu) |
    | $\mu_0$ | The mean claimed by $H_0$ |
    | $\bar{x}$ | Sample mean: a bar means an average |
    | $\sigma$ | Known standard deviation (Greek letter sigma) |
    | $n$ | Sample size |
    | $\sqrt{n}$ | Square root of $n$ |
    | $z$ | Number of standard errors between $\bar{x}$ and $\mu_0$ |
    | $\ne$ | Is not equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. The $z$-test

    When $\sigma$ is known,

    $$z = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}$$

    is a standard Normal value if $H_0$: $\mu = \mu_0$ is true.

    **Worked example.**  Bottles should hold 500 ml, with $\sigma = 4$ ml.  A sample of 25 has mean 498.4 ml.  Testing $H_1$: $\mu \ne 500$ gives $z = (498.4 - 500)/(4/5) = -2$.
    """)
    return


@app.cell
def _(mo, stats):
    mo.show_code(
        mo.md(
            f"Two-tailed $p$-value: **{2 * stats.norm.sf(2):.4f}**, "
            "so we reject $H_0$ at the 5% level."
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $s$ | Sample standard deviation |
    | $t$ | The test statistic |
    | $t_{n-1}$ | Student's $t$-distribution with $n - 1$ degrees of freedom |
    | $t^{*}$ | Critical value of that distribution |
    | $\pm$ | Plus or minus: gives both ends of an interval |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. The one-sample $t$-test

    Usually $\sigma$ is unknown, so we use $s$ and compare

    $$t = \frac{\bar{x} - \mu_0}{s / \sqrt{n}}$$

    with $t_{n-1}$.

    The same information gives a 95% **confidence interval**, $\bar{x} \pm t^{*} s/\sqrt{n}$.  A two-tailed test at 5% rejects $\mu_0$ exactly when $\mu_0$ lies outside it.  Move $\mu_0$ and watch both.
    """)
    return


@app.cell
def _(mo):
    claim_slider = mo.ui.slider(
        4.7, 5.4, step=0.01, value=5.0, label="Claimed mean (kg)", show_value=True
    )
    return (claim_slider,)


@app.cell
def _(claim_slider, mo, np, stats):
    weights = np.array([5.1, 4.9, 5.3, 5.0, 4.8, 5.2, 5.4, 4.7, 5.1, 5.0])
    _result = stats.ttest_1samp(weights, claim_slider.value)
    _interval = _result.confidence_interval(0.95)
    _verdict = "reject" if _result.pvalue <= 0.05 else "do not reject"

    mo.show_code(
        mo.vstack(
            [
                claim_slider,
                mo.md(f"""
    Ten bags: {", ".join(map(str, weights))}

    $t$ = **{_result.statistic:.3f}**, $p$-value **{_result.pvalue:.4f}**: **{_verdict}** $H_0$.

    95% confidence interval: **{_interval.low:.3f} to {_interval.high:.3f}** kg
    """),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $d_i$ | Difference "after minus before" for person $i$ |
    | $\bar{d}$, $s_d$ | Mean and standard deviation of those differences |
    | $\mu_1$, $\mu_2$ | True means of the two groups |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Two samples: paired or not?

    - **Two-sample $t$-test:** two separate, independent groups; $H_0$: $\mu_1 = \mu_2$.  Welch's version does not assume equal variances.
    - **Paired $t$-test:** the same subjects measured twice.  It is a one-sample test on the differences $d_i$:

    $$t = \frac{\bar{d}}{s_d / \sqrt{n}}.$$

    Below, blood pressure is measured before and after a treatment.  The same numbers are analysed both ways.  Increase the spread between people and see which test still detects the change.
    """)
    return


@app.cell
def _(mo):
    change_slider = mo.ui.slider(
        -10, 0, step=1, value=-4, label="True average change", show_value=True
    )
    spread_slider = mo.ui.slider(
        0, 25, step=1, value=12, label="Spread between people", show_value=True
    )
    people_slider = mo.ui.slider(
        5, 100, step=1, value=15, label="Number of people", show_value=True
    )
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return change_slider, people_slider, seed_input, spread_slider


@app.cell
def _(change_slider, mo, np, people_slider, plt, seed_input, spread_slider, stats):
    _n = people_slider.value
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _person = _rng.normal(130, spread_slider.value, _n)
    before = _person + _rng.normal(0, 3, _n)
    after = _person + change_slider.value + _rng.normal(0, 3, _n)
    _paired = stats.ttest_rel(after, before)
    _unpaired = stats.ttest_ind(after, before, equal_var=False)

    fig_pairs, ax_pairs = plt.subplots(figsize=(8, 4))
    ax_pairs.plot([0, 1], [before, after], color="grey", alpha=0.5, marker="o")
    ax_pairs.set_xticks([0, 1], ["Before", "After"])
    ax_pairs.set_ylabel("Blood pressure")
    fig_pairs.tight_layout()

    mo.show_code(
        mo.vstack(
            [
                mo.hstack([change_slider, spread_slider], justify="start"),
                mo.hstack([people_slider, seed_input], justify="start"),
                fig_pairs,
                mo.md(f"""
    | Test | $t$ | $p$-value |
    |---|---|---|
    | Paired | {_paired.statistic:.2f} | {_paired.pvalue:.4f} |
    | Two-sample (wrong here) | {_unpaired.statistic:.2f} | {_unpaired.pvalue:.4f} |
    """),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    Pairing removes the differences **between** people, leaving only the change **within** each.  The two-sample test is wrong here because the two sets of readings are not independent.
    """).callout(kind="warn")
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    A 95% confidence interval for a difference in means runs from $-0.2$ to 3.1.  Will a two-tailed test of no difference reject at 5%?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    No.  Zero lies inside the interval.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - Use $z$ when $\sigma$ is known and $t$ when it is estimated.
    - A two-tailed test and a confidence interval give the same verdict.
    - Use a paired test for repeated measurements on the same subjects.
    - These tests assume roughly Normal data or a large sample.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
