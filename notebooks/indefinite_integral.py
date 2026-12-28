import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    import sympy as sp
    from scipy.special import erf

    return erf, mo, np, plt, sp


@app.cell
def _(mo):
    mo.md(r"""
    # The Indefinite Integral

    If you know the gradient of a curve at every point, can you recover the curve?  Almost.  The indefinite integral answers this, and it is differentiation run backwards.

    This notebook covers:

    1. Antiderivatives and the constant of integration.
    2. The family of curves with the same gradient.
    3. Standard results, and checking an answer.
    4. Finding the constant from one known point.
    5. Substitution and integration by parts.
    6. Functions with no elementary antiderivative.

    You will need the [derivatives notebook](https://koysor.github.io/maths-python/derivatives.html).  Areas are the subject of the [definite integral notebook](https://koysor.github.io/maths-python/definite_integral.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Undoing differentiation
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$ | The input of a function |
    | $f(x)$ | The function we are integrating, the **integrand** |
    | $F(x)$ | An **antiderivative** of $f$: a function whose derivative is $f$ |
    | $F'(x)$ | The derivative of $F$ |
    | $\int f(x)\,dx$ | **Indefinite integral**: all the antiderivatives of $f$ |
    | $dx$ | Says that $x$ is the variable being integrated |
    | $C$ | **Constant of integration**: any fixed number |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    If $F'(x) = f(x)$, then

    $$\int f(x)\,dx = F(x) + C$$

    The derivative of $x^2$ is $2x$, so $x^2$ is an antiderivative of $2x$.  So are $x^2 + 1$ and $x^2 - 7$, because a constant differentiates to zero.  Writing $+\,C$ covers them all:

    $$\int 2x\,dx = x^2 + C$$

    ## 2. A family of curves

    Changing $C$ slides the curve up or down.  The gradient at any chosen $x$ stays the same, which is why differentiation cannot tell the curves apart.
    """)
    return


@app.cell
def _(mo):
    family_constant = mo.ui.slider(
        -4.0, 4.0, step=0.5, value=0.0, label="Constant C", show_value=True
    )
    family_point = mo.ui.slider(
        -2.0, 2.0, step=0.25, value=1.0, label="Point x", show_value=True
    )
    return family_constant, family_point


@app.cell
def _(family_constant, family_point, mo, np, plt):
    _c = family_constant.value
    _a = family_point.value
    _xs = np.linspace(-2.5, 2.5, 300)
    _near = np.linspace(_a - 0.6, _a + 0.6, 2)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    for _other in range(-4, 5, 2):
        _ax.plot(_xs, _xs**2 + _other, color="grey", alpha=0.35)
        _ax.plot(
            _near,
            _a**2 + _other + 2 * _a * (_near - _a),
            color="darkorange",
            alpha=0.5,
        )
    _ax.plot(_xs, _xs**2 + _c, linewidth=2.5)
    _ax.plot(_a, _a**2 + _c, "ko")
    _ax.plot(_near, _a**2 + _c + 2 * _a * (_near - _a), color="darkorange")
    _ax.set_xlabel("x")
    _ax.set_title("Curves x² + C with their tangents at the chosen x")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([family_constant, family_point], justify="start", wrap=True),
            mo.md(
                f"At $x = {_a}$ every curve has gradient **{2 * _a}**, "
                "whatever the value of $C$."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Standard results
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | A fixed power |
    | $\ne$ | Is not equal to |
    | $e^x$ | The exponential function, with $e$ about 2.71828 |
    | $\ln x$ | Natural logarithm, the inverse of $e^x$ |
    | $\lvert x \rvert$ | Absolute value: the size of $x$, ignoring its sign |
    | $\sin x$, $\cos x$ | Sine and cosine, with $x$ in radians |
    | $a$, $b$ | Constants |
    | $g(x)$ | A second function |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    | $f(x)$ | $\int f(x)\,dx$ |
    |---|---|
    | $x^n$, with $n \ne -1$ | $\frac{x^{n+1}}{n+1} + C$ |
    | $\frac{1}{x}$ | $\ln \lvert x \rvert + C$ |
    | $e^x$ | $e^x + C$ |
    | $\cos x$ | $\sin x + C$ |
    | $\sin x$ | $-\cos x + C$ |

    Constants come outside and sums split apart:

    $$\int \big(a f(x) + b g(x)\big)\,dx$$

    $$= a\int f(x)\,dx + b\int g(x)\,dx$$

    There is **no** such rule for products.  Whatever method you use, you can always check an answer by differentiating it.
    """)
    return


@app.cell
def _(mo):
    check_name = mo.ui.dropdown(
        options=["x³", "1/x", "3x² + 2", "e^(2x)", "x·cos x", "2x·cos(x²)"],
        value="x³",
        label="Integrand",
    )
    return (check_name,)


@app.cell
def _(check_name, mo, sp):
    _x = sp.Symbol("x", positive=True)
    _f = {
        "x³": _x**3,
        "1/x": 1 / _x,
        "3x² + 2": 3 * _x**2 + 2,
        "e^(2x)": sp.exp(2 * _x),
        "x·cos x": _x * sp.cos(_x),
        "2x·cos(x²)": 2 * _x * sp.cos(_x**2),
    }[check_name.value]
    _antiderivative = sp.integrate(_f, _x)
    _back = sp.simplify(sp.diff(_antiderivative, _x))

    mo.vstack(
        [
            check_name,
            mo.md(
                f"Integrate: $F(x) = {sp.latex(_antiderivative, ln_notation=True)} + C$"
            ),
            mo.md(f"Differentiate to check: $F'(x) = {sp.latex(_back)}$"),
            mo.md("Here we take $x$ to be positive, so $\\ln x$ needs no bars."),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Finding the constant

    One known point picks out one curve from the family.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x_1$, $y_1$ | A known point: the curve passes through height $y_1$ at $x_1$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Suppose $F'(x) = 3x^2 - 3$.  Then $F(x) = x^3 - 3x + C$, and putting in the point gives

    $$C = y_1 - (x_1^3 - 3x_1)$$
    """)
    return


@app.cell
def _(mo):
    known_x = mo.ui.slider(
        -2.0, 2.0, step=0.5, value=1.0, label="Point x₁", show_value=True
    )
    known_y = mo.ui.slider(
        -4.0, 4.0, step=0.5, value=2.0, label="Height y₁", show_value=True
    )
    return known_x, known_y


@app.cell
def _(known_x, known_y, mo, np, plt):
    _x1 = known_x.value
    _y1 = known_y.value
    _c = _y1 - (_x1**3 - 3 * _x1)
    _xs = np.linspace(-2.3, 2.3, 300)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_xs, _xs**3 - 3 * _xs + _c, linewidth=2)
    _ax.plot(_x1, _y1, "ko")
    _ax.set_xlabel("x")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([known_x, known_y], justify="start", wrap=True),
            mo.md(f"$C = {_c:g}$"),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Two methods
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $u$, $v$ | New functions of $x$ chosen to simplify the integral |
    | $du$, $dv$ | Their small changes: $du = u'(x)\,dx$, where $u'$ is the derivative of $u$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Substitution** reverses the [chain rule](https://koysor.github.io/maths-python/chain_rule.html).  For $\int 2x\cos(x^2)\,dx$, let $u = x^2$, so $du = 2x\,dx$:

    $$\int \cos u\,du = \sin u + C$$

    $$= \sin(x^2) + C$$

    **Integration by parts** reverses the product rule:

    $$\int u\,dv = uv - \int v\,du$$

    For $\int x e^x\,dx$, take $u = x$ and $dv = e^x\,dx$, so $du = dx$ and $v = e^x$:

    $$\int x e^x\,dx = x e^x - e^x + C$$

    ## 6. No elementary antiderivative
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\pi$ (pi) | About 3.14159 |
    | $\sqrt{\pi}$ | Square root of $\pi$ |
    | $\text{erf}(x)$ | The **error function**, defined so that its derivative is the formula below |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The bell curve $e^{-x^2}$ has an antiderivative, but it cannot be written using powers, roots, exponentials, logarithms and trigonometry.  It is so useful that it has its own name:

    $$\int e^{-x^2}\,dx = \frac{\sqrt{\pi}}{2}\,\text{erf}(x) + C$$

    This function is behind the probabilities of the Normal distribution.
    """)
    return


@app.cell
def _(erf, np, plt):
    _xs = np.linspace(-3, 3, 300)

    _fig, (_top, _bottom) = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
    _top.plot(_xs, np.exp(-(_xs**2)), linewidth=2)
    _top.set_title("Integrand exp(−x²)")
    _bottom.plot(_xs, np.sqrt(np.pi) / 2 * erf(_xs), color="green", linewidth=2)
    _bottom.set_title("The antiderivative with C = 0")
    _bottom.set_xlabel("x")
    _fig.tight_layout()
    _fig
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    Two students integrate $2 \sin x \cos x$.  One gets $\sin^2 x + C$ and the other gets $-\cos^2 x + C$.  Who is right?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    **Both.**  Since $\sin^2 x = -\cos^2 x + 1$, the two answers differ only by a constant, which $C$ absorbs.  Differentiate each to check.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - $\int f(x)\,dx = F(x) + C$ means $F'(x) = f(x)$.
    - The answer is a family of curves, and one known point selects one of them.
    - Always check by differentiating.
    - Substitution reverses the chain rule, and parts reverses the product rule.
    - Some simple functions have no elementary antiderivative.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
