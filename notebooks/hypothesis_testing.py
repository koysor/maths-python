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
    # Hypothesis Testing

    Is a coin biased?  Has a new process changed anything?  A **hypothesis test** asks whether data are surprising enough to abandon a default assumption.

    This notebook covers:

    1. The null and alternative hypotheses.
    2. The $p$-value and significance level.
    3. One-tailed and two-tailed tests, and the critical region.
    4. Why the tails must be chosen before seeing the data.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $p$ | Probability that the coin lands heads (the $p$ in "$p$-value" is different, and is explained below) |
    | $H_0$ | Null hypothesis: the default assumption |
    | $H_1$ | Alternative hypothesis: what we suspect instead |
    | $p \ne 0.5$ | $p$ is not equal to 0.5 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Two hypotheses

    We toss a coin and count heads.

    - The **null hypothesis** $H_0$: $p = 0.5$, the coin is fair.
    - The **alternative hypothesis** $H_1$ takes one of three forms, depending on the question:

    | $H_1$ | Question | Name |
    |---|---|---|
    | $p > 0.5$ | Is the coin biased towards heads? | One-tailed (upper) |
    | $p < 0.5$ | Is it biased towards tails? | One-tailed (lower) |
    | $p \ne 0.5$ | Is it biased either way? | Two-tailed |

    We assume $H_0$ is true and ask how surprising the data would then be.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $X$ | Number of heads, a random variable |
    | $n$ | Number of tosses |
    | $k$ | Number of heads actually seen |
    | $X \sim B(n, p)$ | $X$ is distributed as ($\sim$) a binomial: successes in $n$ trials |
    | $P(X \ge k)$ | Probability that $X$ is at least $k$ |
    | $\le$, $\ge$ | Is at most; is at least |
    | $\alpha$ | Significance level (Greek letter alpha) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. The $p$-value and significance level

    Under $H_0$, $X \sim B(n, 0.5)$.  The **$p$-value** is the probability, if $H_0$ is true, of a result at least as extreme as the one seen.  For an upper-tailed test that is $P(X \ge k)$; for a lower-tailed test $P(X \le k)$; for a two-tailed test, twice the smaller of the two (at most 1).

    Before looking at the data we choose a **significance level** $\alpha$, often 5%.  If the $p$-value is at most $\alpha$ we **reject** $H_0$.

    The **critical region** is the set of results that would lead to rejection.  A two-tailed test splits $\alpha$ equally between the two ends.

    ## 3. Try it
    """)
    return


@app.cell
def _(mo):
    tosses_slider = mo.ui.slider(
        5, 100, step=1, value=20, label="Tosses $n$", show_value=True
    )
    heads_slider = mo.ui.slider(
        0, 100, step=1, value=15, label="Heads $k$ (capped at n)", show_value=True
    )
    tail_dropdown = mo.ui.dropdown(
        options=["p > 0.5", "p < 0.5", "p ≠ 0.5"],
        value="p > 0.5",
        label="Alternative hypothesis",
    )
    level_dropdown = mo.ui.dropdown(
        options={"10%": 0.10, "5%": 0.05, "1%": 0.01},
        value="5%",
        label="Significance level",
    )
    return heads_slider, level_dropdown, tail_dropdown, tosses_slider


@app.cell
def _(
    heads_slider,
    level_dropdown,
    mo,
    np,
    plt,
    stats,
    tail_dropdown,
    tosses_slider,
):
    _n = tosses_slider.value
    _k = min(heads_slider.value, _n)
    _alpha = level_dropdown.value
    _tail = tail_dropdown.value
    _x = np.arange(_n + 1)
    _at_least = stats.binom.sf(_x - 1, _n, 0.5)
    _at_most = stats.binom.cdf(_x, _n, 0.5)
    if _tail == "p > 0.5":
        _p_values = _at_least
    elif _tail == "p < 0.5":
        _p_values = _at_most
    else:
        _p_values = np.minimum(1, 2 * np.minimum(_at_least, _at_most))
    _critical = _p_values <= _alpha
    _pmf = stats.binom.pmf(_x, _n, 0.5)

    fig_test, ax_test = plt.subplots(figsize=(8, 3.5))
    ax_test.bar(_x, _pmf, color=np.where(_critical, "C3", "C0"))
    ax_test.axvline(_k, color="black", linestyle="--", label=f"Observed k = {_k}")
    ax_test.set_xlabel("Number of heads")
    ax_test.set_ylabel("Probability if fair")
    ax_test.set_title("Red bars form the critical region")
    ax_test.legend()
    fig_test.tight_layout()

    _region = ", ".join(map(str, _x[_critical])) or "none: too few tosses"
    _verdict = "Reject" if _critical[_k] else "Do not reject"
    mo.show_code(
        mo.vstack(
            [
                mo.hstack([tosses_slider, heads_slider], justify="start"),
                mo.hstack([tail_dropdown, level_dropdown], justify="start"),
                fig_test,
                mo.md(f"""
    $p$-value **{_p_values[_k]:.4f}**: **{_verdict} $H_0$**.

    Critical region: {_region}

    Probability of landing in it with a fair coin: **{_pmf[_critical].sum():.2%}**
    """),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    Because heads come in whole numbers, the chance of falling in the critical region is usually **below** $\alpha$, not equal to it.

    **"Do not reject" is not "accept".**  14 heads in 20 is not enough to reject $p = 0.5$ at 5%, but it is also perfectly consistent with $p = 0.7$.  A test can fail to find evidence without showing that $H_0$ is true.
    """).callout(kind="warn")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Choose the tails before seeing the data

    Suppose you look at the result first, then pick whichever one-tailed test points the same way.  You now reject for extreme results at **either** end, each tested at the full level $\alpha$.
    """)
    return


@app.cell
def _(mo):
    peek_slider = mo.ui.slider(
        10, 1000, step=10, value=100, label="Tosses", show_value=True
    )
    return (peek_slider,)


@app.cell
def _(mo, peek_slider, stats):
    _n = peek_slider.value

    def rejected_share(level):
        """Chance that a fair coin lands in an upper critical region of this level."""
        _cut = int(stats.binom.isf(level, _n, 0.5)) + 1
        return stats.binom.sf(_cut - 1, _n, 0.5)

    mo.show_code(
        mo.vstack(
            [
                peek_slider,
                mo.md(f"""
    | Method, at a nominal 5% | Chance of rejecting a fair coin |
    |---|---|
    | Two-tailed, chosen in advance | {2 * rejected_share(0.025):.2%} |
    | Tail chosen after looking | {2 * rejected_share(0.05):.2%} |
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

    A test gives a $p$-value of 0.03.  Does that mean there is a 3% chance that $H_0$ is true?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    No.  It is the chance of data at least this extreme **if** $H_0$ is true.  The test starts by assuming $H_0$, so it cannot give the probability of $H_0$.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $H_0$ is the default; $H_1$ says what you are looking for.
    - The $p$-value is the chance, under $H_0$, of a result at least as extreme as yours.
    - Reject $H_0$ if the $p$-value is at most $\alpha$; otherwise do not reject it.
    - Choose one or two tails before seeing the data.
    - Next: [errors and power](https://koysor.github.io/maths-python/errors_and_power.html).
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
