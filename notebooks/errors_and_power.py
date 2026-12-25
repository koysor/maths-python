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
    # Errors and Power

    A hypothesis test can be wrong in two different ways.  Reducing one kind of mistake, with the same data, increases the other.

    This notebook covers:

    1. Type I and Type II errors.
    2. Power, and what it depends on.
    3. Choosing a sample size.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $H_0$, $H_1$ | Null hypothesis (the default) and alternative hypothesis |
    | $\alpha$ | Significance level (Greek letter alpha) |
    | $\beta$ | Probability of a Type II error (Greek letter beta) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Two ways to be wrong

    | | $H_0$ is true | $H_0$ is false |
    |---|---|---|
    | **Reject $H_0$** | Type I error (false alarm), probability $\alpha$ | Correct, probability $1 - \beta$ |
    | **Do not reject $H_0$** | Correct, probability $1 - \alpha$ | Type II error (missed effect), probability $\beta$ |

    The **power** of a test is $1 - \beta$: the chance of detecting an effect that really is there.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\mu$ | True mean (Greek letter mu) |
    | $\delta$ | The true effect: how far $\mu$ is from zero (Greek letter delta) |
    | $\sigma$ | Standard deviation of one observation (Greek letter sigma) |
    | $n$ | Sample size |
    | $\bar{X}$ | Sample mean: a bar means an average |
    | $\sqrt{n}$ | Square root of $n$ |
    | $\Phi(x)$ | Probability that a standard Normal value is at most $x$ (Greek capital phi) |
    | $z_{1-\alpha}$ | The value a standard Normal exceeds with probability $\alpha$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. A test we can calculate exactly

    Observations are Normal with known $\sigma = 1$.  Test $H_0$: $\mu = 0$ against $H_1$: $\mu > 0$, rejecting when

    $$\bar{X} > \frac{z_{1-\alpha}}{\sqrt{n}}.$$

    If the truth is $\mu = \delta$, then

    $$\beta = \Phi\!\left(z_{1-\alpha} - \delta\sqrt{n}\right).$$

    Move the controls.  The red area is $\alpha$ and the orange area is $\beta$.
    """)
    return


@app.cell
def _(mo):
    effect_slider = mo.ui.slider(
        0.0, 1.5, step=0.05, value=0.5, label="True effect", show_value=True
    )
    size_slider = mo.ui.slider(
        2, 200, step=1, value=20, label="Sample size", show_value=True
    )
    alpha_slider = mo.ui.slider(
        0.01, 0.20, step=0.01, value=0.05, label="Significance level", show_value=True
    )
    return alpha_slider, effect_slider, size_slider


@app.cell
def _(alpha_slider, effect_slider, mo, np, plt, size_slider, stats):
    _d = effect_slider.value
    _n = size_slider.value
    _a = alpha_slider.value
    _se = 1 / np.sqrt(_n)
    _cut = stats.norm.isf(_a) * _se
    _x = np.linspace(-4 * _se, _d + 4 * _se, 600)
    _null = stats.norm.pdf(_x, 0, _se)
    _alt = stats.norm.pdf(_x, _d, _se)
    _beta = stats.norm.cdf(_cut, _d, _se)

    fig_errors, ax_errors = plt.subplots(figsize=(8, 4))
    ax_errors.plot(_x, _null, color="C3", label="Mean under H0")
    ax_errors.plot(_x, _alt, color="C0", label="Mean under the true effect")
    ax_errors.fill_between(_x, _null, where=_x >= _cut, color="C3", alpha=0.35)
    ax_errors.fill_between(_x, _alt, where=_x <= _cut, color="C1", alpha=0.35)
    ax_errors.axvline(_cut, color="black", linestyle="--", label="Critical value")
    ax_errors.set_xlabel("Sample mean")
    ax_errors.legend()
    fig_errors.tight_layout()

    mo.show_code(
        mo.vstack(
            [
                mo.hstack([effect_slider, size_slider, alpha_slider], justify="start"),
                fig_errors,
                mo.md(
                    f"$\\alpha$ = **{_a:.2f}**, $\\beta$ = **{_beta:.3f}**, "
                    f"power = **{1 - _beta:.3f}**"
                ),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    Power rises with a **larger effect**, a **larger sample** or a **larger** $\alpha$.  With no effect at all, the chance of rejecting is just $\alpha$.

    A simulation confirms the formula: draw many samples with the chosen effect and count how often the test rejects.
    """)
    return


@app.cell
def _(mo):
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (seed_input,)


@app.cell
def _(alpha_slider, effect_slider, mo, np, seed_input, size_slider, stats):
    _n = size_slider.value
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _means = _rng.normal(effect_slider.value, 1 / np.sqrt(_n), size=10_000)
    _rate = (_means > stats.norm.isf(alpha_slider.value) / np.sqrt(_n)).mean()

    mo.show_code(
        mo.vstack(
            [seed_input, mo.md(f"Rejected in **{_rate:.3f}** of 10,000 samples.")]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $z_{1-\beta}$ | The value a standard Normal exceeds with probability $\beta$ |
    | $\ge$ | Is at least |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Choosing a sample size

    To reach power $1 - \beta$ for an effect $\delta > 0$, we need

    $$n \ge \left(\frac{z_{1-\alpha} + z_{1-\beta}}{\delta}\right)^2,$$

    rounded up to a whole number.  Halving the effect you want to detect needs about four times the data.
    """)
    return


@app.cell
def _(alpha_slider, mo, np, plt, stats):
    _effects = np.linspace(0.1, 1.5, 200)
    _a = alpha_slider.value

    fig_size, ax_size = plt.subplots(figsize=(8, 3.5))
    for _power in [0.8, 0.9]:
        _needed = ((stats.norm.isf(_a) + stats.norm.ppf(_power)) / _effects) ** 2
        ax_size.plot(_effects, np.ceil(_needed), label=f"Power {_power:.0%}")
    ax_size.set_yscale("log")
    ax_size.set_xlabel("Effect to detect")
    ax_size.set_ylabel("Sample size needed")
    ax_size.set_title(f"At significance level {_a:.2f}")
    ax_size.grid(True, alpha=0.3)
    ax_size.legend()
    fig_size.tight_layout()

    mo.show_code(fig_size)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    A study with power 0.3 finds no significant effect.  How much does that tell you?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Very little.  Even if the effect were real, the study would miss it 70% of the time.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - A Type I error rejects a true $H_0$ (probability $\alpha$); a Type II error misses a false one (probability $\beta$).
    - Power is $1 - \beta$, and grows with the effect size, $n$ and $\alpha$.
    - Decide the sample size before collecting data.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
