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
    # Multiple Testing

    Test enough ideas and some will look good by luck.  This is a serious trap when backtesting trading strategies.

    This notebook covers:

    1. How false positives accumulate.
    2. A search through strategies, and the Bonferroni correction.
    3. Peeking at results until they look significant.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $H_0$ | Null hypothesis: here, "this strategy has no edge" |
    | $\alpha$ | Significance level (Greek letter alpha) |
    | $m$ | Number of tests carried out |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. False positives add up

    One test at level $\alpha$ wrongly rejects a true $H_0$ with probability $\alpha$.  With $m$ independent tests of true null hypotheses:

    - the expected number of false positives is $m\alpha$,
    - the chance of at least one is $1 - (1 - \alpha)^m$, the **family-wise error rate**.

    At $\alpha = 0.05$ and $m = 100$ that chance is over 99%.

    The **Bonferroni correction** tests each at level $\alpha / m$, which keeps the family-wise error rate at or below $\alpha$.

    ## 2. Searching for a winning strategy

    Each strategy below is a year of 252 random daily returns with a standard deviation of 1%.  Most have a true average of zero.  You may give some a real edge of 0.15% a day.  Each is tested for a positive mean.
    """)
    return


@app.cell
def _(mo):
    strategies_slider = mo.ui.slider(
        steps=[1, 10, 20, 50, 100, 200, 500, 1000],
        value=100,
        label="Strategies tested",
        show_value=True,
    )
    edge_slider = mo.ui.slider(
        0, 20, step=1, value=0, label="Of which have a real edge", show_value=True
    )
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return edge_slider, seed_input, strategies_slider


@app.cell
def _(edge_slider, mo, np, plt, seed_input, stats, strategies_slider):
    _m = strategies_slider.value
    _real = min(edge_slider.value, _m)
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _means = np.where(np.arange(_m) < _real, 0.15, 0.0)[:, None]
    _past = _rng.normal(_means, 1.0, size=(_m, 252))
    _future = _rng.normal(_means, 1.0, size=(_m, 252))
    _p_values = stats.ttest_1samp(_past, 0, axis=1, alternative="greater").pvalue
    _best = int(np.argmin(_p_values))
    _genuine = np.arange(_m) < _real
    _plain = _p_values <= 0.05
    _strict = _p_values <= 0.05 / _m

    # Yearly totals (%) of the winner in 1,000 searches where nothing has an edge
    _winners = _rng.normal(0, np.sqrt(252), size=(1000, _m)).max(axis=1)
    _next_year = _rng.normal(0, np.sqrt(252), size=1000)

    fig_best, ax_best = plt.subplots(figsize=(8, 3.5))
    ax_best.plot(np.cumsum(np.concatenate([_past[_best], _future[_best]])))
    ax_best.axvline(252, color="C3", linestyle="--", label="Selected here")
    ax_best.set_xlabel("Trading day")
    ax_best.set_ylabel("Cumulative return (%)")
    ax_best.set_title(
        "The best strategy, then its following year: "
        + ("it has a real edge" if _genuine[_best] else "it has no edge")
    )
    ax_best.legend()
    fig_best.tight_layout()

    mo.show_code(
        mo.vstack(
            [
                mo.hstack(
                    [strategies_slider, edge_slider, seed_input], justify="start"
                ),
                mo.md(f"""
    | Threshold | "Significant" with no edge | Real edges found |
    |---|---|---|
    | 0.05 | {(_plain & ~_genuine).sum()} of {_m - _real} | {(_plain & _genuine).sum()} of {_real} |
    | Bonferroni, {0.05 / _m:.5f} | {(_strict & ~_genuine).sum()} of {_m - _real} | {(_strict & _genuine).sum()} of {_real} |

    Smallest $p$-value: **{_p_values[_best]:.5f}**

    Over 1,000 repeat searches with no real edge anywhere, the winner returned **{_winners.mean():.1f}%** on average in the year it was picked, and **{_next_year.mean():.1f}%** the year after.  The single path below can go either way by chance.
    """),
                fig_best,
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    A strategy chosen because it did best has a flattering past.  Test it on **new** data.  Bonferroni removes almost all false positives, but also misses more real edges.
    """).callout(kind="warn")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Peeking until it works

    Multiple testing also happens with a single idea: test the data every so often and stop as soon as $p$ is at most 0.05.  Below there is **no effect at all**, and data arrive in batches of 20.
    """)
    return


@app.cell
def _(mo):
    looks_slider = mo.ui.slider(
        1, 20, step=1, value=5, label="Number of looks", show_value=True
    )
    return (looks_slider,)


@app.cell
def _(looks_slider, mo, np, seed_input, stats):
    _looks = looks_slider.value
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _totals = np.cumsum(_rng.standard_normal((10_000, _looks, 20)).sum(axis=2), axis=1)
    _sizes = 20 * np.arange(1, _looks + 1)
    _rejected = np.abs(_totals / np.sqrt(_sizes)) > stats.norm.isf(0.025)

    mo.show_code(
        mo.vstack(
            [
                looks_slider,
                mo.md(f"""
    | Plan | False positive rate |
    |---|---|
    | Test once, at the end | {_rejected[:, -1].mean():.1%} |
    | Stop at the first "significant" look | {_rejected.any(axis=1).mean():.1%} |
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

    A fund shows you one strategy with a $p$-value of 0.01.  What should you ask?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    How many strategies were tried before this one?  Among 100 useless ideas, about one reaches 0.01 by luck.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - With $m$ tests, expect $m\alpha$ false positives when nothing is real.
    - Bonferroni uses $\alpha/m$, trading power for fewer false alarms.
    - Peeking and stopping early inflates the false positive rate.
    - Fix the plan in advance and confirm findings on new data.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
