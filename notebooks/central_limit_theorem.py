import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from scipy import stats

    return mo, np, pd, plt, stats


@app.cell
def _(mo):
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (seed_input,)


@app.cell
def _(mo):
    mo.md(r"""
    # The Central Limit Theorem
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | Sample size |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Take a sample of $n$ values from almost any distribution and work out their mean.  Do this again and again, and the sample means form a distribution of their own.  The **central limit theorem** (CLT) says that, as $n$ grows, this distribution of sample means becomes Normal, **whatever the shape of the original distribution**.

    That is why the Normal distribution turns up everywhere, and why it is a defensible model for quantities built from many small independent effects.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\sigma$ | Standard deviation (Greek letter sigma) |
    | $\sqrt{x}$ | Square root of $x$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    This notebook covers:

    1. The statement and its conditions.
    2. An interactive simulation with skewed, discrete and two-humped parent distributions.
    3. The standard error, $\sigma/\sqrt{n}$.
    4. The Normal approximation to the binomial, with a continuity correction.
    5. A distribution for which the theorem fails.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. The statement
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $X_1, X_2, \ldots, X_n$ | The $n$ random draws; $X_i$ is the $i$-th |
    | $\ldots$ | And so on, following the same pattern |
    | $\mu$, $\sigma^2$ | Mean and variance of each draw (Greek letters mu and sigma) |
    | $\bar{X}$ | Sample mean: a bar means an average |
    | $\sum_{i=1}^{n}$ | Add up the terms for $i = 1$ to $n$ |
    | $\xrightarrow{n \to \infty}$ | Tends to, as $n$ grows without limit ($\infty$ is infinity) |
    | $\approx$ | Is approximately equal to; after a random variable, "is approximately distributed as" |
    | $\mathcal{N}(\mu, \sigma^2)$ | Normal distribution with mean $\mu$ and variance $\sigma^2$ |
    | $\ge$ | Is greater than or equal to (at least) |
    | $<$ | Is less than |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Let $X_1, X_2, \ldots, X_n$ be independent draws from one distribution with mean $\mu$ and finite variance $\sigma^2$, and let

    $$\bar{X} = \frac{1}{n}\sum_{i=1}^{n} X_i$$

    be their sample mean.  $\bar{X}$ is itself a random variable, and for large $n$

    $$\bar{X} \approx \mathcal{N}\!\left(\mu,\ \frac{\sigma^2}{n}\right), \qquad\text{or, stated exactly,}\qquad \frac{\bar{X} - \mu}{\sigma/\sqrt{n}} \;\xrightarrow{n \to \infty}\; \mathcal{N}(0, 1).$$

    | Ingredient | What it means |
    |---|---|
    | **Any parent shape** | Skewed, discrete or with two humps: it does not matter |
    | **Independent and identically distributed** | Each draw is from the same distribution and does not affect the others (i.i.d.) |
    | **Finite variance** | $\sigma^2 < \infty$; without it the theorem fails (section 5) |
    | **Large $n$** | $n \ge 30$ is the usual rule of thumb; more is needed for very skewed parents |

    The mean of $\bar{X}$ is always $\mu$ and its variance is always $\sigma^2/n$; those two facts need only independence.  The CLT adds that the **shape** becomes Normal.
    """)
    return


@app.cell
def _(np):
    # Each parent, keyed by its description: (sampler, mean, variance)
    parent_distributions = {
        "Uniform on [0, 1]": (
            lambda rng, size: rng.random(size),
            0.5,
            1 / 12,
        ),
        "Exponential, mean 1 (skewed)": (
            lambda rng, size: rng.exponential(1.0, size),
            1.0,
            1.0,
        ),
        "Bernoulli, p = 0.2 (discrete)": (
            lambda rng, size: (rng.random(size) < 0.2).astype(float),
            0.2,
            0.2 * 0.8,
        ),
        "Two humps at -2 and 2 (bimodal)": (
            lambda rng, size: np.where(rng.random(size) < 0.5, -2.0, 2.0)
            + rng.normal(0.0, 0.5, size),
            0.0,
            4.25,
        ),
    }
    return (parent_distributions,)


@app.cell
def _(mo, parent_distributions):
    parent_dropdown = mo.ui.dropdown(
        options=list(parent_distributions),
        value="Exponential, mean 1 (skewed)",
        label="Parent distribution",
    )
    sample_size_slider = mo.ui.slider(1, 100, step=1, value=5, label="Sample size $n$")

    mo.vstack(
        [
            mo.md(r"""
    ## 2. Watching it happen

    The simulation draws 2,000 samples of size $n$ from the chosen parent and plots a histogram of the 2,000 sample means, with the Normal curve $\mathcal{N}(\mu, \sigma^2/n)$ that the CLT predicts.  Start with $n = 1$, where the "sample means" are just single draws and look like the parent, then increase $n$.

    The two-humped parent is a good test: at $n = 2$ the means have three humps, and by about $n = 20$ they have merged into a single bell.
    """),
            mo.hstack([parent_dropdown, sample_size_slider], justify="start"),
        ]
    )
    return parent_dropdown, sample_size_slider


@app.cell
def _(mo, np, parent_distributions, parent_dropdown, sample_size_slider, seed_input):
    rng_clt = np.random.default_rng(int(seed_input.value or 0))
    sample_count = 2000
    chosen_parent = parent_dropdown.value
    chosen_n = sample_size_slider.value
    _sampler, parent_mean, parent_variance = parent_distributions[chosen_parent]

    parent_draws = _sampler(rng_clt, sample_count)
    sample_means = _sampler(rng_clt, (sample_count, chosen_n)).mean(axis=1)

    mo.show_code(
        mo.vstack(
            [
                seed_input,
                mo.md(f"""
    | | Mean | Standard deviation |
    |---|---|---|
    | CLT prediction | {parent_mean:.4f} | $\\sigma/\\sqrt{{n}}$ = {np.sqrt(parent_variance / chosen_n):.4f} |
    | 2,000 simulated sample means | {sample_means.mean():.4f} | {sample_means.std():.4f} |
    """),
            ]
        )
    )
    return (
        chosen_n,
        chosen_parent,
        parent_draws,
        parent_mean,
        parent_variance,
        sample_means,
    )


@app.cell
def _(
    chosen_n,
    chosen_parent,
    np,
    parent_draws,
    parent_mean,
    parent_variance,
    plt,
    sample_means,
    stats,
):
    _se = np.sqrt(parent_variance / chosen_n)
    _x = np.linspace(parent_mean - 4 * _se, parent_mean + 4 * _se, 400)

    fig_clt, (ax_parent, ax_means) = plt.subplots(1, 2, figsize=(8, 3.5))
    ax_parent.hist(parent_draws, bins=40, density=True, color="grey", alpha=0.7)
    ax_parent.set_title("Parent distribution")
    ax_parent.set_xlabel("$x$")
    ax_parent.set_ylabel("Density")
    ax_parent.grid(True, alpha=0.3)

    ax_means.hist(sample_means, bins=40, density=True, color="C0", alpha=0.7)
    ax_means.plot(
        _x, stats.norm.pdf(_x, parent_mean, _se), color="C3", label="CLT Normal"
    )
    ax_means.set_title(f"Means of samples of size n = {chosen_n}")
    ax_means.set_xlabel("$\\bar{x}$")
    ax_means.grid(True, alpha=0.3)
    ax_means.legend()

    fig_clt.suptitle(chosen_parent)
    fig_clt.tight_layout()

    fig_clt
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. The standard error
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\text{SE}$ | Standard error |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The standard deviation of $\bar{X}$,

    $$\text{SE} = \frac{\sigma}{\sqrt{n}},$$

    is called the **standard error** of the mean.  It shrinks as $n$ grows, but only like $1/\sqrt{n}$: to halve the error you need four times as many observations, and to gain one more decimal place of accuracy you need a hundred times as many.

    The table uses the exponential parent ($\sigma = 1$) and compares the spread of 2,000 simulated sample means with $\sigma/\sqrt{n}$.
    """)
    return


@app.cell
def _(mo, np, pd, seed_input):
    rng_se = np.random.default_rng(int(seed_input.value or 0))
    se_rows = []
    for _n in [1, 4, 16, 64, 256]:
        _means = rng_se.exponential(1.0, (2000, _n)).mean(axis=1)
        se_rows.append(
            {
                "n": _n,
                "Simulated sd of sample means": round(_means.std(), 4),
                "σ/√n": round(1 / np.sqrt(_n), 4),
            }
        )

    mo.show_code(mo.vstack([seed_input, pd.DataFrame(se_rows)]))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. The Normal approximation to the binomial
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $X \sim D$ | $X$ is distributed as $D$, that is, it follows distribution $D$ |
    | $B(n, p)$ | Binomial distribution: successes in $n$ trials with probability $p$ |
    | $\approx$ | Is approximately equal to |
    | $r$ | A particular number of successes |
    | $P(X \le 25)$ | Probability that $X$ is at most 25 |
    | $\le$ | Is less than or equal to (at most) |
    | $\Phi(x)$ | Probability that a standard Normal value is at most $x$ (Greek capital phi) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A binomial count $X \sim B(n, p)$ is a sum of $n$ independent Bernoulli trials, so the CLT says it is approximately Normal with the same mean and variance:

    $$X \approx \mathcal{N}\big(np,\ np(1 - p)\big),$$

    which works well when $np$ and $n(1 - p)$ are both at least 5.

    The binomial is discrete and the Normal is continuous, so we apply a **continuity correction**: the bar for the value $r$ covers the interval from $r - 0.5$ to $r + 0.5$.

    **Example.**  $X \sim B(80, 0.4)$.  Estimate $P(X \le 25)$.

    The mean is $80 \times 0.4 = 32$ and the variance $80 \times 0.4 \times 0.6 = 19.2$.  The event $X \le 25$ includes the whole bar at 25, so it becomes $Y < 25.5$ for $Y \sim \mathcal{N}(32, 19.2)$:

    $$P(X \le 25) \approx \Phi\!\left(\frac{25.5 - 32}{\sqrt{19.2}}\right) = \Phi(-1.483) \approx 0.069.$$
    """)
    return


@app.cell
def _(mo, np, stats):
    approx_n, approx_p, approx_cutoff = 80, 0.4, 25
    approx_mean = approx_n * approx_p
    approx_sd = np.sqrt(approx_n * approx_p * (1 - approx_p))

    with_correction = stats.norm.cdf((approx_cutoff + 0.5 - approx_mean) / approx_sd)
    without_correction = stats.norm.cdf((approx_cutoff - approx_mean) / approx_sd)
    exact_binomial = stats.binom.cdf(approx_cutoff, approx_n, approx_p)

    mo.show_code(mo.md(f"""
    | $P(X \\le 25)$ for $B(80, 0.4)$ | Value |
    |---|---|
    | Exact binomial | {exact_binomial:.4f} |
    | Normal with continuity correction | {with_correction:.4f} |
    | Normal without correction | {without_correction:.4f} |
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    The same idea, applied to an $n$-step binomial tree of share-price moves, is why the binomial option-pricing model converges to the lognormal Black–Scholes model as the number of steps grows.
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. When the theorem fails

    The CLT needs **finite variance**.  The **Cauchy** distribution has tails so heavy that neither its variance nor even its mean exists.  The mean of $n$ Cauchy draws has exactly the same Cauchy distribution as a single draw, so averaging more data never helps.

    The chart tracks the running mean of 5,000 draws from a standard Normal and from a standard Cauchy.  Both are centred on zero.  The Normal running mean settles down quickly; the Cauchy one keeps being thrown off by single enormous values.
    """)
    return


@app.cell
def _(mo, np, plt, seed_input):
    rng_tails = np.random.default_rng(int(seed_input.value or 0))
    _draw_count = 5000
    _positions = np.arange(1, _draw_count + 1)
    _normal_running = np.cumsum(rng_tails.normal(size=_draw_count)) / _positions
    _cauchy_running = (
        np.cumsum(rng_tails.standard_cauchy(size=_draw_count)) / _positions
    )

    fig_cauchy, ax_cauchy = plt.subplots(figsize=(8, 4))
    ax_cauchy.plot(_positions, _normal_running, label="Normal draws")
    ax_cauchy.plot(_positions, _cauchy_running, label="Cauchy draws")
    ax_cauchy.axhline(0, color="grey", linewidth=0.8)
    ax_cauchy.set_xscale("log")
    ax_cauchy.set_xlabel("Number of draws (log scale)")
    ax_cauchy.set_ylabel("Running mean")
    ax_cauchy.set_title("The Cauchy running mean never settles")
    ax_cauchy.grid(True, alpha=0.3)
    ax_cauchy.legend()
    fig_cauchy.tight_layout()

    mo.vstack([seed_input, fig_cauchy])
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Dependence** breaks the theorem too.  Correlated observations carry less information than independent ones, so the effective sample size is smaller than $n$ and $\sigma/\sqrt{n}$ understates the true uncertainty.  Financial returns show both problems: fat tails and volatility that clusters in time.
    """).callout(kind="warn")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\pm$ | Plus or minus |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    The parent is skewed and the sample size is $n = 2$.  If you draw a million samples instead of 2,000, will the histogram of sample means become Normal?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    No.  More samples only give a smoother picture of the same skewed shape.  It is a larger $n$ that makes the means Normal.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - For i.i.d. draws with mean $\mu$ and finite variance $\sigma^2$, $\bar{X}$ is approximately $\mathcal{N}(\mu, \sigma^2/n)$ for large $n$, whatever the parent's shape.
    - The standard error $\sigma/\sqrt{n}$ shrinks slowly: four times the data halves it.
    - The binomial is approximately $\mathcal{N}(np, np(1-p))$; use a continuity correction of $\pm 0.5$.
    - The theorem is why the Normal assumption is reasonable at all, and its conditions, finite variance and independence, are exactly what fat tails and dependence break.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
