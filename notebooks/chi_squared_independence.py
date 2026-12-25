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
    # Chi-Squared Test of Independence

    Does the default rate of a loan depend on its credit grade?  This test asks whether two ways of classifying the same items are related.

    For testing whether counts fit a stated model, see the [chi-squared distribution notebook](https://koysor.github.io/maths-python/chi_squared_distribution.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $H_0$, $H_1$ | Null hypothesis (the default) and alternative hypothesis |
    | $O_{ij}$ | Observed count in row $i$, column $j$ |
    | $E_{ij}$ | Count expected there if $H_0$ is true |
    | $R_i$, $C_j$ | Total of row $i$ and of column $j$ |
    | $N$ | Total of the whole table |
    | $\chi^2$ | Chi-squared, the test statistic (chi is a Greek letter) |
    | $\sum_{i,j}$ | Add up over every cell of the table |
    | $r$, $c$ | Numbers of rows and of columns |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. The idea

    - $H_0$: grade and default are independent.
    - $H_1$: they are associated.

    If they are independent, each cell should hold its share of both totals:

    $$E_{ij} = \frac{R_i C_j}{N}.$$

    The statistic measures the total mismatch:

    $$\chi^2 = \sum_{i,j} \frac{(O_{ij} - E_{ij})^2}{E_{ij}},$$

    compared with a chi-squared distribution with $(r - 1)(c - 1)$ degrees of freedom.

    ## 2. Edit the table

    Change any count, or multiply the whole table to see the effect of sample size while the proportions stay the same.
    """)
    return


@app.cell
def _(mo):
    counts_input = mo.ui.array(
        [
            mo.ui.number(start=1, stop=10000, step=1, value=_value)
            for _value in [10, 20, 30, 190, 180, 170]
        ]
    )
    scale_slider = mo.ui.slider(
        steps=[0.25, 0.5, 1, 2, 5, 10],
        value=1,
        label="Multiply every count by",
        show_value=True,
    )
    return counts_input, scale_slider


@app.cell
def _(counts_input, mo, np, scale_slider, stats):
    observed = (
        np.array([_v or 1 for _v in counts_input.value]).reshape(2, 3)
        * scale_slider.value
    )
    result = stats.chi2_contingency(observed, correction=False)
    cramers_v = np.sqrt(result.statistic / observed.sum())
    _verdict = "reject" if result.pvalue <= 0.05 else "do not reject"

    _grid = mo.vstack(
        [
            mo.md("Counts for grades A, B and C: defaulted on top, repaid below."),
            mo.hstack([counts_input[_i] for _i in range(3)], justify="start"),
            mo.hstack([counts_input[_i] for _i in range(3, 6)], justify="start"),
            scale_slider,
        ]
    )
    _expected = "\n".join(
        f"| {_name} | " + " | ".join(f"{_e:.1f}" for _e in _row) + " |"
        for _name, _row in zip(["Defaulted", "Repaid"], result.expected_freq)
    )
    _warning = (
        "\n\n**Warning:** an expected count is below 5, so the test is unreliable."
        if result.expected_freq.min() < 5
        else ""
    )

    mo.show_code(
        mo.vstack(
            [
                _grid,
                mo.md(
                    "**Expected counts**\n\n| | A | B | C |\n|---|---|---|---|\n"
                    + _expected
                    + f"\n\n$\\chi^2$ = **{result.statistic:.2f}** with "
                    f"{result.dof} degrees of freedom, $p$-value "
                    f"**{result.pvalue:.4f}**: **{_verdict}** $H_0$." + _warning
                ),
            ]
        )
    )
    return cramers_v, observed, result


@app.cell
def _(np, observed, plt, result):
    _rates = observed[0] / observed.sum(axis=0)
    _overall = observed[0].sum() / observed.sum()

    fig_rates, ax_rates = plt.subplots(figsize=(8, 3.5))
    ax_rates.bar(["A", "B", "C"], _rates)
    ax_rates.axhline(_overall, color="C3", linestyle="--", label="Overall rate")
    ax_rates.set_ylabel("Default rate")
    ax_rates.set_ylim(0, max(np.max(_rates) * 1.2, 0.05))
    ax_rates.set_title(f"p-value {result.pvalue:.4f}")
    ax_rates.legend()
    fig_rates.tight_layout()

    fig_rates
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $V$ | Cramér's $V$, a measure of the strength of association from 0 to 1 |
    | $\sqrt{x}$ | Square root of $x$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Significant is not the same as strong

    For a table with two rows,

    $$V = \sqrt{\frac{\chi^2}{N}}.$$

    Multiplying the table makes the $p$-value smaller, but leaves $V$ unchanged.
    """)
    return


@app.cell
def _(cramers_v, mo):
    mo.show_code(mo.md(f"Cramér's $V$ for your table: **{cramers_v:.3f}**"))
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    The test rejects independence between owning a dog and being healthy.  Does owning a dog make people healthier?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Not necessarily.  The test shows association only.  Healthier people may be more likely to get a dog, or something else may drive both.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $E_{ij} = R_i C_j / N$ is what independence predicts.
    - A table with $r$ rows and $c$ columns has $(r-1)(c-1)$ degrees of freedom.
    - Expected counts should be at least about 5.
    - Report the strength of an association as well as its $p$-value.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
