import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    import sympy as sp

    return mo, np, plt, sp


@app.cell
def _(mo):
    mo.md(r"""
    # Transition Probability Density

    A particle takes tiny random steps: up, down or nowhere.  Where is it likely to be after thousands of them?  Starting from nothing more than the rule for one step, we can derive the equations that the probabilities must obey, and then solve them.

    This notebook covers:

    1. A random walk with three choices at each step.
    2. How big the steps must be.
    3. Deriving the forward equation.
    4. Deriving the backward equation.
    5. Watching the walk turn into a smooth curve.
    6. Solving the equation by rescaling.

    For applications to particular processes, see the [transition density functions notebook](https://koysor.github.io/maths-python/transition_density_functions.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. A walk with three choices
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $y$, $t$ | Starting position and time |
    | $y'$, $t'$ | Later position and time.  The dash does **not** mean a derivative |
    | $\delta t$ (delta t) | The length of one small time step |
    | $\delta y$ | The size of one small move |
    | $\alpha$ (alpha) | Probability of moving up |
    | $\beta$ (beta) | Probability of moving down |
    | $p(y, t; y', t')$ | **Transition probability density**: probability per unit length of being at $y'$ at time $t'$, having started at $y$ at time $t$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    In each time step $\delta t$ the particle does one of three things:

    | Move | Probability |
    |---|---|
    | Up by $\delta y$ | $\alpha$ |
    | Stay | $1 - \alpha - \beta$ |
    | Down by $\delta y$ | $\beta$ |

    It has no memory: the choice never depends on how it got there.

    ## 2. How big must the steps be?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $q$ | Probability of moving at all, $\alpha + \beta$ |
    | $A$ | **Drift**: average movement per unit time |
    | $B$ | **Diffusion**: size of the random spread; $B^2$ is variance per unit time |
    | $\approx$ | Is approximately equal to |
    | $\sqrt{x}$ | Square root of $x$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    One step has mean $(\alpha - \beta)\,\delta y$.  When $\delta t$ is small its variance is about $q\,\delta y^2$.  For sensible behaviour per unit time we ask that

    $$\frac{(\alpha - \beta)\,\delta y}{\delta t} = A$$

    $$\frac{q\,\delta y^2}{\delta t} \approx B^2$$

    So the step size goes like the **square root** of the time step:

    $$\delta y = B\sqrt{\frac{\delta t}{q}}$$

    Try other powers.  The particle moves $q\,\delta y^2$ worth of variance in each of $1/\delta t$ steps.  The chart takes $\delta y = \delta t^{\,k}$ and shows the variance after one unit of time, with $q = 1$.
    """)
    return


@app.cell
def _(mo):
    scaling_power = mo.ui.slider(
        0.25, 1.0, step=0.05, value=0.5, label="Power k", show_value=True
    )
    return (scaling_power,)


@app.cell
def _(mo, np, plt, scaling_power):
    _k = scaling_power.value
    _steps = np.logspace(-6, -1, 100)
    _variance = _steps ** (2 * _k - 1)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.loglog(_steps, _variance, linewidth=2)
    _ax.set_ylim(1e-6, 1e4)
    _ax.invert_xaxis()
    _ax.set_xlabel("Time step, getting smaller to the right")
    _ax.set_ylabel("Variance after one unit")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    if np.isclose(_k, 0.5):
        _message = (
            "The variance stays **finite and fixed**.  This is the only useful case."
        )
    elif _k < 0.5:
        _message = "The variance **blows up**: the particle flies off."
    else:
        _message = "The variance **dies away**: the randomness disappears."

    mo.vstack([scaling_power, mo.md(_message), _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. The forward equation
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\frac{\partial p}{\partial t'}$ | **Partial derivative**: rate of change of $p$ with $t'$, everything else fixed |
    | $\frac{\partial p}{\partial y'}$, $\frac{\partial^2 p}{\partial y'^2}$ | First and second partial derivatives with respect to $y'$ |
    | $\cdots$ | Smaller terms that we ignore |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    To be at $y'$ at time $t'$, the particle was one step earlier at one of three places.  Keeping the start $(y, t)$ fixed and writing only the end point:

    $$\begin{aligned}
    p(y', t') &= \alpha\, p(y' - \delta y,\ t' - \delta t) \\
    &\quad + (1 - q)\, p(y',\ t' - \delta t) \\
    &\quad + \beta\, p(y' + \delta y,\ t' - \delta t)
    \end{aligned}$$

    Expand each term as a **Taylor series** about $(y', t')$:

    $$\begin{aligned}
    p(y' \mp \delta y,\ t' - \delta t) &\approx p - \delta t \frac{\partial p}{\partial t'} \\
    &\quad \mp \delta y \frac{\partial p}{\partial y'} + \frac{1}{2}\delta y^2 \frac{\partial^2 p}{\partial y'^2}
    \end{aligned}$$

    Put these in.  The lone $p$ on each side cancels, because the three probabilities add to 1:

    $$\begin{aligned}
    0 &= -\delta t \frac{\partial p}{\partial t'} - (\alpha - \beta)\,\delta y \frac{\partial p}{\partial y'} \\
    &\quad + \frac{1}{2} q\, \delta y^2 \frac{\partial^2 p}{\partial y'^2} + \cdots
    \end{aligned}$$

    Divide by $\delta t$ and let it shrink:

    $$\frac{\partial p}{\partial t'} = \frac{1}{2}B^2 \frac{\partial^2 p}{\partial y'^2} - A \frac{\partial p}{\partial y'}$$

    This is the **forward**, or **Fokker–Planck**, equation.

    ## 4. The backward equation

    Now keep the destination fixed and vary the start.  After its **first** step the particle is at one of three places:

    $$\begin{aligned}
    p(y, t) &= \alpha\, p(y + \delta y,\ t + \delta t) \\
    &\quad + (1 - q)\, p(y,\ t + \delta t) \\
    &\quad + \beta\, p(y - \delta y,\ t + \delta t)
    \end{aligned}$$

    The same expansion gives the **backward Kolmogorov** equation:

    $$\frac{\partial p}{\partial t} + \frac{1}{2}B^2 \frac{\partial^2 p}{\partial y^2} + A \frac{\partial p}{\partial y} = 0$$

    The signs differ because one looks ahead from a fixed start and the other looks back from a fixed finish.  Here $A$ and $B$ are constants.  If they depend on position, the forward equation keeps them **inside** its derivatives and the backward equation does not.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. From jumps to a curve
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\tau$ (tau) | The time that passes, $t' - t$ |
    | $n$ | Number of steps, $\tau / \delta t$ |
    | $\mathcal{N}(m, s^2)$ | The Normal distribution with mean $m$ and variance $s^2$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    No simulation is needed.  We can apply the one-step rule $n$ times and get the **exact** probability of every position.  Dividing by $\delta y$ turns a probability into a density, to compare with $\mathcal{N}(y + A\tau,\ B^2\tau)$.

    Increase $n$.  Then set $q = 1$, so the particle may not stay still.
    """)
    return


@app.cell
def _(mo):
    walk_steps = mo.ui.slider(
        steps=[1, 2, 5, 10, 20, 50, 100, 200, 400],
        value=20,
        label="Steps n",
        show_value=True,
    )
    move_chance = mo.ui.slider(
        0.2, 1.0, step=0.1, value=0.6, label="Chance of moving q", show_value=True
    )
    walk_drift = mo.ui.slider(
        -1.0, 1.0, step=0.25, value=0.5, label="Drift A", show_value=True
    )
    walk_spread = mo.ui.slider(
        0.5, 2.0, step=0.25, value=1.0, label="Diffusion B", show_value=True
    )
    walk_time = mo.ui.slider(
        0.5, 4.0, step=0.5, value=1.0, label="Time passed τ", show_value=True
    )
    return move_chance, walk_drift, walk_spread, walk_steps, walk_time


@app.cell
def _(mo, move_chance, np, plt, walk_drift, walk_spread, walk_steps, walk_time):
    _n = walk_steps.value
    _q = move_chance.value
    _a = walk_drift.value
    _b = walk_spread.value
    _tau = walk_time.value
    _dt = _tau / _n
    _dy = _b * np.sqrt(_dt / _q)
    _tilt = _a * _dt / _dy
    _up = (_q + _tilt) / 2
    _down = (_q - _tilt) / 2
    _controls = mo.hstack(
        [walk_steps, move_chance, walk_drift, walk_spread, walk_time],
        justify="start",
        wrap=True,
    )

    if min(_up, _down) < 0:
        _view = mo.vstack(
            [
                _controls,
                mo.md(
                    "With steps this large, the drift would need a **negative "
                    "probability**.  Use more steps."
                ),
            ]
        )
    else:
        # Index 0 is the lowest reachable position, -n moves from the start
        _probability = np.array([1.0])
        for _step in range(_n):
            _probability = np.convolve(_probability, [_down, 1 - _q, _up])
        _positions = np.arange(-_n, _n + 1) * _dy
        _mean = float(np.sum(_positions * _probability))
        _variance = float(np.sum((_positions - _mean) ** 2 * _probability))

        _low = _a * _tau - 4 * _b * np.sqrt(_tau)
        _high = _a * _tau + 4 * _b * np.sqrt(_tau)
        _xs = np.linspace(_low, _high, 400)
        _normal = np.exp(-((_xs - _a * _tau) ** 2) / (2 * _b**2 * _tau))
        _normal = _normal / (_b * np.sqrt(2 * np.pi * _tau))

        _fig, _ax = plt.subplots(figsize=(8, 4))
        _ax.plot(_positions, _probability / _dy, "o", markersize=3, label="Walk")
        _ax.plot(_xs, _normal, label="Normal curve")
        _ax.set_xlim(_low, _high)
        _ax.set_xlabel("Distance moved, y' − y")
        _ax.set_ylabel("Density")
        _ax.legend()
        _fig.tight_layout()

        _view = mo.vstack(
            [
                _controls,
                mo.md(rf"""
    | | Walk | Limit |
    |---|---|---|
    | $\alpha$, $\beta$ | {_up:.3f}, {_down:.3f} | |
    | Mean | {_mean:.4f} | {_a * _tau:.4f} |
    | Variance | {_variance:.4f} | {_b**2 * _tau:.4f} |
    """),
                _fig,
            ]
        )
    _view
    return


@app.cell
def _(mo):
    mo.md(r"""
    With $q = 1$ the dots split into two bands, one at twice the curve and one at zero: after $n$ compulsory moves, only every other position can be reached.  The **average** of neighbouring dots still follows the curve.
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. Solving by rescaling
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\xi$ (xi) | The **similarity variable**: distance moved, measured in units of $\sqrt{\tau}$ |
    | $f(\xi)$ | The shape of the density, to be found |
    | $f'$, $f''$ | First and second derivatives of $f$ |
    | $e^x$ | The exponential function, with $e$ about 2.71828 |
    | $\pi$ (pi) | About 3.14159 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Take $A = 0$.  Time spreads the density out but keeps its shape, so try

    $$p = \frac{1}{\sqrt{\tau}} f(\xi), \qquad \xi = \frac{y' - y}{\sqrt{\tau}}$$

    The forward equation, a partial differential equation, becomes an ordinary one:

    $$B^2 f'' + \xi f' + f = 0$$

    Since $\xi f' + f$ is the derivative of $\xi f$, we can integrate once.  A symmetric bell has $f' = 0$ at $\xi = 0$, so the constant is zero:

    $$B^2 f' + \xi f = 0$$

    Solving this, and choosing the multiple that makes the total probability 1:

    $$f(\xi) = \frac{1}{B\sqrt{2\pi}}\, e^{-\xi^2 / 2B^2}$$

    The walk has produced the Normal distribution.  Drift simply slides it along by $A\tau$.
    """)
    return


@app.cell
def _(np, plt):
    _fig, (_top, _bottom) = plt.subplots(2, 1, figsize=(8, 5.5))
    _ys = np.linspace(-6, 6, 400)
    for _tau, _width in [(0.25, 9), (1.0, 5), (4.0, 2)]:
        _density = np.exp(-(_ys**2) / (2 * _tau)) / np.sqrt(2 * np.pi * _tau)
        _top.plot(_ys, _density, label=f"τ = {_tau}")
        _bottom.plot(
            _ys / np.sqrt(_tau),
            _density * np.sqrt(_tau),
            linewidth=_width,
            alpha=0.6,
        )
    _top.set_title("Three different times")
    _top.set_xlabel("y' − y")
    _top.legend()
    _bottom.set_xlim(-4, 4)
    _bottom.set_title("Rescaled: one curve")
    _bottom.set_xlabel("ξ")
    _fig.tight_layout()
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    SymPy can confirm that, with drift included, this density satisfies both equations.  Each result should be zero.
    """)
    return


@app.cell
def _(mo, sp):
    _y, _t, _y2, _t2, _A = sp.symbols("y t y2 t2 A", real=True)
    _B = sp.symbols("B", positive=True)
    _tau = _t2 - _t
    _p = sp.exp(-((_y2 - _y - _A * _tau) ** 2) / (2 * _B**2 * _tau))
    _p = _p / (_B * sp.sqrt(2 * sp.pi * _tau))

    _forward = (
        sp.diff(_p, _t2) - _B**2 / 2 * sp.diff(_p, _y2, 2) + _A * sp.diff(_p, _y2)
    )
    _backward = sp.diff(_p, _t) + _B**2 / 2 * sp.diff(_p, _y, 2) + _A * sp.diff(_p, _y)

    mo.show_code(
        mo.md(
            f"Forward: **{sp.simplify(_forward / _p)}**.  "
            f"Backward: **{sp.simplify(_backward / _p)}**."
        )
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    You make the time step four times smaller.  By what factor must the move $\delta y$ shrink, and how many times more steps do you take?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    The move halves, because $\delta y$ goes like $\sqrt{\delta t}$, and you take four times as many steps.  The total variance, steps times $q\,\delta y^2$, is unchanged.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - A walk that moves up, down or stays leads to the forward and backward equations through Taylor series.
    - The move size must go like the square root of the time step.
    - The forward equation works in $(y', t')$; the backward equation works in $(y, t)$.
    - With constant drift and diffusion, the solution is a Normal density that widens like $\sqrt{\tau}$.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
