import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import sympy as sp
    from scipy import stats
    from math import comb

    return comb, mo, np, pd, plt, sp, stats


@app.cell
def _(mo):
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (seed_input,)


@app.cell
def _(mo):
    mo.md(r"""
    # The Binomial Distribution

    The binomial distribution counts **how many successes** occur in a fixed number of repeated yes-or-no trials.  Tossing a coin 20 times and counting heads, or lending to 50 firms and counting how many default, are both binomial questions, provided the trials behave themselves.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | Number of trials |
    | $p$ | Probability of success on each trial |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    This notebook covers:

    1. The four conditions a binomial model needs.
    2. The probability formula, built up from the binomial coefficient.
    3. The mean $np$ and variance $np(1-p)$, checked numerically.
    4. An interactive chart of the distribution.
    5. A worked example that solves for $p$.
    6. What goes wrong when the trials are not independent.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. When is a count binomial?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $X$ | A random variable: here, the number of successes |
    | $X \sim D$ | $X$ is distributed as $D$, that is, it follows distribution $D$ |
    | $B(n, p)$ | Binomial distribution |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A random count $X$ is binomial when all four of these hold:

    | Condition | What it means |
    |---|---|
    | **Fixed number of trials** | The number of trials $n$ is decided in advance |
    | **Two outcomes** | Each trial is either a success or a failure |
    | **Constant probability** | Every trial succeeds with the same probability $p$ |
    | **Independence** | The result of one trial tells you nothing about another |

    We then write $X \sim B(n, p)$.  When asked to justify a binomial model, state all four conditions in the context of the problem.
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
    | $r$ | A particular number of successes |
    | $P(X = r)$ | Probability that $X$ equals $r$ |
    | $\ldots$ | And so on, following the same pattern |
    | $q = 1 - p$ | Probability of failure |
    | $n!$ | Factorial: $n \times (n - 1) \times \cdots \times 1$ |
    | $\binom{n}{r}$ | Binomial coefficient: ways of choosing $r$ items from $n$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    $$P(X = r) = \binom{n}{r} p^r (1 - p)^{n - r}, \qquad r = 0, 1, \ldots, n$$

    where

    - $n$ is the number of trials and $p$ the probability of success on each one,
    - $r$ is the number of successes,
    - $q = 1 - p$ is the probability of failure,
    - $\binom{n}{r} = \dfrac{n!}{r!\,(n - r)!}$ is the **binomial coefficient**, "$n$ choose $r$".

    The formula has two parts.  Any one particular sequence with $r$ successes and $n - r$ failures, such as SSFSF..., has probability $p^r q^{n-r}$ because the trials are independent.  The binomial coefficient counts how many such sequences there are: the number of ways to choose which $r$ of the $n$ trials are the successes.

    The code below writes the formula out directly and checks it against SciPy.
    """)
    return


@app.cell
def _(comb, mo, np, stats):
    def binomial_pmf(r, n, p):
        """P(X = r) for X ~ B(n, p), written straight from the formula."""
        return comb(n, r) * p**r * (1 - p) ** (n - r)

    example_n, example_p = 10, 0.3
    formula_probs = np.array(
        [binomial_pmf(_r, example_n, example_p) for _r in range(example_n + 1)]
    )
    scipy_probs = stats.binom.pmf(np.arange(example_n + 1), example_n, example_p)

    mo.show_code(mo.md(f"""
    For $B({example_n}, {example_p})$:

    - $P(X = 3) = \\binom{{10}}{{3}}(0.3)^3(0.7)^7 = 120 \\times 0.027 \\times 0.0824 =$ **{binomial_pmf(3, example_n, example_p):.4f}**
    - Matches `scipy.stats.binom.pmf` for every $r$: **{np.allclose(formula_probs, scipy_probs)}**
    - Probabilities sum to **{formula_probs.sum():.10f}**
    """))
    return (binomial_pmf,)


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Mean and variance
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\mathbb{E}[X]$ | Expectation: the long-run average value of $X$ |
    | $\text{Var}(X)$ | Variance of $X$: the average squared distance from the mean |
    | $\sum$ | Sum: add up the terms over every value of $r$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A binomial count is the sum of $n$ independent **Bernoulli** trials, each worth 1 for a success and 0 for a failure.  One trial has mean $p$ and variance $p(1-p)$.  Means always add, and variances add when the trials are independent, so

    $$\mathbb{E}[X] = np, \qquad \text{Var}(X) = np(1 - p) = npq.$$

    The table checks this by computing $\sum r\,P(X = r)$ and $\sum (r - np)^2 P(X = r)$ directly from the probabilities.
    """)
    return


@app.cell
def _(binomial_pmf, mo, pd):
    moment_rows = []
    for _n, _p in [(10, 0.3), (20, 0.5), (50, 0.05), (100, 0.9)]:
        _probs = [binomial_pmf(_r, _n, _p) for _r in range(_n + 1)]
        _mean = sum(_r * _pr for _r, _pr in enumerate(_probs))
        _var = sum((_r - _mean) ** 2 * _pr for _r, _pr in enumerate(_probs))
        moment_rows.append(
            {
                "n": _n,
                "p": _p,
                "Mean from probabilities": round(_mean, 6),
                "np": round(_n * _p, 6),
                "Variance from probabilities": round(_var, 6),
                "np(1-p)": round(_n * _p * (1 - _p), 6),
            }
        )

    mo.show_code(pd.DataFrame(moment_rows))
    return


@app.cell
def _(mo):
    n_slider = mo.ui.slider(1, 60, step=1, value=20, label="Number of trials $n$")
    p_slider = mo.ui.slider(
        0.01, 0.99, step=0.01, value=0.3, label="Success probability $p$"
    )

    mo.vstack(
        [
            mo.md(r"""
    ## 4. Exploring the distribution

    Move the sliders to see how the shape changes.  With $p = 0.5$ the distribution is symmetric; with small $p$ it piles up near zero and has a long right tail; with large $p$ the tail is on the left.  As $n$ grows, the shape becomes more and more bell-like, which is the central limit theorem at work.
    """),
            mo.hstack([n_slider, p_slider], justify="start"),
        ]
    )
    return n_slider, p_slider


@app.cell
def _(n_slider, np, p_slider, plt, stats):
    chart_n = n_slider.value
    chart_p = p_slider.value
    _r = np.arange(chart_n + 1)
    _probs = stats.binom.pmf(_r, chart_n, chart_p)
    _mean = chart_n * chart_p
    _sd = np.sqrt(chart_n * chart_p * (1 - chart_p))

    fig_binomial, ax_binomial = plt.subplots(figsize=(8, 4))
    ax_binomial.bar(_r, _probs, color="C0", alpha=0.7, label="$P(X = r)$")
    ax_binomial.axvline(
        _mean, color="C3", linestyle="--", label=f"Mean $np$ = {_mean:.2f}"
    )
    ax_binomial.axvspan(
        _mean - _sd, _mean + _sd, color="C3", alpha=0.1, label=f"±1 sd ({_sd:.2f})"
    )
    ax_binomial.set_xlabel("Number of successes $r$")
    ax_binomial.set_ylabel("Probability")
    ax_binomial.set_title(f"$X \\sim B({chart_n}, {chart_p:.2f})$")
    ax_binomial.grid(True, alpha=0.3)
    ax_binomial.legend()
    fig_binomial.tight_layout()

    fig_binomial
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Worked example: solving for $p$
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\Longrightarrow$ | Implies: the next statement follows |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Problem.**  $X \sim B(15, p)$ and $P(X = 4) = P(X = 5)$.  Find $p$.

    **Solution.**  Write both sides out with $q = 1 - p$:

    $$\binom{15}{4} p^4 q^{11} = \binom{15}{5} p^5 q^{10}.$$

    Divide both sides by $p^4 q^{10}$:

    $$\binom{15}{4} q = \binom{15}{5} p \quad\Longrightarrow\quad \frac{p}{q} = \frac{\binom{15}{4}}{\binom{15}{5}} = \frac{1365}{3003} = \frac{5}{11}.$$

    So $11p = 5(1 - p)$, giving $p = \dfrac{5}{16} = 0.3125$.

    In general, $P(X = r) = P(X = r + 1)$ gives $p = \dfrac{r + 1}{n + 1}$, and the two equal probabilities are the joint peaks of the distribution.  SymPy confirms the answer:
    """)
    return


@app.cell
def _(binomial_pmf, mo, sp):
    p_symbol = sp.symbols("p", positive=True)
    equal_probs = sp.Eq(
        sp.binomial(15, 4) * p_symbol**4 * (1 - p_symbol) ** 11,
        sp.binomial(15, 5) * p_symbol**5 * (1 - p_symbol) ** 10,
    )
    p_solutions = [_s for _s in sp.solve(equal_probs, p_symbol) if 0 < _s < 1]
    p_answer = float(p_solutions[0])

    mo.show_code(mo.md(f"""
    - Solution in $(0, 1)$: $p = {sp.latex(p_solutions[0])}$ = **{p_answer:.4f}**
    - Check: $P(X = 4)$ = **{binomial_pmf(4, 15, p_answer):.5f}** and $P(X = 5)$ = **{binomial_pmf(5, 15, p_answer):.5f}**
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. When independence fails
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\ge$ | Is greater than or equal to (at least) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The independence condition is the one most often broken in practice.  Take a portfolio of 50 loans, each with a 5% chance of default in a year.  If defaults were independent, the number of defaults would be $B(50, 0.05)$.

    But defaults are **correlated**: in a bad year many firms default together.  The simulation below mixes good and bad years while keeping the average default probability at exactly 5%, so the average number of defaults stays at $50 \times 0.05 = 2.5$.  Use the sliders to choose how often a bad year happens and how bad it is.  The other years are then given whatever default probability keeps the average at 5%.
    """)
    return


@app.cell
def _(mo):
    bad_year_slider = mo.ui.slider(
        0.05,
        0.30,
        step=0.05,
        value=0.20,
        label="Share of years that are bad",
        show_value=True,
    )
    bad_default_slider = mo.ui.slider(
        0.07,
        0.16,
        step=0.01,
        value=0.15,
        label="Default probability in a bad year",
        show_value=True,
    )
    return bad_default_slider, bad_year_slider


@app.cell
def _(bad_default_slider, bad_year_slider, mo, np, seed_input):
    rng_loans = np.random.default_rng(int(seed_input.value or 0))
    loan_count = 50
    year_count = 5000

    independent_defaults = rng_loans.binomial(loan_count, 0.05, size=year_count)

    _share, _bad_p = bad_year_slider.value, bad_default_slider.value
    _good_p = (0.05 - _share * _bad_p) / (1 - _share)
    _bad_year = rng_loans.random(year_count) < _share
    _year_p = np.where(_bad_year, _bad_p, _good_p)
    correlated_defaults = rng_loans.binomial(loan_count, _year_p)

    mo.show_code(
        mo.vstack(
            [
                mo.hstack(
                    [bad_year_slider, bad_default_slider, seed_input], justify="start"
                ),
                mo.md(f"""
    Default probability in a good year: **{_good_p:.2%}**

    | | Mean defaults | Variance | $P(X = 0)$ | $P(X \\ge 8)$ |
    |---|---|---|---|---|
    | Independent, $B(50, 0.05)$ | {independent_defaults.mean():.2f} | {independent_defaults.var():.2f} | {(independent_defaults == 0).mean():.4f} | {(independent_defaults >= 8).mean():.4f} |
    | Correlated (good and bad years) | {correlated_defaults.mean():.2f} | {correlated_defaults.var():.2f} | {(correlated_defaults == 0).mean():.4f} | {(correlated_defaults >= 8).mean():.4f} |
    | Binomial theory, $np$ and $npq$ | 2.50 | 2.38 | | |
    """),
            ]
        )
    )
    return correlated_defaults, independent_defaults, loan_count


@app.cell
def _(correlated_defaults, independent_defaults, loan_count, np, plt):
    _bins = np.arange(0, 21) - 0.5
    fig_defaults, ax_defaults = plt.subplots(figsize=(8, 4))
    ax_defaults.hist(
        independent_defaults,
        bins=_bins,
        density=True,
        alpha=0.6,
        label="Independent defaults",
    )
    ax_defaults.hist(
        correlated_defaults,
        bins=_bins,
        density=True,
        alpha=0.6,
        label="Correlated defaults",
    )
    ax_defaults.set_xlabel(f"Number of defaults out of {loan_count} loans")
    ax_defaults.set_ylabel("Proportion of simulated years")
    ax_defaults.set_title("Same average default rate, very different tails")
    ax_defaults.grid(True, alpha=0.3)
    ax_defaults.legend()
    fig_defaults.tight_layout()

    fig_defaults
    return


@app.cell
def _(mo):
    mo.md(r"""
    The further apart the good and bad years are, the more the binomial model understates the chance of many defaults at once, which is exactly the event a lender most needs to plan for.
    """).callout(kind="warn")
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    Defaults are correlated but the average default probability is still 5%.  Is the chance of **no** defaults higher or lower than with independent loans?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Higher.  Correlation fattens both ends: most years are calmer than average and a few are far worse.  With the default settings, move the sliders above and compare.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $X \sim B(n, p)$ needs a **fixed** number of trials, **two** outcomes, a **constant** $p$ and **independent** trials.
    - $P(X = r) = \binom{n}{r} p^r q^{n-r}$: the probability of one sequence times the number of sequences.
    - $\mathbb{E}[X] = np$ and $\text{Var}(X) = npq$.
    - In finance the $n$-step **binomial tree** for option pricing is a binomial distribution of up-moves, and as $n$ grows it converges to the lognormal model behind Black–Scholes.
    - Correlated events, such as defaults, break the independence condition and fatten the tail.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
