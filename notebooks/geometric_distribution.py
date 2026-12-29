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
    # The Geometric Distribution

    The geometric distribution counts **how many trials it takes to get the first success**: rolls of a die until the first six, or years until a borrower first defaults.

    This notebook covers:

    1. The probability formula and its assumptions.
    2. The mean and variance.
    3. An interactive chart.
    4. The memoryless property.
    5. A worked example.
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
    | $X$ | A random variable: here, the trial on which the first success occurs |
    | $X \sim D$ | $X$ is distributed as $D$, that is, it follows distribution $D$ |
    | $\mathrm{Geo}(p)$ | Geometric distribution with success probability $p$ |
    | $p$, $q = 1 - p$ | Probabilities of success and failure on one trial |
    | $r$ | A particular trial number |
    | $P(X = r)$ | Probability that $X$ equals $r$ |
    | $\ldots$ | And so on, following the same pattern |
    | $\le$ | Is less than or equal to (at most) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Run independent trials, each succeeding with the same probability $p$, and let $X$ be the number of the trial on which the first success occurs.  We write $X \sim \mathrm{Geo}(p)$.  To get $X = r$ we need $r - 1$ failures and then a success:

    $$P(X = r) = q^{r - 1} p, \qquad r = 1, 2, 3, \ldots, \qquad q = 1 - p.$$

    Needing more than $r$ trials means the first $r$ all failed, so

    $$P(X > r) = q^r, \qquad P(X \le r) = 1 - q^r.$$

    Some books count the *failures* before the first success instead, which is $X - 1$.  NumPy and SciPy count trials, as here.

    ## 2. Mean and variance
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
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    $$\mathbb{E}[X] = \frac{1}{p}, \qquad \text{Var}(X) = \frac{q}{p^2}.$$

    A one-in-six event takes six trials on average.
    """)
    return


@app.cell
def _(mo):
    p_slider = mo.ui.slider(
        0.05, 0.95, step=0.01, value=0.2, label="Success probability $p$"
    )
    mo.vstack([mo.md("## 3. Exploring the distribution"), p_slider])
    return (p_slider,)


@app.cell
def _(mo, np, p_slider, plt, stats, seed_input):
    _p = p_slider.value
    _r = np.arange(1, 31)

    fig_geometric, ax_geometric = plt.subplots(figsize=(8, 4))
    ax_geometric.bar(_r, stats.geom.pmf(_r, _p), alpha=0.7, label="$P(X = r)$")
    ax_geometric.axvline(
        1 / _p, color="C3", linestyle="--", label=f"Mean $1/p$ = {1 / _p:.2f}"
    )
    ax_geometric.set_xlabel("Trial of first success $r$")
    ax_geometric.set_ylabel("Probability")
    ax_geometric.set_title(f"Geo({_p:.2f})")
    ax_geometric.grid(True, alpha=0.3)
    ax_geometric.legend()
    fig_geometric.tight_layout()

    _rng = np.random.default_rng(int(seed_input.value or 0))
    _sample = _rng.geometric(_p, size=100_000)

    mo.vstack(
        [
            seed_input,
            fig_geometric,
            mo.md(f"""
    | | Theory | 100,000 simulations |
    |---|---|---|
    | Mean | {1 / _p:.3f} | {_sample.mean():.3f} |
    | Variance | {(1 - _p) / _p**2:.3f} | {_sample.var():.3f} |
    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    The bars shrink by the same factor $q$ each time, so the most likely value is always $r = 1$, even when the mean is large.

    ## 4. The memoryless property
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $s$, $t$ | Numbers of trials |
    | $P(A \mid B)$ | Probability of $A$ given that $B$ has happened |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Suppose you have already had $s$ failures.  The chance of needing more than $t$ *further* trials is

    $$P(X > s + t \mid X > s) = \frac{q^{s + t}}{q^s} = q^t = P(X > t).$$

    The past does not matter: a die is never "due" a six.  The geometric distribution is the only discrete distribution on $1, 2, 3, \ldots$ with this property.  Its continuous counterpart is the exponential distribution.
    """)
    return


@app.cell
def _(mo):
    waited_slider = mo.ui.slider(
        0, 20, step=1, value=5, label="Failures already seen $s$", show_value=True
    )
    waited_slider
    return (waited_slider,)


@app.cell
def _(np, p_slider, plt, stats, waited_slider):
    _p = p_slider.value
    _s = waited_slider.value
    _r = np.arange(1, 41)
    _t = np.arange(1, 21)

    fig_memory, (ax_before, ax_after) = plt.subplots(1, 2, figsize=(8, 3.5))
    ax_before.bar(_r, stats.geom.pmf(_r, _p), color=np.where(_r > _s, "C0", "0.8"))
    ax_before.set_title(f"From the start: blue is $X > {_s}$")
    ax_before.set_xlabel("$r$")
    _left = stats.geom.pmf(_s + _t, _p) / stats.geom.sf(_s, _p)
    ax_after.bar(_t, _left, label=f"Given {_s} failures")
    ax_after.plot(_t, stats.geom.pmf(_t, _p), "o", color="C3", label="Fresh start")
    ax_after.set_title("Further trials needed $t$")
    ax_after.set_xlabel("$t$")
    ax_after.legend()
    fig_memory.tight_layout()

    fig_memory
    return


@app.cell
def _(mo, np, seed_input):
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _waits = _rng.geometric(1 / 6, size=200_000)
    _rows = "\n".join(
        f"| {_s} | {(_waits[_waits > _s] > _s + 4).mean():.4f} |"
        for _s in [0, 3, 6, 12]
    )

    mo.show_code(
        mo.vstack(
            [
                seed_input,
                mo.md(
                    f"Waiting for a six.  In theory $P(X > 4) = (5/6)^4 = {(5 / 6) ** 4:.4f}$, "
                    "however many failures came first:\n\n"
                    "| Failures so far $s$ | Simulated $P(X > s + 4 \\mid X > s)$ |\n|---|---|\n"
                    + _rows
                ),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Worked example: how many attempts for 95% confidence?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | Number of calls |
    | $\ge$ | Is greater than or equal to (at least) |
    | $\ln x$ | Natural logarithm: the power to which $e$ must be raised to give $x$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Problem.**  A sales call succeeds with probability 0.1, independently each time.  How many calls are needed to be at least 95% sure of one success?

    **Solution.**  We need $P(X \le n) \ge 0.95$, that is $1 - 0.9^n \ge 0.95$, so $0.9^n \le 0.05$.  Take logs, remembering that $\ln 0.9$ is negative, which reverses the inequality:

    $$n \ge \frac{\ln 0.05}{\ln 0.9} = 28.43\ldots$$

    So **29 calls** are needed, nearly three times the mean of 10.
    """)
    return


@app.cell
def _(mo, stats):
    mo.show_code(mo.md(f"""
    Check: $P(X \\le 28)$ = **{stats.geom.cdf(28, 0.1):.4f}** and $P(X \\le 29)$ = **{stats.geom.cdf(29, 0.1):.4f}**
    """))
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    You have rolled a die 10 times without a six.  On average, how many more rolls will you need?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Six, exactly as at the start.  The geometric distribution is memoryless.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $X \sim \mathrm{Geo}(p)$ is the trial number of the first success: $P(X = r) = q^{r-1}p$.
    - $P(X > r) = q^r$, the quickest route to most questions.
    - $\mathbb{E}[X] = 1/p$ and $\text{Var}(X) = q/p^2$.
    - It is memoryless: past failures do not change what happens next.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
