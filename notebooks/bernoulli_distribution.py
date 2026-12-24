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
    # The Bernoulli Distribution

    The Bernoulli distribution describes **one** yes-or-no trial: a single coin toss, or whether one borrower defaults this year.  It is the simplest random variable that is still random, and the building block of the binomial and geometric distributions.

    This notebook covers:

    1. The definition and probability formula.
    2. The mean and variance, and how they depend on $p$.
    3. Simulating trials and watching the sample proportion settle down.
    4. Adding trials together to get a binomial count.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Definition

    $X$ takes the value 1 ("success") with probability $p$ and 0 ("failure") with probability $q = 1 - p$.  We write $X \sim \mathrm{Ber}(p)$, and

    $$P(X = x) = p^x (1 - p)^{1 - x}, \qquad x \in \{0, 1\}.$$

    Putting $x = 1$ gives $p$, and $x = 0$ gives $1 - p$.

    ## 2. Mean and variance

    Because $X$ is 0 or 1, $X^2 = X$.  So

    $$\mathbb{E}[X] = 1 \cdot p + 0 \cdot q = p, \qquad \text{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2 = p - p^2 = pq.$$

    The mean of an indicator is a probability, a fact used throughout probability and option pricing.
    """)
    return


@app.cell
def _(mo):
    p_slider = mo.ui.slider(
        0.01, 0.99, step=0.01, value=0.3, label="Success probability $p$"
    )
    p_slider
    return (p_slider,)


@app.cell
def _(np, p_slider, plt):
    _p = p_slider.value
    _grid = np.linspace(0, 1, 200)

    fig_bernoulli, (ax_pmf, ax_var) = plt.subplots(1, 2, figsize=(8, 3.5))
    ax_pmf.bar([0, 1], [1 - _p, _p], width=0.4, color="C0")
    ax_pmf.set_xticks([0, 1])
    ax_pmf.set_ylim(0, 1)
    ax_pmf.set_xlabel("$x$")
    ax_pmf.set_ylabel("$P(X = x)$")
    ax_pmf.set_title(f"Ber({_p:.2f})")

    ax_var.plot(_grid, _grid * (1 - _grid))
    ax_var.plot(_p, _p * (1 - _p), "o", color="C3")
    ax_var.set_xlabel("$p$")
    ax_var.set_title(f"Variance $pq$ = {_p * (1 - _p):.4f}")
    ax_var.grid(True, alpha=0.3)
    fig_bernoulli.tight_layout()

    fig_bernoulli
    return


@app.cell
def _(mo):
    mo.md(r"""
    The variance is largest, at 0.25, when $p = 0.5$: that is when the outcome is hardest to predict.  It falls to zero as $p$ approaches 0 or 1.

    ## 3. Simulating trials

    The proportion of successes is the average of the draws, so it should approach $p$ as the number of trials grows.  This is the **law of large numbers**.
    """)
    return


@app.cell
def _(mo, np, p_slider, plt):
    _rng = np.random.default_rng(42)
    draws = (_rng.random(5000) < p_slider.value).astype(int)
    _trials = np.arange(1, draws.size + 1)
    running_proportion = np.cumsum(draws) / _trials

    fig_running, ax_running = plt.subplots(figsize=(8, 4))
    ax_running.plot(_trials, running_proportion, label="Proportion of successes")
    ax_running.axhline(p_slider.value, color="C3", linestyle="--", label="$p$")
    ax_running.set_xscale("log")
    ax_running.set_xlabel("Number of trials (logarithmic scale)")
    ax_running.set_ylim(0, 1)
    ax_running.set_title("The sample proportion settles towards $p$")
    ax_running.grid(True, alpha=0.3)
    ax_running.legend()
    fig_running.tight_layout()

    mo.show_code(fig_running)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. From Bernoulli to binomial

    Add up $n$ **independent** $\mathrm{Ber}(p)$ variables and you get the number of successes, which is $B(n, p)$.  Means add, and independent variances add, giving $np$ and $npq$.
    """)
    return


@app.cell
def _(mo, np, stats):
    _rng = np.random.default_rng(1)
    _trials = _rng.random((100_000, 10)) < 0.3
    success_counts = _trials.sum(axis=1)

    _rows = "\n".join(
        f"| {_r} | {(success_counts == _r).mean():.4f} | {stats.binom.pmf(_r, 10, 0.3):.4f} |"
        for _r in range(7)
    )
    mo.show_code(
        mo.md(
            "Sums of 10 trials with $p = 0.3$, over 100,000 repeats:\n\n"
            "| $r$ | Simulated | $B(10, 0.3)$ |\n|---|---|---|\n" + _rows
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $X \sim \mathrm{Ber}(p)$ is 1 with probability $p$ and 0 otherwise.
    - $\mathbb{E}[X] = p$ and $\text{Var}(X) = pq$, largest at $p = 0.5$.
    - A sum of independent Bernoulli trials with the same $p$ is binomial.
    - A default indicator in credit risk, and a single up-or-down step of a binomial tree, are Bernoulli variables.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
