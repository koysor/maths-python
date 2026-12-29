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
    from math import exp, factorial

    return exp, factorial, mo, np, pd, plt, stats


@app.cell
def _(mo):
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (seed_input,)


@app.cell
def _(mo):
    mo.md(r"""
    # The Poisson Distribution

    The Poisson distribution counts **how many times an event happens** in a fixed interval of time or space, when events occur independently at a steady average rate.  Emails arriving in an hour, typing errors on a page, and defaults in a large loan book in a year are all modelled this way.

    This notebook covers:

    1. The assumptions behind a Poisson model.
    2. The probability formula, and the fact that the mean and variance are equal.
    3. An interactive chart of the distribution.
    4. The Poisson as the limit of the binomial when trials are many and successes rare.
    5. A worked tail-probability example.
    6. Overdispersion: what real data does when the assumptions fail.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Assumptions
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\lambda$ | Average rate of events (Greek letter lambda) |
    | $X \sim \mathrm{Po}(\lambda)$ | $X$ is distributed as ($\sim$) a Poisson with mean $\lambda$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    | Assumption | What it means |
    |---|---|
    | **Independence** | One event does not make another more or less likely |
    | **Constant rate** | The average rate $\lambda$ does not change across the interval |
    | **Singly** | Events happen one at a time; two cannot occur at exactly the same instant |
    | **Rate scales with length** | Doubling the length of the interval doubles the expected count |

    We then write $X \sim \mathrm{Po}(\lambda)$, where $\lambda$ is the mean number of events per interval.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. The probability formula
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $P(X = r)$ | Probability that the count $X$ equals $r$ |
    | $\ldots$ | And so on, following the same pattern |
    | $e$ | Euler's number, about 2.71828 |
    | $r!$ | Factorial: $r \times (r - 1) \times \cdots \times 1$ |
    | $>$ | Is greater than |
    | $\sum_{r=0}^{\infty}$ | Add up the terms for every $r$ from 0 without end ($\infty$ is infinity) |
    | $\Longrightarrow$ | Implies |
    | $\mathbb{E}[X]$ | Expectation: the long-run average value of $X$ |
    | $\text{Var}(X)$ | Variance of $X$: the average squared distance from the mean |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    $$P(X = r) = \frac{\lambda^r e^{-\lambda}}{r!}, \qquad r = 0, 1, 2, \ldots$$

    where $\lambda > 0$ is the rate, $r$ is the number of events and $r!$ is $r$ factorial.  Unlike the binomial there is no upper limit on $r$.

    The probabilities sum to 1 because of the series for $e^\lambda$:

    $$\sum_{r=0}^{\infty} \frac{\lambda^r}{r!} = e^\lambda \quad\Longrightarrow\quad \sum_{r=0}^{\infty} \frac{\lambda^r e^{-\lambda}}{r!} = e^{-\lambda} e^{\lambda} = 1.$$

    The same series gives the key property of the Poisson:

    $$\mathbb{E}[X] = \text{Var}(X) = \lambda.$$

    The code below checks the formula against SciPy and computes the mean and variance by summing over $r$.
    """)
    return


@app.cell
def _(exp, factorial, mo, np, stats):
    def poisson_pmf(r, lam):
        """P(X = r) for X ~ Po(lam), written straight from the formula."""
        return lam**r * exp(-lam) / factorial(r)

    check_lambda = 3.5
    _r = np.arange(60)
    _probs = np.array([poisson_pmf(int(_k), check_lambda) for _k in _r])
    _mean = (_r * _probs).sum()
    _var = ((_r - _mean) ** 2 * _probs).sum()

    mo.show_code(mo.md(f"""
    For $\\mathrm{{Po}}({check_lambda})$:

    - $P(X = 2) = \\dfrac{{3.5^2 e^{{-3.5}}}}{{2!}} =$ **{poisson_pmf(2, check_lambda):.4f}**
    - Matches `scipy.stats.poisson.pmf`: **{np.allclose(_probs, stats.poisson.pmf(_r, check_lambda))}**
    - Sum of probabilities for $r = 0, \\ldots, 59$: **{_probs.sum():.10f}**
    - Mean from the probabilities: **{_mean:.6f}**; variance: **{_var:.6f}**
    """))
    return (poisson_pmf,)


@app.cell
def _(mo):
    lambda_slider = mo.ui.slider(
        0.5, 20.0, step=0.5, value=4.0, label="Rate $\\lambda$"
    )

    mo.vstack(
        [
            mo.md(r"""
    ## 3. Exploring the distribution
    """),
            mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\sqrt{x}$ | Square root of $x$ |
    | $\mathcal{N}(\lambda, \lambda)$ | Normal distribution with mean and variance $\lambda$ |
    """).callout(kind="info"),
            mo.md(r"""
    For small $\lambda$ the distribution is strongly skewed to the right, with most of its mass at 0, 1 and 2.  As $\lambda$ grows the peak moves right, the spread grows like $\sqrt{\lambda}$, and the shape becomes close to a Normal curve $\mathcal{N}(\lambda, \lambda)$.
    """),
            lambda_slider,
        ]
    )
    return (lambda_slider,)


@app.cell
def _(lambda_slider, np, plt, stats):
    chart_lambda = lambda_slider.value
    _r = np.arange(0, int(chart_lambda + 5 * np.sqrt(chart_lambda) + 6))
    _x = np.linspace(_r[0], _r[-1], 400)

    fig_poisson, ax_poisson = plt.subplots(figsize=(8, 4))
    ax_poisson.bar(
        _r,
        stats.poisson.pmf(_r, chart_lambda),
        color="C0",
        alpha=0.7,
        label="$P(X = r)$",
    )
    ax_poisson.plot(
        _x,
        stats.norm.pdf(_x, chart_lambda, np.sqrt(chart_lambda)),
        color="grey",
        linestyle="--",
        label="$\\mathcal{N}(\\lambda, \\lambda)$ density",
    )
    ax_poisson.axvline(chart_lambda, color="C3", linestyle=":", label="Mean $\\lambda$")
    ax_poisson.set_xlabel("Number of events $r$")
    ax_poisson.set_ylabel("Probability")
    ax_poisson.set_title(f"$X \\sim \\mathrm{{Po}}({chart_lambda})$")
    ax_poisson.grid(True, alpha=0.3)
    ax_poisson.legend()
    fig_poisson.tight_layout()

    fig_poisson
    return


@app.cell
def _(mo):
    limit_lambda_slider = mo.ui.slider(
        1.0, 10.0, step=0.5, value=3.0, label="Rate $\\lambda = np$"
    )
    limit_n_slider = mo.ui.slider(
        5, 500, step=5, value=10, label="Number of trials $n$"
    )

    mo.vstack(
        [
            mo.md(r"""
    ## 4. The binomial limit
    """),
            mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$, $p$ | Number of trials and probability of success on each |
    | $B(n, p)$ | Binomial distribution |
    | $\binom{n}{r}$ | Ways of choosing $r$ items from $n$ |
    | $\to$ | Tends to |
    | $\xrightarrow{n \to \infty}$ | Tends to as $n$ grows without limit |
    | $\ge$ | Is greater than or equal to (at least) |
    | $\le$ | Is less than or equal to (at most) |
    """).callout(kind="info"),
            mo.md(r"""
    Split the interval into $n$ tiny pieces, each with a small chance $p$ of containing an event.  The count is then $B(n, p)$.  Let $n \to \infty$ and $p \to 0$ while keeping the mean $np = \lambda$ fixed:

    $$\binom{n}{r} p^r (1 - p)^{n - r} \;\xrightarrow{n \to \infty}\; \frac{\lambda^r e^{-\lambda}}{r!}.$$

    The two key steps are $\binom{n}{r} p^r \to \dfrac{\lambda^r}{r!}$ and $(1 - \lambda/n)^n \to e^{-\lambda}$.

    In practice the Poisson is a good approximation to $B(n, p)$ when $n$ is large and $p$ is small, say $n \ge 50$ and $np \le 10$.  Fix $\lambda$ and increase $n$ to watch the binomial bars close in on the Poisson.
    """),
            mo.hstack([limit_lambda_slider, limit_n_slider], justify="start"),
        ]
    )
    return limit_lambda_slider, limit_n_slider


@app.cell
def _(limit_lambda_slider, limit_n_slider, np, plt, stats):
    limit_lambda = limit_lambda_slider.value
    limit_n = max(limit_n_slider.value, int(np.ceil(limit_lambda)) + 1)
    limit_p = limit_lambda / limit_n
    _r = np.arange(0, int(limit_lambda + 5 * np.sqrt(limit_lambda) + 6))
    _binom = stats.binom.pmf(_r, limit_n, limit_p)
    _pois = stats.poisson.pmf(_r, limit_lambda)
    _gap = np.abs(_binom - _pois).max()

    fig_limit, ax_limit = plt.subplots(figsize=(8, 4))
    ax_limit.bar(_r - 0.2, _binom, width=0.4, label=f"$B({limit_n}, {limit_p:.4f})$")
    ax_limit.bar(_r + 0.2, _pois, width=0.4, label=f"$\\mathrm{{Po}}({limit_lambda})$")
    ax_limit.set_xlabel("Number of events $r$")
    ax_limit.set_ylabel("Probability")
    ax_limit.set_title(f"Largest difference in any probability: {_gap:.5f}")
    ax_limit.grid(True, alpha=0.3)
    ax_limit.legend()
    fig_limit.tight_layout()

    fig_limit
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Worked example: defaults in a bond portfolio

    **Problem.**  A fund holds 800 bonds, each with a 0.5% chance of defaulting in the next year, independently.  Find the probability of at least 7 defaults.

    **Solution.**  The count is $B(800, 0.005)$, with $n$ large and $p$ small, so approximate it by a Poisson with $\lambda = np = 800 \times 0.005 = 4$.  Use the complement:

    $$P(X \ge 7) = 1 - P(X \le 6) = 1 - e^{-4}\left(1 + 4 + \frac{4^2}{2!} + \frac{4^3}{3!} + \frac{4^4}{4!} + \frac{4^5}{5!} + \frac{4^6}{6!}\right).$$

    The code computes the sum, and compares it with the exact binomial answer.
    """)
    return


@app.cell
def _(mo, poisson_pmf, stats):
    bond_lambda = 800 * 0.005
    poisson_cdf_6 = sum(poisson_pmf(_r, bond_lambda) for _r in range(7))
    poisson_tail = 1 - poisson_cdf_6
    binomial_tail = stats.binom.sf(6, 800, 0.005)

    mo.show_code(mo.md(f"""
    - $P(X \\le 6)$ under $\\mathrm{{Po}}(4)$: **{poisson_cdf_6:.4f}**
    - $P(X \\ge 7)$ under $\\mathrm{{Po}}(4)$: **{poisson_tail:.4f}**
    - Exact $P(X \\ge 7)$ under $B(800, 0.005)$: **{binomial_tail:.4f}**
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    About one year in nine would see 7 or more defaults, and the Poisson answer is within 0.001 of the exact binomial one.
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. Overdispersion: when the variance exceeds the mean

    "Mean equals variance" is a prediction you can test.  Real counts of defaults, insurance claims or market jumps usually have a variance **larger** than their mean.  This is called **overdispersion**, and it happens when the rate itself varies: some years are riskier than others, and events cluster.

    The simulation compares 5,000 years with a constant rate of 4 against 5,000 years in which the rate is itself random, drawn from a gamma distribution with mean 4.  Both have the same average count.  The slider sets how much the rate varies from year to year; at zero it is constant.
    """)
    return


@app.cell
def _(mo):
    rate_variance_slider = mo.ui.slider(
        0, 16, step=1, value=8, label="Variance of the yearly rate", show_value=True
    )
    return (rate_variance_slider,)


@app.cell
def _(mo, np, rate_variance_slider, seed_input):
    rng_counts = np.random.default_rng(int(seed_input.value or 0))
    sim_years = 5000

    constant_rate_counts = rng_counts.poisson(4.0, size=sim_years)

    # A gamma with shape 16/v and scale v/4 has mean 4 and variance v
    _v = rate_variance_slider.value
    _random_rates = (
        rng_counts.gamma(shape=16 / _v, scale=_v / 4, size=sim_years) if _v else 4.0
    )
    varying_rate_counts = rng_counts.poisson(_random_rates, size=sim_years)

    mo.show_code(
        mo.vstack(
            [
                mo.hstack([rate_variance_slider, seed_input], justify="start"),
                mo.md(f"""
    | | Mean | Variance | Variance / mean |
    |---|---|---|---|
    | Constant rate 4 | {constant_rate_counts.mean():.2f} | {constant_rate_counts.var():.2f} | {constant_rate_counts.var() / constant_rate_counts.mean():.2f} |
    | Random rate, mean 4 | {varying_rate_counts.mean():.2f} | {varying_rate_counts.var():.2f} | {varying_rate_counts.var() / varying_rate_counts.mean():.2f} |
    """),
            ]
        )
    )
    return constant_rate_counts, varying_rate_counts


@app.cell
def _(constant_rate_counts, np, plt, varying_rate_counts):
    _bins = np.arange(0, 26) - 0.5
    fig_overdispersion, ax_overdispersion = plt.subplots(figsize=(8, 4))
    ax_overdispersion.hist(
        constant_rate_counts,
        bins=_bins,
        density=True,
        alpha=0.6,
        label="Constant rate (Poisson)",
    )
    ax_overdispersion.hist(
        varying_rate_counts,
        bins=_bins,
        density=True,
        alpha=0.6,
        label="Random rate (overdispersed)",
    )
    ax_overdispersion.set_xlabel("Count per year")
    ax_overdispersion.set_ylabel("Proportion of simulated years")
    ax_overdispersion.set_title("Same mean count, wider spread when the rate varies")
    ax_overdispersion.grid(True, alpha=0.3)
    ax_overdispersion.legend()
    fig_overdispersion.tight_layout()

    fig_overdispersion
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    Events arrive at 4 a year.  Is the chance of none in six months twice the chance of none in a year, or more than twice?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Far more than twice: the chances are $e^{-2}$, about 0.135, and $e^{-4}$, about 0.018, so it is over seven times as likely.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $X \sim \mathrm{Po}(\lambda)$ counts independent events occurring singly at a constant rate.
    - $P(X = r) = \dfrac{\lambda^r e^{-\lambda}}{r!}$ and $\mathbb{E}[X] = \text{Var}(X) = \lambda$.
    - It is the limit of $B(n, p)$ as $n \to \infty$ with $np = \lambda$ fixed, so it approximates the binomial when events are rare.
    - In finance, **jump-diffusion** models use a Poisson process for the arrival of sudden price jumps, and the Poisson is the standard first model for default counts.
    - Real counts are usually **overdispersed**: a variance above the mean is a sign that the rate is not constant or that events cluster.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
