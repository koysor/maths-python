import marimo

__generated_with = "0.17.8"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    return mo, np, plt


@app.cell
def _(mo):
    mo.md(r"""
    ### Euler's Number
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $e$ | A special constant, described below |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The number $e$ in mathematics is a fundamental mathematical constant approximately equal to 2.71828.  It is the base of the natural logarithm and the natural exponential function.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | A positive whole number |
    | $\lim_{n \to \infty}$ | Limit: the value approached as $n$ grows without limit |
    | $\to$ | Tends to |
    | $\infty$ | Infinity |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Mathematically, $e$ can be defined as the limit:

    $$e = \lim_{n \to \infty} \left( 1 + \frac{1}{n} \right)^n$$

    The function $y = e^x$ has a slope of 1 at $x = 0$ .
    The gradient of the function $e^x$ is also $e^x$.
    """)
    return


@app.cell
def _(mo):
    n_slider = mo.ui.slider(
        steps=[1, 2, 5, 10, 20, 50, 100, 1_000, 10_000, 100_000, 1_000_000],
        value=1,
        label="$n$",
        show_value=True,
    )
    return (n_slider,)


@app.cell
def _(mo, n_slider, np, plt):
    _n = n_slider.value
    _value = (1 + 1 / _n) ** _n

    _n_values = np.logspace(0, 6, 200)
    _fig, _ax = plt.subplots(figsize=(8, 5))
    _ax.plot(_n_values, (1 + 1 / _n_values) ** _n_values, label=r"$(1 + 1/n)^n$")
    _ax.axhline(np.e, color="grey", linestyle="--", label="$e$")
    _ax.plot(_n, _value, "o", color="red", label=f"$n$ = {_n:,}")
    _ax.set_xscale("log")
    _ax.set_xlabel("$n$ (logarithmic scale)")
    _ax.set_title(r"$(1 + 1/n)^n$ approaching $e$")
    _ax.grid(True)
    _ax.legend(loc="lower right")
    _fig.tight_layout()

    mo.vstack(
        [
            mo.md(r"""
            ### Approaching $e$

            Move the slider to increase $n$ and watch $(1 + 1/n)^n$ get closer to $e$.
            """),
            n_slider,
            mo.md(f"""
            | $n$ | $(1 + 1/n)^n$ | $e - (1 + 1/n)^n$ |
            |---|---|---|
            | {_n:,} | {_value:.8f} | {np.e - _value:.8f} |
            """),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### $x$ against $e^x$
    """)
    return


@app.cell
def _(np, plt):
    # Generate data
    x = np.linspace(-2, 5, 100)
    y = np.exp(x)

    # Create the plot
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y, label="$e^x$")
    ax.set_xlabel("x")
    ax.set_ylabel("$e^x$")
    ax.set_title("Plot of x vs $e^x$")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()

    fig
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Predict, then reveal

    £1 earns 100% interest a year.  Is monthly or continuous compounding worth more, and by roughly how much?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Continuous compounding gives $e$, about £2.72.  Monthly gives $(1 + 1/12)^{12}$, about £2.61, so about 11p less.
    """)}),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
