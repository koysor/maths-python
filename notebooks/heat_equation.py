import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    import sympy as sp
    from scipy.integrate import trapezoid
    from scipy.special import erf

    return erf, mo, np, plt, sp, trapezoid


@app.cell
def _(mo):
    mo.md(r"""
    # Heat Equation

    Hold one end of a cold metal spoon in a hot drink and warmth creeps along it.  The **heat
    equation** says how the temperature changes: heat flows from hot to cold, so sharp
    differences are smoothed out.  It is the standard example of a **partial differential
    equation**, and the same equation describes diffusing chemicals, spreading probability and,
    after a change of variables, option prices.

    In this notebook you will see where it comes from, solve it on a computer (and watch that go
    wrong), solve it exactly with sine waves, and solve it on an endlessly long rod.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$ | Position along the rod |
    | $t$ | Time |
    | $u(x, t)$ | Temperature at position $x$ and time $t$ |
    | $k$ | Diffusivity: a positive constant saying how quickly the material spreads heat |
    | $\frac{\partial u}{\partial t}$ | Partial derivative: the rate of change of $u$ in time, at a fixed position |
    | $\frac{\partial u}{\partial x}$ | The slope of the temperature along the rod, at a fixed time |
    | $\frac{\partial^2 u}{\partial x^2}$ | Second partial derivative: how fast that slope changes, the curvature |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## The equation

    $$\frac{\partial u}{\partial t} = k \frac{\partial^2 u}{\partial x^2}$$

    Read it as **rate of warming = diffusivity × curvature**:

    - In a dip, the curvature is positive, so the temperature **rises**.
    - At a peak, the curvature is negative, so the temperature **falls**.
    - On a straight line, the curvature is zero, so nothing changes, however steep the line is.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $J(x, t)$ | Heat flux: the rate at which heat passes the point $x$, positive to the right |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Where it comes from

    Two facts are enough.  Units are chosen so that temperature measures the heat stored per
    unit length.

    **1. Fourier's law.**  Heat flows downhill in temperature, faster where the slope is steeper:

    $$J = -k \frac{\partial u}{\partial x}$$

    **2. Conservation of heat.**  A short piece of rod warms only if more heat flows in at one
    end than flows out at the other:

    $$\frac{\partial u}{\partial t} = -\frac{\partial J}{\partial x}$$

    Substituting the first into the second gives the heat equation.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\delta x$ | Small distance between neighbouring grid points (delta) |
    | $\delta t$ | Small time step |
    | $u_i^m$ | Temperature at grid point number $i$ after $m$ time steps |
    | $r$ | The mesh ratio $k\,\delta t / \delta x^2$ |
    | $\le$ | Less than or equal to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Solving it step by step

    Chop the rod into points $\delta x$ apart and move time forward in steps of $\delta t$.
    Replacing each derivative by a difference between neighbouring values gives

    $$u_i^{m+1} = u_i^m + r \left( u_{i+1}^m - 2 u_i^m + u_{i-1}^m \right),
    \qquad r = \frac{k\,\delta t}{\delta x^2}$$

    This is the **explicit finite-difference scheme**.  Rearranged, the new value is a weighted
    average: weight $r$ on each neighbour and $1 - 2r$ on the point itself.  Those are only
    sensible weights when none is negative, that is when $r \le \tfrac{1}{2}$.
    """)
    return


@app.cell
def _(mo, np):
    def explicit_scheme(initial, r, steps):
        """Apply the explicit scheme, holding both ends at their starting values."""
        u = initial.copy()
        for _ in range(steps):
            u[1:-1] = u[1:-1] + r * (u[2:] - 2 * u[1:-1] + u[:-2])
        return u

    mo.show_code()
    return (explicit_scheme,)


@app.cell
def _(mo):
    r_slider = mo.ui.slider(
        start=0.1, stop=0.6, step=0.01, value=0.4, label="Mesh ratio r", show_value=True
    )
    steps_slider = mo.ui.slider(
        start=0, stop=400, step=5, value=50, label="Time steps", show_value=True
    )
    return r_slider, steps_slider


@app.cell
def _(explicit_scheme, mo, np, plt, r_slider, steps_slider):
    _x = np.linspace(0, 1, 51)
    _start = np.where((_x > 0.39) & (_x < 0.61), 1.0, 0.0)
    _start[[20, 30]] = 0.5
    _u = explicit_scheme(_start, r_slider.value, steps_slider.value)
    _time = steps_slider.value * r_slider.value * 0.02**2

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_x, _start, color="grey", linestyle=":", label="Start")
    _ax.plot(_x, _u, color="C0", marker="o", markersize=3, label="Scheme")
    _ax.set_ylim(-0.5, 1.5)
    _ax.set_xlabel("Position x")
    _ax.set_ylabel("Temperature u")
    _ax.set_title(f"Time reached: {_time:.4f}")
    _ax.legend()
    _ax.grid(alpha=0.3)

    _verdict = (
        "**Stable:** every new value is a weighted average of old ones."
        if r_slider.value <= 0.5
        else "**Unstable:** errors are multiplied at every step, so take enough steps and "
        "the answer is nonsense."
    )
    mo.vstack(
        [
            mo.hstack([r_slider, steps_slider], justify="start", wrap=True),
            mo.md(
                f"{_verdict}  Largest size of any temperature: "
                f"**{np.abs(_u).max():.3g}**."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Try it.**  Set the mesh ratio to 0.55 and increase the number of steps.  A jagged
    zig-zag appears and grows until it swamps the graph.  The heat equation has not changed:
    the time step is simply too long for the grid.  Halving $\delta x$ forces $\delta t$ to be
    four times smaller.

    The weights $r$, $1 - 2r$ and $r$ are also the chances of a random walker stepping left,
    staying put and stepping right.  The notebook on the
    [transition probability density](https://koysor.github.io/maths-python/transition_probability_density.html)
    turns that walk into the heat equation.
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $n$ | A whole number, 1, 2, 3 and so on, counting half-waves |
    | $\sin$ | The sine function, with angles in radians |
    | $\pi$ | Pi, about 3.14159 |
    | $e$ | Euler's number, about 2.718 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Exact solutions: sine waves

    Take a rod of length 1 with both ends held at temperature 0, and set $k = 1$.  Look for
    solutions in which the shape stays the same and only its height changes (**separation of
    variables**).  They are

    $$u(x, t) = \sin(n \pi x)\, e^{-n^2 \pi^2 t}$$

    Differentiate once in $t$, or twice in $x$: both multiply $u$ by $-n^2 \pi^2$, so the heat
    equation holds.  Both ends stay at 0 because $\sin 0 = \sin n\pi = 0$.

    The decay rate grows with $n^2$: **wiggly shapes disappear much faster than smooth ones.**
    """)
    return


@app.cell
def _(mo):
    mode_slider = mo.ui.slider(
        start=1, stop=8, step=1, value=2, label="Half-waves n", show_value=True
    )
    mode_time = mo.ui.slider(
        start=0.0, stop=0.2, step=0.002, value=0.02, label="Time t", show_value=True
    )
    return mode_slider, mode_time


@app.cell
def _(mo, mode_slider, mode_time, np, plt):
    _x = np.linspace(0, 1, 401)
    _start = np.sin(mode_slider.value * np.pi * _x)
    _factor = np.exp(-((mode_slider.value * np.pi) ** 2) * mode_time.value)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.plot(_x, _start, color="grey", linestyle=":", label="Start")
    _ax.plot(_x, _factor * _start, color="C0", label="Now")
    _ax.set_ylim(-1.1, 1.1)
    _ax.set_xlabel("Position x")
    _ax.set_ylabel("Temperature u")
    _ax.legend(loc="upper right")
    _ax.grid(alpha=0.3)

    mo.vstack(
        [
            mo.hstack([mode_slider, mode_time], justify="start", wrap=True),
            mo.md(f"Fraction of the starting height that is left: **{_factor:.3g}**."),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $u_0(x)$ | The starting temperature, at $t = 0$ |
    | $\sum_{n=1}^{\infty}$ | Sum over $n = 1, 2, 3$ and so on without end (sigma) |
    | $b_n$ | How much of the sine wave with $n$ half-waves the starting shape contains |
    | $\int_0^1 \ldots\, dx$ | Integral: the area under a curve from $x = 0$ to $x = 1$ |
    | $N$ | The number of terms kept when the endless sum is cut short |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Any starting shape: Fourier series

    The heat equation is **linear**: adding two solutions gives another solution.  So split the
    starting shape into sine waves, let each decay at its own rate, and add them up again:

    $$u(x, t) = \sum_{n=1}^{\infty} b_n \sin(n \pi x)\, e^{-n^2 \pi^2 t}$$

    where each amount is

    $$b_n = 2 \int_0^1 u_0(x) \sin(n \pi x)\, dx$$

    This is a **Fourier series**.  A computer keeps only the first $N$ terms.
    """)
    return


@app.cell
def _(mo, np, trapezoid):
    def sine_series(x, initial, terms, t):
        """Sum the first terms of the sine series on a rod with both ends at 0."""
        n = np.arange(1, terms + 1)[:, None]
        waves = np.sin(n * np.pi * x)
        b = 2 * trapezoid(initial * waves, x, axis=1)
        return (b * np.exp(-((n[:, 0] * np.pi) ** 2) * t)) @ waves

    mo.show_code()
    return (sine_series,)


@app.cell
def _(mo):
    shape_dropdown = mo.ui.dropdown(
        options=["Block", "Triangle", "Two humps"],
        value="Block",
        label="Starting shape",
    )
    terms_slider = mo.ui.slider(
        start=1, stop=100, step=1, value=15, label="Terms N", show_value=True
    )
    series_time = mo.ui.slider(
        start=0.0, stop=0.1, step=0.0005, value=0.0, label="Time t", show_value=True
    )
    return series_time, shape_dropdown, terms_slider


@app.cell
def _(mo, np, plt, series_time, shape_dropdown, sine_series, terms_slider):
    _x = np.linspace(0, 1, 2001)
    _shapes = {
        "Block": np.where((_x > 0.3) & (_x < 0.7), 1.0, 0.0),
        "Triangle": 1 - np.abs(2 * _x - 1),
        "Two humps": np.exp(-(((_x - 0.25) / 0.08) ** 2))
        + 0.5 * np.exp(-(((_x - 0.72) / 0.05) ** 2)),
    }
    _start = _shapes[shape_dropdown.value]
    _u = sine_series(_x, _start, terms_slider.value, series_time.value)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_x, _start, color="grey", linestyle=":", label="Start")
    _ax.plot(_x, _u, color="C0", label="Series")
    _ax.set_ylim(-0.3, 1.4)
    _ax.set_xlabel("Position x")
    _ax.set_ylabel("Temperature u")
    _ax.legend(loc="upper right")
    _ax.grid(alpha=0.3)

    mo.vstack(
        [
            mo.hstack(
                [shape_dropdown, terms_slider, series_time],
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
    **What to look for.**  At $t = 0$ the block has ripples beside its jumps.  Adding terms
    makes them narrower but not much lower (the **Gibbs phenomenon**).  Now move the time just
    above 0: the ripples vanish and the corners round off, because the terms with large $n$ die
    almost at once.  **The heat equation smooths any starting shape immediately.**
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\cos$ | The cosine function, with angles in radians |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Change the ends: what happens to the heat?

    So far the ends were held at 0, so heat could leak out of them.  **Insulate** the ends
    instead: nothing flows through them, so $\frac{\partial u}{\partial x} = 0$ there.  Cosine
    waves have this property, and there is now also a constant term, the average temperature,
    which never decays.

    Both rods below start with the same hot block near the left end.
    """)
    return


@app.cell
def _(mo):
    ends_time = mo.ui.slider(
        start=0.0, stop=0.5, step=0.002, value=0.03, label="Time t", show_value=True
    )
    return (ends_time,)


@app.cell
def _(ends_time, mo, np, plt, sine_series, trapezoid):
    _x = np.linspace(0, 1, 2001)
    # The two jumps take the value 1/2, so the area is exactly 0.3.
    _start = np.clip((0.15 - np.abs(_x - 0.25)) / 0.0005 + 0.5, 0, 1)
    _held = sine_series(_x, _start, 80, ends_time.value)

    _n = np.arange(1, 81)[:, None]
    _waves = np.cos(_n * np.pi * _x)
    _a = 2 * trapezoid(_start * _waves, _x, axis=1)
    _decay = np.exp(-((_n[:, 0] * np.pi) ** 2) * ends_time.value)
    _insulated = trapezoid(_start, _x) + (_a * _decay) @ _waves

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_x, _start, color="grey", linestyle=":", label="Start")
    _ax.plot(_x, _held, color="C0", label="Ends held at 0")
    _ax.plot(_x, _insulated, color="C1", linestyle="--", label="Insulated ends")
    _ax.set_ylim(-0.15, 1.25)
    _ax.set_xlabel("Position x")
    _ax.set_ylabel("Temperature u")
    _ax.legend(loc="upper right")
    _ax.grid(alpha=0.3)

    mo.vstack(
        [
            ends_time,
            mo.md(
                "Total heat (area under the curve), starting from 0.300:  "
                f"held ends **{trapezoid(_held, _x):.3f}**, "
                f"insulated ends **{trapezoid(_insulated, _x):.3f}**."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Boundary conditions matter.**  The equation inside the rod is identical, yet one rod
    cools to 0 and the other settles at its average temperature, keeping all its heat.  A
    partial differential equation alone does not fix the answer: you also need the starting
    shape and what happens at the ends.
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $G(x, t)$ | Fundamental solution: the temperature caused by one unit of heat released at $x = 0$ |
    | $\sqrt{\ }$ | Square root |
    | $\mathrm{erf}(z)$ | Error function: $\frac{2}{\sqrt{\pi}} \int_0^z e^{-s^2}\, ds$, rising from $-1$ to $1$ |
    | $\infty$ | Infinity: an integral from $-\infty$ to $\infty$ covers the whole line |
    | $s$ | A stand-in variable used inside an integral |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## An endless rod

    With no ends at all, release one unit of heat at a single point.  It spreads as a bell
    curve, the **fundamental solution**:

    $$G(x, t) = \frac{1}{\sqrt{4 \pi k t}}\, e^{-x^2 / (4kt)}$$

    This is a Normal density with mean 0 and variance $2kt$, so its width grows like
    $\sqrt{t}$.  Any starting shape is a row of such point releases added together:

    $$u(x, t) = \int_{-\infty}^{\infty} G(x - s, t)\, u_0(s)\, ds$$

    For a **step**, hot (1) to the right of 0 and cold (0) to the left, the integral is

    $$u(x, t) = \frac{1}{2} \left( 1 + \mathrm{erf} \left( \frac{x}{\sqrt{4kt}} \right) \right)$$
    """)
    return


@app.cell
def _(mo):
    k_slider = mo.ui.slider(
        start=0.2, stop=2.0, step=0.1, value=1.0, label="Diffusivity k", show_value=True
    )
    line_time = mo.ui.slider(
        start=0.002, stop=0.1, step=0.002, value=0.01, label="Time t", show_value=True
    )
    return k_slider, line_time


@app.cell
def _(erf, k_slider, line_time, mo, np, plt):
    _x = np.linspace(-1.5, 1.5, 601)
    _kt = k_slider.value * line_time.value
    _point = np.exp(-(_x**2) / (4 * _kt)) / np.sqrt(4 * np.pi * _kt)
    _step = 0.5 * (1 + erf(_x / np.sqrt(4 * _kt)))

    _fig, (_left, _right) = plt.subplots(1, 2, figsize=(8, 3.5))
    _left.plot(_x, _point, color="C0")
    _left.set_ylim(0, 1.05 / np.sqrt(4 * np.pi * _kt))
    _left.set_title("Point release")
    _right.plot(_x, np.where(_x > 0, 1.0, 0.0), color="grey", linestyle=":")
    _right.plot(_x, _step, color="C0")
    _right.set_title("Step")
    for _panel in (_left, _right):
        _panel.set_xlabel("Position x")
        _panel.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([k_slider, line_time], justify="start", wrap=True),
            mo.md(
                f"Peak of the point release: **{_point.max():.3f}**.  "
                f"Standard deviation of its spread: **{np.sqrt(2 * _kt):.3f}**.  "
                "The height of the left axis changes to fit the peak."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    Both solutions depend on $x$ and $t$ mainly through $x / \sqrt{t}$: to see the same
    temperature twice as far away, wait **four** times as long.  Doubling $k$ has exactly the
    same effect as doubling $t$, since only the product $kt$ appears.

    We can ask SymPy to check that $G$ satisfies the heat equation.  A result of 0 means the
    two sides are equal everywhere:
    """)
    return


@app.cell
def _(mo, sp):
    _x = sp.symbols("x", real=True)
    _t, _k = sp.symbols("t k", positive=True)
    _G = sp.exp(-(_x**2) / (4 * _k * _t)) / sp.sqrt(4 * sp.pi * _k * _t)
    _residual = sp.simplify(sp.diff(_G, _t) - _k * sp.diff(_G, _x, 2))

    mo.show_code(mo.md(f"Left side minus right side: **{_residual}**"))
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $p(y', t')$ | Probability density of a random quantity being at $y'$ at the later time $t'$ |
    | $B$ | The constant volatility of the random movement |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## The same equation elsewhere

    - **Probability.**  A random walk with no drift has a density satisfying

      $$\frac{\partial p}{\partial t'} = \frac{1}{2} B^2 \frac{\partial^2 p}{\partial y'^2}$$

      which is the heat equation with $k = \tfrac{1}{2} B^2$.  See
      [transition density functions](https://koysor.github.io/maths-python/transition_density_functions.html).

    - **Finance.**  The Black–Scholes equation for an option price can be turned into the heat
      equation by changing variables.  Time runs backwards from the expiry date, so the option's
      payoff plays the part of the starting temperature.
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    A rod with both ends at 0 takes 1 minute for its slowest sine wave to halve.  A second rod
    of the same material is **twice as long**.  How long does its slowest wave take to halve?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    **4 minutes.**  On the longer rod the slowest wave is half as steep and has a quarter of
    the curvature at the same height, so it changes a quarter as fast.  Time scales with the
    **square** of length, which is why a joint of meat twice as thick needs far more than
    twice as long to cook through.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $\frac{\partial u}{\partial t} = k \frac{\partial^2 u}{\partial x^2}$ says that the
      temperature changes in proportion to its curvature.
    - It follows from Fourier's law and conservation of heat.
    - The explicit scheme works only when $r \le \tfrac{1}{2}$.
    - On a finite rod, split the starting shape into waves; the wiggliest die first.
    - On an endless rod, heat spreads as a bell curve whose width grows like $\sqrt{t}$.
    - The starting shape and the boundary conditions are part of the problem.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
