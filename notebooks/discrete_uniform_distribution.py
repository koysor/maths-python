import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    return mo, np, plt


@app.cell
def _(mo):
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (seed_input,)


@app.cell
def _(mo):
    mo.md(r"""
    # The Discrete Uniform Distribution

    The discrete uniform distribution gives **every value in a finite list the same probability**: a fair die, or a raffle ticket drawn at random.

    This notebook covers:

    1. The definition.
    2. The mean and variance.
    3. An interactive simulation.
    4. A worked example: the larger of two dice.
    5. Estimating the largest value from a sample.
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
    | $X$ | A random variable: a number decided by chance |
    | $X \sim D$ | $X$ is distributed as $D$, that is, it follows distribution $D$ |
    | $a$, $b$ | Smallest and largest possible values |
    | $n$ | How many values there are |
    | $x$ | One particular value |
    | $P(X = x)$ | Probability that $X$ equals $x$ |
    | $\ldots$ | And so on, following the same pattern |
    | $U\{a, \ldots, b\}$ | Discrete uniform distribution on the whole numbers $a$ to $b$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Let $X$ take each of the whole numbers $a, a + 1, \ldots, b$ with equal probability.  There are $n = b - a + 1$ of them, so

    $$P(X = x) = \frac{1}{n}, \qquad x = a, a + 1, \ldots, b.$$

    We write $X \sim U\{a, \ldots, b\}$.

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
    | $\sum k^2$ | Sum: add up $k^2$ over the values of $k$ |
    | $\approx$ | Is approximately equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The distribution is symmetric, so the mean is the midpoint.  Using the formula for $\sum k^2$ gives the variance:

    $$\mathbb{E}[X] = \frac{a + b}{2}, \qquad \text{Var}(X) = \frac{n^2 - 1}{12}.$$

    For a fair die, $\mathbb{E}[X] = 3.5$ and $\text{Var}(X) = 35/12 \approx 2.92$.
    """)
    return


@app.cell
def _(mo):
    range_slider = mo.ui.range_slider(
        0, 30, step=1, value=[1, 6], label="Values $a$ to $b$", show_value=True
    )
    rolls_slider = mo.ui.slider(
        steps=[10, 100, 1_000, 10_000, 100_000],
        value=100,
        label="Number of draws",
        show_value=True,
    )
    mo.vstack([mo.md("## 3. Simulating draws"), range_slider, rolls_slider])
    return range_slider, rolls_slider


@app.cell
def _(mo, np, plt, range_slider, rolls_slider, seed_input):
    _a, _b = range_slider.value
    _count = _b - _a + 1
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _draws = _rng.integers(_a, _b, size=rolls_slider.value, endpoint=True)
    _values = np.arange(_a, _b + 1)
    _freq = [(_draws == _v).mean() for _v in _values]

    fig_uniform_draws, ax_draws = plt.subplots(figsize=(8, 4))
    ax_draws.bar(_values, _freq, alpha=0.7, label="Proportion of draws")
    ax_draws.axhline(1 / _count, color="C3", linestyle="--", label="$1/n$")
    ax_draws.set_xlabel("$x$")
    ax_draws.set_ylabel("Proportion")
    ax_draws.set_title(f"$n$ = {_count} equally likely values")
    ax_draws.legend()
    fig_uniform_draws.tight_layout()

    mo.vstack(
        [
            seed_input,
            fig_uniform_draws,
            mo.md(f"""
    | | Theory | Simulation |
    |---|---|---|
    | Mean | {(_a + _b) / 2:.3f} | {_draws.mean():.3f} |
    | Variance | {(_count**2 - 1) / 12:.3f} | {_draws.var():.3f} |
    """),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    With few draws the bars are ragged even though every value is equally likely.  They level out as the number of draws grows.

    ## 4. Worked example: the larger of two dice
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $M$ | The larger of the two scores |
    | $m$ | A particular value of $M$ |
    | $\le$ | Is less than or equal to (at most) |
    | $\sum_{m=1}^{6}$ | Add up the terms for $m = 1, 2, \ldots, 6$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Problem.**  Two fair dice are rolled and $M$ is the larger score.  Find the distribution of $M$ and $\mathbb{E}[M]$.

    **Solution.**  $M \le m$ exactly when both dice are at most $m$, so $P(M \le m) = (m/6)^2$.  Then

    $$P(M = m) = P(M \le m) - P(M \le m - 1) = \frac{m^2 - (m - 1)^2}{36} = \frac{2m - 1}{36}.$$

    So $M$ is *not* uniform, and $\mathbb{E}[M] = \sum_{m=1}^{6} m\,\dfrac{2m - 1}{36} = \dfrac{161}{36} \approx 4.47$.
    """)
    return


@app.cell
def _(mo, np):
    _faces = np.arange(1, 7)
    _larger = np.maximum.outer(_faces, _faces)

    mo.show_code(mo.md(f"""
    Listing all 36 outcomes gives $\\mathbb{{E}}[M]$ = **{_larger.mean():.4f}**
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Estimating the largest value
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $N$ | The unknown largest ticket number |
    | $k$ | Number of tickets seen |
    | $m$ | Largest ticket number seen (a new meaning for $m$) |
    | $\hat{N}$ | A hat marks an estimate: here, of $N$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Tickets are numbered $1$ to $N$, with $N$ unknown.  You see $k$ different tickets, the largest being $m$.  The largest seen can never exceed $N$, so $m$ on its own is too low on average.  An unbiased estimate adds on the average gap between the numbers seen:

    $$\hat{N} = m\left(1 + \frac{1}{k}\right) - 1.$$

    This is the "German tank problem".  Below, $N = 500$ and $k = 10$, repeated 10,000 times.
    """)
    return


@app.cell
def _(mo, np, plt, seed_input):
    _rng = np.random.default_rng(int(seed_input.value or 0))
    largest_seen = np.array(
        [_rng.choice(500, size=10, replace=False).max() + 1 for _ in range(10_000)]
    )
    estimates = largest_seen * (1 + 1 / 10) - 1

    fig_tanks, ax_tanks = plt.subplots(figsize=(8, 4))
    ax_tanks.hist(largest_seen, bins=50, range=(250, 560), alpha=0.6, label="$m$")
    ax_tanks.hist(estimates, bins=50, range=(250, 560), alpha=0.6, label=r"$\hat{N}$")
    ax_tanks.axvline(500, color="C3", linestyle="--", label="True $N$")
    ax_tanks.set_xlabel("Estimate of $N$")
    ax_tanks.set_ylabel("Count")
    ax_tanks.legend()
    fig_tanks.tight_layout()

    mo.show_code(
        mo.vstack(
            [
                seed_input,
                mo.md(
                    f"Average of $m$: **{largest_seen.mean():.1f}**.  "
                    f"Average of $\\hat{{N}}$: **{estimates.mean():.1f}**."
                ),
                fig_tanks,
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

    You roll two dice and keep the larger score.  How much more likely is a 6 than a 1?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Eleven times.  A 6 happens in 11 of the 36 outcomes and a 1 in only one.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $X \sim U\{a, \ldots, b\}$ gives each of $n = b - a + 1$ values probability $1/n$.
    - $\mathbb{E}[X] = (a + b)/2$ and $\text{Var}(X) = (n^2 - 1)/12$.
    - Functions of uniform variables, such as the larger of two dice, need not be uniform.
    - The sample maximum underestimates the true maximum and can be corrected.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
