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
    # The $F$-Distribution
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $F$ | The name of the distribution |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The $F$-distribution describes a **ratio of two variance estimates**.  It is used to ask whether two populations are equally variable, and it underlies analysis of variance and tests of regression models.

    This notebook covers:

    1. Definition and link with the $t$-distribution.
    2. An interactive chart.
    3. A test for equal variances.
    4. The test's weakness: it relies on Normality.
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
    | $U \sim D$ | $U$ is distributed as $D$ |
    | $\chi^2_d$ | Chi-squared distribution with $d$ degrees of freedom |
    | $d_1$, $d_2$ | Numerator and denominator degrees of freedom |
    | $F_{d_1, d_2}$ | $F$-distribution with those degrees of freedom |
    | $\mathbb{E}[F]$ | Expectation: the long-run average of $F$ |
    | $t_\nu$ | Student's $t$-distribution with $\nu$ (Greek letter nu) degrees of freedom |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Let $U \sim \chi^2_{d_1}$ and $V \sim \chi^2_{d_2}$ be independent.  Then

    $$F = \frac{U/d_1}{V/d_2} \sim F_{d_1, d_2},$$

    where $d_1$ and $d_2$ are the numerator and denominator degrees of freedom.

    - $F$ is never negative.
    - $\mathbb{E}[F] = \dfrac{d_2}{d_2 - 2}$ for $d_2 > 2$, close to 1 when $d_2$ is large.
    - If $T \sim t_\nu$, then $T^2 \sim F_{1, \nu}$.
    """)
    return


@app.cell
def _(mo):
    d1_slider = mo.ui.slider(
        1, 50, step=1, value=10, label="Numerator $d_1$", show_value=True
    )
    d2_slider = mo.ui.slider(
        1, 50, step=1, value=15, label="Denominator $d_2$", show_value=True
    )
    mo.vstack([mo.md("## 2. Exploring the distribution"), d1_slider, d2_slider])
    return d1_slider, d2_slider


@app.cell
def _(d1_slider, d2_slider, np, plt, stats):
    _d1 = d1_slider.value
    _d2 = d2_slider.value
    _x = np.linspace(0.02, 5, 400)
    _critical = stats.f.ppf(0.95, _d1, _d2)

    fig_f, ax_f = plt.subplots(figsize=(8, 4))
    ax_f.plot(_x, stats.f.pdf(_x, _d1, _d2))
    ax_f.fill_between(
        _x,
        stats.f.pdf(_x, _d1, _d2),
        where=_x >= _critical,
        alpha=0.4,
        color="C3",
        label=f"Upper 5%, beyond {_critical:.2f}",
    )
    ax_f.set_ylim(0, 1.2)
    ax_f.set_xlim(0, 5)
    ax_f.set_xlabel("$x$")
    ax_f.set_ylabel("Density")
    ax_f.set_title(f"$F_{{{_d1}, {_d2}}}$")
    ax_f.legend()
    fig_f.tight_layout()

    fig_f
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Testing for equal variances
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n_1$, $n_2$ | The two sample sizes |
    | $\sigma_1^2$, $\sigma_2^2$ | The two population variances (Greek letter sigma) |
    | $s_1^2$, $s_2^2$ | The two sample variances |
    | $H_0$ | Null hypothesis |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Take independent samples of sizes $n_1$ and $n_2$ from Normal populations.  If $H_0: \sigma_1^2 = \sigma_2^2$ is true, the ratio of sample variances satisfies

    $$F = \frac{s_1^2}{s_2^2} \sim F_{n_1 - 1,\, n_2 - 1}.$$

    **Worked example.**  Two machines fill packets.  A sample of 11 from the first has $s_1^2 = 24$, and a sample of 16 from the second has $s_2^2 = 10$.  Test at the 5% level whether their variances differ.
    """)
    return


@app.cell
def _(mo, stats):
    _ratio = 24 / 10
    _upper = stats.f.ppf(0.975, 10, 15)
    _p_value = 2 * min(stats.f.sf(_ratio, 10, 15), stats.f.cdf(_ratio, 10, 15))

    mo.show_code(mo.md(f"""
    | | Value |
    |---|---|
    | $F = s_1^2/s_2^2$ | {_ratio:.2f} |
    | Upper 2.5% critical value of $F_{{10, 15}}$ | {_upper:.2f} |
    | Two-sided $p$-value | {_p_value:.3f} |

    The ratio is below the critical value, so we **do not reject** $H_0$, even though one sample variance is more than twice the other.
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Sensitivity to non-Normal data

    The test assumes Normal populations.  Below, both samples always come from the **same** distribution, so $H_0$ is true and a 5% test should reject 5% of the time.
    """)
    return


@app.cell
def _(mo):
    population_dropdown = mo.ui.dropdown(
        options=["Normal", "Fat-tailed (t with 5 df)", "Skewed (exponential)"],
        value="Skewed (exponential)",
        label="Population",
    )
    demo_n_slider = mo.ui.slider(
        steps=[5, 10, 30, 100, 300],
        value=30,
        label="Size of each sample",
        show_value=True,
    )
    return demo_n_slider, population_dropdown


@app.cell
def _(demo_n_slider, mo, np, population_dropdown, seed_input, stats):
    _n = demo_n_slider.value
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _samplers = {
        "Normal": _rng.standard_normal,
        "Fat-tailed (t with 5 df)": lambda size: _rng.standard_t(5, size),
        "Skewed (exponential)": _rng.standard_exponential,
    }
    _sampler = _samplers[population_dropdown.value]
    _f = _sampler((10_000, _n)).var(axis=1, ddof=1) / _sampler((10_000, _n)).var(
        axis=1, ddof=1
    )
    _low, _high = stats.f.ppf([0.025, 0.975], _n - 1, _n - 1)
    _rate = ((_f < _low) | (_f > _high)).mean()

    mo.show_code(
        mo.vstack(
            [
                mo.hstack(
                    [population_dropdown, demo_n_slider, seed_input], justify="start"
                ),
                mo.md(
                    f"Equal variances rejected in **{_rate:.1%}** of 10,000 pairs of samples.  A 5% test should reject about 5%."
                ),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    With fat-tailed or skewed data the test raises many false alarms.  Check Normality first, or use Levene's test (`scipy.stats.levene`).
    """).callout(kind="warn")
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    The ratio of two sample variances is 0.4.  Can a value below 1 be evidence that the variances differ?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Yes.  The test is two-sided, so very small ratios count too.  It is the same as a ratio of 2.5 with the two samples swapped.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $F_{d_1, d_2}$ is a ratio of two independent chi-squared variables, each divided by its degrees of freedom.
    - $s_1^2/s_2^2$ tests equality of variances for Normal data.
    - $T^2$ with $T \sim t_\nu$ is $F_{1, \nu}$.
    - The variance-ratio test is not robust to non-Normal data.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
