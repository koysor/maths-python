import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    import sympy as sp
    from math import factorial

    return factorial, mo, np, plt, sp


@app.cell
def _(mo):
    mo.md(r"""
    # Taylor and Maclaurin Series

    A calculator can only add, subtract, multiply and divide, yet it gives you sines, logarithms and powers.  The idea behind this is to **replace a difficult function with a polynomial** that behaves like it.  A **Taylor series** builds that polynomial around any chosen point, and a **Maclaurin series** is the special case where the point is zero.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    This notebook covers:

    1. The idea of matching a curve at one point.
    2. Where the coefficients come from.
    3. The standard Maclaurin series.
    4. Taylor series about other points.
    5. How big the error is.
    6. When adding more terms makes things worse.
    7. A series that converges to the wrong answer.
    8. What the series are used for.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. The idea
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$ | The input of a function |
    | $f(x)$ | The function being approximated |
    | $f'(x)$, $f''(x)$ | First derivative (the slope) and second derivative (how the slope changes) |
    | $e^x$ | The exponential function, where $e \approx 2.71828$.  It is its own derivative |
    | $\approx$ | Is approximately equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Suppose all we know about $f(x) = e^x$ is what happens at $x = 0$: its value is 1, its slope is 1 and its second derivative is 1.  We can build polynomials that agree with more and more of this.

    | Polynomial | What it matches at 0 |
    |---|---|
    | $e^x \approx 1$ | The value |
    | $e^x \approx 1 + x$ | The value and the slope (the tangent line) |
    | $e^x \approx 1 + x + \frac{1}{2}x^2$ | The value, the slope and the second derivative |

    Each one stays close to the curve for longer than the one before.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. Where the coefficients come from
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | A whole number: the **degree** (highest power) of a polynomial |
    | $a_0, a_1, a_2, \ldots$ | The coefficients of the polynomial: $a_n$ multiplies $x^n$ |
    | $\ldots$ and $\cdots$ | And so on, following the same pattern |
    | $n!$ | Factorial: $n \times (n-1) \times \cdots \times 1$, with $0! = 1$ |
    | $f^{(n)}(x)$ | The $n$-th derivative of $f$.  The brackets show it is not a power |
    | $P_n(x)$ | The approximating polynomial of degree $n$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Take a general cubic and differentiate it repeatedly:

    $$P_3(x) = a_0 + a_1 x + a_2 x^2 + a_3 x^3$$

    | Derivative | Expression | Value at $x = 0$ |
    |---|---|---|
    | $P_3(x)$ | $a_0 + a_1 x + a_2 x^2 + a_3 x^3$ | $a_0$ |
    | $P_3'(x)$ | $a_1 + 2a_2 x + 3a_3 x^2$ | $a_1$ |
    | $P_3''(x)$ | $2a_2 + 6a_3 x$ | $2! \, a_2$ |
    | $P_3^{(3)}(x)$ | $6a_3$ | $3! \, a_3$ |

    At zero, every term but one vanishes.  For the polynomial to have the same derivatives as $f$ there, we need $n! \, a_n = f^{(n)}(0)$, so

    $$a_n = \frac{f^{(n)}(0)}{n!}.$$

    The factorial is there to cancel the numbers that differentiating $x^n$ brings down.
    """)
    return


@app.cell
def _(mo):
    match_degree = mo.ui.slider(0, 8, value=2, label="Degree", show_value=True)
    return (match_degree,)


@app.cell
def _(factorial, match_degree, mo, np, plt):
    _n = match_degree.value
    _xs = np.linspace(-3, 3, 300)
    _poly = sum(_xs**_k / factorial(_k) for _k in range(_n + 1))

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_xs, np.exp(_xs), linewidth=2, label="$e^x$")
    _ax.plot(
        _xs, _poly, "--", linewidth=2, color="darkorange", label=f"$P_{{{_n}}}(x)$"
    )
    _ax.plot(0, 1, "o", color="black")
    _ax.set_ylim(-3, 12)
    _ax.set_xlabel("$x$")
    _ax.set_title(f"$e^x$ and its degree {_n} polynomial about 0")
    _ax.grid(alpha=0.3)
    _ax.legend()
    _fig.tight_layout()

    _rows = "\n".join(
        f"| {_k} | 1 | {1 if _k <= _n else 0} | {'yes' if _k <= _n else 'no'} |"
        for _k in range(10)
    )

    mo.vstack(
        [
            match_degree,
            _fig,
            mo.md(
                "**Derivatives at zero.**  The polynomial matches exactly as many as its degree allows.\n\n"
                "| Derivative number | $e^x$ | Polynomial | Match? |\n|---|---|---|---|\n"
                + _rows
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Maclaurin series
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\sum_{n=0}^{\infty}$ | Sum: add up the terms for $n = 0, 1, 2$ and so on without end |
    | $\infty$ | Infinity |
    | $\sin x$, $\cos x$ | Sine and cosine, with $x$ measured in **radians** |
    | $\ln x$ | Natural logarithm: the power to which $e$ is raised to give $x$ |
    | $k$ | A fixed power, which need not be a whole number |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Letting the degree grow without limit gives the **Maclaurin series**:

    $$\begin{aligned}
    f(x) &= \sum_{n=0}^{\infty} \frac{f^{(n)}(0)}{n!} x^n \\
    &= f(0) + f'(0)\,x + \frac{f''(0)}{2!}x^2 + \cdots
    \end{aligned}$$

    The equals sign is only true where the series settles down to $f(x)$, which sections 6 and 7 examine.  These are the standard results:

    | Function | Series | Valid for |
    |---|---|---|
    | $e^x$ | $1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots$ | every $x$ |
    | $\sin x$ | $x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots$ | every $x$ |
    | $\cos x$ | $1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$ | every $x$ |
    | $\ln(1+x)$ | $x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$ | $x$ above $-1$, up to and including 1 |
    | $(1+x)^k$ | $1 + kx + \frac{k(k-1)}{2!}x^2 + \cdots$ | $x$ strictly between $-1$ and 1 (every $x$ if $k = 0, 1, 2, \ldots$) |

    **Why does sine have only odd powers?**  The derivatives of $\sin x$ cycle through sine, cosine, minus sine and minus cosine, which at zero are $0, 1, 0, -1$.  Every even-numbered derivative is zero.  Cosine starts one step further round the cycle, so it has only even powers.

    We use $\ln(1+x)$ rather than $\ln x$ because $\ln 0$ does not exist.
    """)
    return


@app.cell
def _(mo, sp):
    symbol_x = sp.Symbol("x")
    sine_series = sp.series(sp.sin(symbol_x), symbol_x, 0, 8).removeO()
    log_series = sp.series(sp.log(1 + symbol_x), symbol_x, 0, 6).removeO()

    mo.show_code(mo.md(f"""
    SymPy finds the same series for us:

    - $\\sin x$ up to degree 7: ${sp.latex(sine_series, order="rev-lex")}$
    - $\\ln(1+x)$ up to degree 5: ${sp.latex(log_series, order="rev-lex")}$
    """))
    return


@app.cell
def _(mo):
    maclaurin_function = mo.ui.dropdown(
        options=["exp", "sin", "cos", "ln(1+x)", "(1+x)^k"],
        value="sin",
        label="Function",
    )
    maclaurin_degree = mo.ui.slider(0, 15, value=3, label="Degree", show_value=True)
    power_k = mo.ui.slider(
        -3.0, 4.0, step=0.5, value=0.5, label="Power k (binomial only)", show_value=True
    )
    return maclaurin_degree, maclaurin_function, power_k


@app.cell
def _(factorial, maclaurin_degree, maclaurin_function, mo, np, plt, power_k):
    _name = maclaurin_function.value
    _n = maclaurin_degree.value
    _k = power_k.value

    if _name == "exp":
        _coeffs = [1 / factorial(_j) for _j in range(_n + 1)]
        _xs = np.linspace(-4, 4, 400)
        _true, _ylim = np.exp(_xs), (-5, 30)
    elif _name == "sin":
        _coeffs = [(0, 1, 0, -1)[_j % 4] / factorial(_j) for _j in range(_n + 1)]
        _xs = np.linspace(-8, 8, 400)
        _true, _ylim = np.sin(_xs), (-3, 3)
    elif _name == "cos":
        _coeffs = [(1, 0, -1, 0)[_j % 4] / factorial(_j) for _j in range(_n + 1)]
        _xs = np.linspace(-8, 8, 400)
        _true, _ylim = np.cos(_xs), (-3, 3)
    elif _name == "ln(1+x)":
        _coeffs = [0.0] + [(-1) ** (_j + 1) / _j for _j in range(1, _n + 1)]
        _xs = np.linspace(-0.95, 2, 400)
        _true, _ylim = np.log1p(_xs), (-3, 3)
    else:
        _coeffs = [1.0]
        for _j in range(1, _n + 1):
            _coeffs.append(_coeffs[-1] * (_k - _j + 1) / _j)
        _xs = np.linspace(-0.95, 2, 400)
        _true, _ylim = (1 + _xs) ** _k, (-3, 10)

    _title = f"(1+x)^{_k:g}" if _name == "(1+x)^k" else f"{_name}(x)"
    if _name == "ln(1+x)":
        _title = "ln(1+x)"

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_xs, _true, linewidth=2, label=_title)
    _ax.plot(
        _xs,
        np.polynomial.polynomial.polyval(_xs, _coeffs),
        "--",
        linewidth=2,
        color="darkorange",
        label=f"Degree {_n} polynomial",
    )
    _ax.set_ylim(*_ylim)
    _ax.set_xlabel("$x$")
    _ax.set_title(f"Maclaurin approximation of {_title}")
    _ax.grid(alpha=0.3)
    _ax.legend()
    _fig.tight_layout()

    mo.vstack(
        [
            mo.md(
                "Raise the degree and watch where the dashed curve improves, and where it does not.  "
                "In the chart, exp(x) means the exponential function."
            ),
            mo.hstack(
                [maclaurin_function, maclaurin_degree, power_k],
                justify="start",
                wrap=True,
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Taylor series
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x_0$ | The **centre**: the point the series is built around |
    | $x - x_0$ | The distance (with sign) from the centre |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Nothing forces us to build the polynomial at zero.  Matching the derivatives at $x_0$ instead gives the **Taylor series**:

    $$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(x_0)}{n!} (x - x_0)^n$$

    Setting $x_0 = 0$ gives back the Maclaurin series.  Moving the centre is useful when you want accuracy near a particular value, or when the function does not exist at zero.  For example, $\ln x$ about $x_0 = 1$ is

    $$\ln x = (x-1) - \frac{(x-1)^2}{2} + \frac{(x-1)^3}{3} - \cdots$$

    which is the series for $\ln(1+x)$ shifted one place to the right.
    """)
    return


@app.cell
def _(mo):
    centre_function = mo.ui.dropdown(
        options=["sin", "exp", "ln"], value="ln", label="Function"
    )
    centre_point = mo.ui.slider(
        0.5, 4.0, step=0.25, value=1.0, label="Centre", show_value=True
    )
    centre_degree = mo.ui.slider(0, 12, value=3, label="Degree", show_value=True)
    return centre_degree, centre_function, centre_point


@app.cell
def _(centre_degree, centre_function, centre_point, factorial, mo, np, plt):
    _name = centre_function.value
    _a = centre_point.value
    _n = centre_degree.value
    _xs = np.linspace(0.05, 8, 400)

    if _name == "sin":
        _coeffs = [np.sin(_a + _j * np.pi / 2) / factorial(_j) for _j in range(_n + 1)]
        _true, _ylim = np.sin(_xs), (-3, 3)
    elif _name == "exp":
        _coeffs = [np.exp(_a) / factorial(_j) for _j in range(_n + 1)]
        _true, _ylim = np.exp(_xs), (-20, 200)
    else:
        _coeffs = [np.log(_a)] + [
            (-1) ** (_j + 1) / (_j * _a**_j) for _j in range(1, _n + 1)
        ]
        _true, _ylim = np.log(_xs), (-3, 4)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_xs, _true, linewidth=2, label=f"{_name}(x)")
    _ax.plot(
        _xs,
        np.polynomial.polynomial.polyval(_xs - _a, _coeffs),
        "--",
        linewidth=2,
        color="darkorange",
        label=f"Degree {_n} polynomial",
    )
    _ax.plot(_a, np.polynomial.polynomial.polyval(0, _coeffs), "o", color="black")
    if _name == "ln":
        _ax.axvspan(
            0, min(2 * _a, 8), color="green", alpha=0.08, label="Series converges"
        )
    _ax.set_xlim(0, 8)
    _ax.set_ylim(*_ylim)
    _ax.set_xlabel("$x$")
    _ax.set_title(f"Taylor approximation of {_name}(x) about {_a:g}")
    _ax.grid(alpha=0.3)
    _ax.legend(loc="upper left")
    _fig.tight_layout()

    mo.vstack(
        [
            mo.md(
                "Move the centre: the region of good accuracy moves with it.  "
                "For the natural logarithm (ln), the shaded region where the series converges also widens."
            ),
            mo.hstack(
                [centre_function, centre_point, centre_degree],
                justify="start",
                wrap=True,
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. How big is the error?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $R_n(x)$ | The **remainder**: the true value minus the degree $n$ polynomial |
    | $c$ | Some unknown number between $x_0$ and $x$ |
    | $\lvert y \rvert$ | Absolute value: the size of $y$, ignoring its sign |
    | $\le$ | Is less than or equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Taylor's theorem** says that if $f$ can be differentiated $n + 1$ times, the error in stopping at degree $n$ is

    $$R_n(x) = f(x) - P_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - x_0)^{n+1}.$$

    This is the **Lagrange form** of the remainder.  It looks like the next term of the series, with the derivative taken at $c$ instead of $x_0$.  We do not know $c$, but if we know the largest size the derivative can be, we have a guaranteed limit on the error.

    **Worked example: estimate $e$.**  Use degree 4 about 0 at $x = 1$:

    $$e \approx 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} = 2.70833\ldots$$

    Every derivative of $e^x$ is $e^x$, and for $c$ between 0 and 1 we have $e^c \le e$, which is less than 3.  So

    $$\lvert R_4(1) \rvert \le \frac{3}{5!} = 0.025.$$

    The actual error is about 0.0099, comfortably inside the guarantee.
    """)
    return


@app.cell
def _(mo):
    error_function = mo.ui.dropdown(
        options=["exp", "sin"], value="exp", label="Function"
    )
    error_x = mo.ui.slider(
        steps=[-3.0, -2.0, -1.0, -0.5, 0.5, 1.0, 2.0, 3.0, 5.0],
        value=1.0,
        label="x",
        show_value=True,
    )
    return error_function, error_x


@app.cell
def _(error_function, error_x, factorial, mo, np, plt):
    _x = error_x.value
    _degrees = np.arange(0, 21)

    if error_function.value == "exp":
        _terms = [_x**_j / factorial(_j) for _j in range(21)]
        _exact = np.exp(_x)
        _largest = np.exp(max(_x, 0))
    else:
        _terms = [(0, 1, 0, -1)[_j % 4] * _x**_j / factorial(_j) for _j in range(21)]
        _exact = np.sin(_x)
        _largest = 1.0

    _errors = np.abs(_exact - np.cumsum(_terms))
    _bounds = np.array(
        [_largest * abs(_x) ** (_j + 1) / factorial(_j + 1) for _j in range(21)]
    )

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.semilogy(_degrees, np.maximum(_errors, 1e-17), "o-", label="Actual error")
    _ax.semilogy(
        _degrees,
        np.maximum(_bounds, 1e-17),
        "s--",
        color="darkorange",
        label="Lagrange bound",
    )
    _ax.set_xticks(_degrees)
    _ax.set_xlabel("Degree $n$")
    _ax.set_ylabel("Size of error (logarithmic scale)")
    _ax.set_title(
        f"Error of the Maclaurin polynomial for {error_function.value}(x) at x = {_x:g}"
    )
    _ax.grid(alpha=0.3)
    _ax.legend()
    _fig.tight_layout()

    mo.vstack(
        [
            mo.md(
                "The factorial in the denominator eventually beats any power, so the error falls towards zero, "
                "but a larger distance from the centre needs a higher degree.  Very small errors level off "
                "near $10^{-16}$: that is the computer's rounding, not the mathematics."
            ),
            mo.hstack([error_function, error_x], justify="start", wrap=True),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    The function $f(x) = \dfrac{1}{1 + x^2}$ is smooth for every real number: no gaps, jumps or spikes.  For which values of $x$ do you think its Maclaurin series works?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Only for $x$ strictly between $-1$ and 1, even though the function itself is perfectly well behaved outside that range.  Section 6 shows this and explains why.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. When more terms make it worse
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $R$ | **Radius of convergence**: how far from the centre the series works.  Not the same as the remainder $R_n$ |
    | $i$ | The imaginary unit, a number with $i^2 = -1$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A series **converges** if its partial sums $P_n(x)$ settle towards a single value as $n$ grows, and **diverges** if they do not.  A Taylor series converges when $\lvert x - x_0 \rvert$ is less than $R$ and diverges when it is greater than $R$.  Exactly at distance $R$, it can go either way.

    For $\ln(1+x)$ and for $\dfrac{1}{1+x^2} = 1 - x^2 + x^4 - x^6 + \cdots$, the radius is $R = 1$.

    - $\ln(1+x)$ has an obvious reason: the function breaks down at $x = -1$, one unit from the centre.
    - $\dfrac{1}{1+x^2}$ breaks down where $1 + x^2 = 0$, that is at $x = i$ and $x = -i$.  Neither is a real number, but both are one unit from zero in the complex plane, and that is enough to limit the series on the real line.
    """)
    return


@app.cell
def _(mo):
    diverge_function = mo.ui.dropdown(
        options=["ln(1+x)", "1/(1+x^2)"], value="ln(1+x)", label="Function"
    )
    diverge_x = mo.ui.slider(0.1, 2.0, step=0.1, value=0.8, label="x", show_value=True)
    diverge_degree = mo.ui.slider(1, 30, value=8, label="Degree", show_value=True)
    return diverge_degree, diverge_function, diverge_x


@app.cell
def _(diverge_degree, diverge_function, diverge_x, mo, np, plt):
    _x = diverge_x.value
    _n = diverge_degree.value
    _xs = np.linspace(0, 2, 300)

    if diverge_function.value == "ln(1+x)":
        _coeffs = np.array([0.0] + [(-1) ** (_j + 1) / _j for _j in range(1, 31)])
        _function = np.log1p
    else:
        _coeffs = np.array([(1, 0, -1, 0)[_j % 4] for _j in range(31)], dtype=float)

        def _function(t):
            return 1 / (1 + t**2)

    _sums = np.cumsum(_coeffs * _x ** np.arange(31))

    _fig, (_left, _right) = plt.subplots(1, 2, figsize=(8, 4))
    _left.plot(_xs, _function(_xs), linewidth=2, label="Function")
    _left.plot(
        _xs,
        np.polynomial.polynomial.polyval(_xs, _coeffs[: _n + 1]),
        "--",
        color="darkorange",
        linewidth=2,
        label=f"Degree {_n}",
    )
    _left.axvline(1, color="grey", linestyle=":", label="Radius of convergence")
    _left.axvline(_x, color="black", linewidth=0.8)
    _left.set_ylim(-1, 2)
    _left.set_xlabel("$x$")
    _left.set_title("Curve and polynomial")
    _left.legend(fontsize=8)

    _right.plot(np.arange(31), _sums, ".-", color="darkorange", label="Partial sums")
    _right.axhline(_function(_x), linestyle="--", label="True value")
    if _x > 1.01:
        _right.set_yscale("symlog")  # the sums grow too fast for a linear axis
    _right.set_xlabel("Degree")
    _right.set_title(f"Partial sums at x = {_x:g}")
    _right.legend(fontsize=8)
    _fig.tight_layout()

    if _x < 0.99:
        _verdict = "inside the radius, so the partial sums settle on the true value."
    elif _x > 1.01:
        _verdict = (
            "outside the radius, so the partial sums swing further and further away."
        )
    elif diverge_function.value == "ln(1+x)":
        _verdict = "on the boundary.  This series still converges, but very slowly."
    else:
        _verdict = "on the boundary.  The partial sums jump between 1 and 0 for ever."

    mo.vstack(
        [
            mo.hstack(
                [diverge_function, diverge_x, diverge_degree],
                justify="start",
                wrap=True,
            ),
            _fig,
            mo.md(f"At $x = {_x:g}$ we are {_verdict}"),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 7. A series that converges to the wrong answer
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Define $f(x) = e^{-1/x^2}$ away from zero, and $f(0) = 0$.  This curve is so flat at the origin that **every** derivative there is zero.  Its Maclaurin series is therefore $0 + 0 + 0 + \cdots$, which converges for every $x$, but equals $f(x)$ only at $x = 0$.

    So converging is not enough.  A series equals its function only where the remainder $R_n(x)$ tends to zero.
    """)
    return


@app.cell
def _(np, plt):
    _xs = np.linspace(-3, 3, 600)
    _ys = np.exp(-1 / np.where(_xs == 0, 1e-12, _xs**2))

    _fig, _ax = plt.subplots(figsize=(8, 3))
    _ax.plot(_xs, _ys, linewidth=2, label="The function")
    _ax.plot(
        _xs,
        np.zeros_like(_xs),
        "--",
        linewidth=2,
        color="darkorange",
        label="Its Maclaurin series",
    )
    _ax.set_xlabel("$x$")
    _ax.set_title("A smooth function that its Maclaurin series misses")
    _ax.grid(alpha=0.3)
    _ax.legend()
    _fig.tight_layout()
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 8. What the series are used for
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\theta$ (theta) | An angle in radians |
    | $\tan \theta$ | Tangent: $\sin \theta$ divided by $\cos \theta$ |
    | $\lim_{x \to 0}$ | Limit: the value approached as $x$ gets close to 0 |
    | $\to$ | Tends to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Small-angle approximations

    Keeping only the first terms gives, for small $\theta$:

    $$\sin\theta \approx \theta, \qquad \cos\theta \approx 1 - \frac{\theta^2}{2}, \qquad \tan\theta \approx \theta.$$

    The first of these turns the equation of a swinging pendulum into one that can be solved exactly.
    """)
    return


@app.cell
def _(mo, np):
    _rows = "\n".join(
        f"| {_t} | {np.sin(_t):.5f} | {_t:.5f} | {np.cos(_t):.5f} | {1 - _t**2 / 2:.5f} |"
        for _t in (0.01, 0.1, 0.5, 1.0)
    )
    mo.md(
        "| $\\theta$ | $\\sin\\theta$ | $\\theta$ | $\\cos\\theta$ | $1 - \\theta^2/2$ |\n"
        "|---|---|---|---|---|\n" + _rows
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Limits

    Putting $x = 0$ into $\dfrac{\sin x}{x}$ gives the meaningless $\dfrac{0}{0}$.  Replace the sine by its series and the problem disappears:

    $$\frac{\sin x}{x} = 1 - \frac{x^2}{3!} + \frac{x^4}{5!} - \cdots$$

    so

    $$\lim_{x \to 0} \frac{\sin x}{x} = 1.$$

    ### Euler's formula

    Put $x = i\theta$ into the series for $e^x$, use $i^2 = -1$, and collect the terms with and without $i$:

    $$\begin{aligned}
    e^{i\theta} &= \left(1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \cdots\right) \\
    &\quad + i\left(\theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \cdots\right) \\
    &= \cos\theta + i\sin\theta.
    \end{aligned}$$

    The two brackets are exactly the series for cosine and sine.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - A Taylor polynomial matches a function's value and derivatives at a centre $x_0$.  A Maclaurin series is the case $x_0 = 0$.
    - Each coefficient is $\dfrac{f^{(n)}(x_0)}{n!}$.
    - Accuracy is best near the centre, and the Lagrange remainder puts a limit on the error.
    - A series may only work within its radius of convergence, and in rare cases converges to something other than the function.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
