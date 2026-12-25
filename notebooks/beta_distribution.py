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
    # The Beta Distribution

    The beta distribution lives on the interval from 0 to 1, which makes it the natural model for **an unknown proportion or probability**: a conversion rate, or the fraction of a loan recovered after default.

    This notebook covers:

    1. Density, mean and variance.
    2. The many shapes it can take.
    3. Updating a belief about a probability with data.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Density, mean and variance
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $X$ | A random variable: here, a proportion |
    | $X \sim D$ | $X$ is distributed as $D$, that is, it follows distribution $D$ |
    | $\mathrm{Beta}(\alpha, \beta)$ | Beta distribution |
    | $\alpha$, $\beta$ | Its two shape parameters (Greek letters alpha and beta) |
    | $f(x)$ | Probability density at $x$: probability is the area under it |
    | $\mathrm{B}(\alpha, \beta)$ | The beta function, a constant defined below |
    | $\Gamma$ | The gamma function (Greek capital gamma) |
    | $\mathbb{E}[X]$ | Expectation: the long-run average value of $X$ |
    | $\text{Var}(X)$ | Variance of $X$: the average squared distance from the mean |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    For $X \sim \mathrm{Beta}(\alpha, \beta)$ with $\alpha, \beta > 0$,

    $$f(x) = \frac{x^{\alpha - 1} (1 - x)^{\beta - 1}}{\mathrm{B}(\alpha, \beta)}, \qquad 0 < x < 1,$$

    where the **beta function** $\mathrm{B}(\alpha, \beta) = \dfrac{\Gamma(\alpha)\Gamma(\beta)}{\Gamma(\alpha + \beta)}$ makes the total area 1, and $\Gamma$ is the gamma function.

    $$\mathbb{E}[X] = \frac{\alpha}{\alpha + \beta}, \qquad \text{Var}(X) = \frac{\alpha\beta}{(\alpha + \beta)^2 (\alpha + \beta + 1)}.$$
    """)
    return


@app.cell
def _(mo):
    alpha_slider = mo.ui.slider(
        0.5, 20.0, step=0.5, value=2.0, label=r"$\alpha$", show_value=True
    )
    beta_slider = mo.ui.slider(
        0.5, 20.0, step=0.5, value=5.0, label=r"$\beta$", show_value=True
    )
    mo.vstack([mo.md("## 2. Exploring the shapes"), alpha_slider, beta_slider])
    return alpha_slider, beta_slider


@app.cell
def _(alpha_slider, beta_slider, np, plt, stats):
    _a = alpha_slider.value
    _b = beta_slider.value
    _x = np.linspace(0.001, 0.999, 500)
    _dist = stats.beta(_a, _b)

    fig_beta, ax_beta = plt.subplots(figsize=(8, 4))
    ax_beta.plot(_x, _dist.pdf(_x))
    ax_beta.axvline(
        _dist.mean(), color="C3", linestyle="--", label=f"Mean = {_dist.mean():.3f}"
    )
    ax_beta.set_xlabel("$x$")
    ax_beta.set_ylabel("$f(x)$")
    ax_beta.set_title(f"Beta({_a}, {_b}), standard deviation {_dist.std():.3f}")
    ax_beta.grid(True, alpha=0.3)
    ax_beta.legend()
    fig_beta.tight_layout()

    fig_beta
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $U[0, 1]$ | Uniform distribution on the interval from 0 to 1 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Things to try:

    - $\alpha = \beta = 1$ gives the uniform distribution $U[0, 1]$.
    - $\alpha = \beta = 0.5$ is U-shaped: values near 0 or 1 are most likely.
    - Equal parameters give a symmetric shape, which narrows as they grow.

    ## 3. Learning a probability from data
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $p$ | An unknown probability of success |
    | $s$, $m$ | Numbers of successes and failures observed |
    | $\times$ | Multiplied by |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Start with a **prior** belief $p \sim \mathrm{Beta}(\alpha, \beta)$ about a success probability $p$.  Observe $s$ successes and $m$ failures.  By Bayes' theorem the **posterior** density is proportional to prior times likelihood:

    $$p^{\alpha - 1}(1 - p)^{\beta - 1} \times p^{s}(1 - p)^{m} = p^{\alpha + s - 1}(1 - p)^{\beta + m - 1}.$$

    So the posterior is $\mathrm{Beta}(\alpha + s, \beta + m)$: just add the counts.  The beta is called the **conjugate prior** for Bernoulli trials.
    """)
    return


@app.cell
def _(mo):
    successes_slider = mo.ui.slider(
        0, 100, step=1, value=7, label="Successes $s$", show_value=True
    )
    failures_slider = mo.ui.slider(
        0, 100, step=1, value=3, label="Failures $m$", show_value=True
    )
    mo.vstack([successes_slider, failures_slider])
    return failures_slider, successes_slider


@app.cell
def _(failures_slider, mo, np, plt, stats, successes_slider):
    _s = successes_slider.value
    _m = failures_slider.value
    _x = np.linspace(0.001, 0.999, 500)
    posterior = stats.beta(1 + _s, 1 + _m)
    _low, _high = posterior.ppf([0.025, 0.975])

    fig_update, ax_update = plt.subplots(figsize=(8, 4))
    ax_update.plot(_x, stats.beta.pdf(_x, 1, 1), "--", label="Prior Beta(1, 1)")
    ax_update.plot(_x, posterior.pdf(_x), label=f"Posterior Beta({1 + _s}, {1 + _m})")
    ax_update.axvspan(_low, _high, alpha=0.1, label="95% credible interval")
    ax_update.set_xlabel("$p$")
    ax_update.legend()
    fig_update.tight_layout()

    mo.show_code(
        mo.vstack(
            [
                mo.md(
                    f"Posterior mean **{posterior.mean():.3f}**, "
                    f"95% credible interval **{_low:.3f}** to **{_high:.3f}**."
                ),
                fig_update,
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

    Starting from the same prior, you see 7 successes in 10 trials, or 700 in 1,000.  Which posterior is narrower, and which has its mean closer to 0.7?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    The posterior from 1,000 trials, on both counts.  More data leaves less uncertainty and outweighs the prior.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    With 7 successes and 3 failures the posterior is $\mathrm{Beta}(8, 4)$ with mean $2/3$, a little closer to the prior mean of $0.5$ than the raw proportion $0.7$.  With 70 and 30 the data dominate and the interval is much narrower.

    ## Summary

    - $\mathrm{Beta}(\alpha, \beta)$ is a flexible distribution on $(0, 1)$.
    - $\mathbb{E}[X] = \alpha/(\alpha + \beta)$.
    - Observing successes and failures adds them to $\alpha$ and $\beta$.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
