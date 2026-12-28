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
    # Transition Density Functions

    A share price, an interest rate or a speck of dust in water moves at random.  We cannot say where it will be tomorrow, but we can say which places are likely.  A **transition density function** does exactly that: given where something is now, it describes where it may be later.

    This notebook covers:

    1. What a transition density is.
    2. Three random processes, checked by simulation.
    3. How the density spreads over time.
    4. The forward and backward equations it obeys.
    5. Getting there by way of an intermediate time.
    6. The long-run steady state.

    The two equations are derived from a random walk in the [transition probability density notebook](https://koysor.github.io/maths-python/transition_probability_density.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Where will it be?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $y$, $t$ | Position now, and the time now |
    | $y'$, $t'$ | A later position and a later time.  Here the dash does **not** mean a derivative |
    | $p(y, t; y', t')$ | **Transition density**: how likely $y'$ is at time $t'$, starting from $y$ at time $t$ |
    | $a$, $b$ | The ends of a range of positions |
    | $\int_a^b \ldots\,dy'$ | Integral: the area under the curve between $a$ and $b$ (the dots $\ldots$ stand for the function) |
    | $\infty$ | Infinity |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The density is not itself a probability.  Probabilities are **areas** under it.  The chance of being between $a$ and $b$ at time $t'$ is

    $$\int_a^b p(y, t; y', t')\,dy'$$

    It is never negative, and the total area is 1, because the process must be somewhere:

    $$\int_{-\infty}^{\infty} p(y, t; y', t')\,dy' = 1$$

    ## 2. Three random processes
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $dy$, $dt$ | A tiny change in position, over a tiny time |
    | $W_t$, $dW_t$ | **Brownian motion**, and its tiny random change, with mean 0 and variance $dt$ |
    | $A(y)$ | **Drift**: the predictable part of the movement |
    | $B(y)$ | **Diffusion**: the size of the random part |
    | $\mu$ (mu) | A constant drift rate |
    | $\sigma$ (sigma) | A constant volatility |
    | $\gamma$ (gamma) | Speed of pull back towards a long-run level |
    | $\bar{y}$ | The long-run level |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Each process follows a **stochastic differential equation**:

    $$dy = A(y)\,dt + B(y)\,dW_t$$

    | Process | $A(y)$ | $B(y)$ |
    |---|---|---|
    | Brownian motion with drift | $\mu$ | $\sigma$ |
    | Mean-reverting (Ornstein–Uhlenbeck) | $\gamma(\bar{y} - y)$ | $\sigma$ |
    | Geometric Brownian motion | $\mu y$ | $\sigma y$ |

    The first is the basic random walk with a trend.  The second is pulled towards $\bar{y}$, as an interest rate might be.  The third is the usual model of a share price.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\tau$ (tau) | The time that passes, $t' - t$ |
    | $X \sim \mathcal{N}(m, s^2)$ | $X$ follows the Normal distribution with mean $m$ and variance $s^2$ |
    | $\ln y$ | Natural logarithm of $y$ |
    | $e^x$ | The exponential function, with $e$ about 2.71828 |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    For these three the density is known exactly.

    **Brownian motion with drift:**

    $$y' \sim \mathcal{N}(y + \mu\tau,\ \sigma^2\tau)$$

    **Mean-reverting:** also Normal, with

    $$\text{mean} = \bar{y} + (y - \bar{y})e^{-\gamma\tau}$$

    $$\text{variance} = \frac{\sigma^2}{2\gamma}\left(1 - e^{-2\gamma\tau}\right)$$

    **Geometric Brownian motion:** the logarithm is Normal,

    $$\ln y' \sim \mathcal{N}(m, \sigma^2\tau)$$

    $$m = \ln y + (\mu - \tfrac{1}{2}\sigma^2)\tau$$

    Below, the curve is the formula and the bars are 20,000 simulated paths, each built from 200 small random steps.  The simulation does not use the formula.  Change the seed for a fresh set of paths.
    """)
    return


@app.cell
def _(mo):
    process_name = mo.ui.dropdown(
        options=["Brownian motion with drift", "Mean-reverting", "Geometric"],
        value="Brownian motion with drift",
        label="Process",
    )
    start_position = mo.ui.slider(
        0.5, 3.0, step=0.25, value=1.0, label="Start y", show_value=True
    )
    time_passed = mo.ui.slider(
        0.1, 5.0, step=0.1, value=1.0, label="Time passed τ", show_value=True
    )
    drift_rate = mo.ui.slider(
        -0.5, 0.5, step=0.05, value=0.2, label="Drift μ", show_value=True
    )
    volatility = mo.ui.slider(
        0.1, 1.0, step=0.05, value=0.4, label="Volatility σ", show_value=True
    )
    pull_speed = mo.ui.slider(
        0.2, 4.0, step=0.2, value=1.0, label="Pull speed γ", show_value=True
    )
    long_run = mo.ui.slider(
        0.0, 3.0, step=0.25, value=2.0, label="Long-run level ȳ", show_value=True
    )
    seed_input = mo.ui.number(
        start=0, stop=99999, step=1, value=42, label="Random seed"
    )
    return (
        drift_rate,
        long_run,
        process_name,
        pull_speed,
        seed_input,
        start_position,
        time_passed,
        volatility,
    )


@app.cell
def _(
    drift_rate,
    long_run,
    np,
    process_name,
    pull_speed,
    start_position,
    stats,
    volatility,
):
    _mu = drift_rate.value
    _sigma = volatility.value
    _gamma = pull_speed.value
    _level = long_run.value
    _y = start_position.value
    chosen_process = process_name.value

    def drift(y):
        if chosen_process == "Brownian motion with drift":
            return _mu + 0 * y
        if chosen_process == "Mean-reverting":
            return _gamma * (_level - y)
        return _mu * y

    def diffusion(y):
        if chosen_process == "Geometric":
            return _sigma * y
        return _sigma + 0 * y

    def transition(tau, start=_y):
        """The exact distribution of y' after a time tau."""
        if chosen_process == "Brownian motion with drift":
            return stats.norm(start + _mu * tau, _sigma * np.sqrt(tau))
        if chosen_process == "Mean-reverting":
            _mean = _level + (start - _level) * np.exp(-_gamma * tau)
            _var = _sigma**2 / (2 * _gamma) * (1 - np.exp(-2 * _gamma * tau))
            return stats.norm(_mean, np.sqrt(_var))
        return stats.lognorm(
            s=_sigma * np.sqrt(tau),
            scale=start * np.exp((_mu - 0.5 * _sigma**2) * tau),
        )

    return chosen_process, diffusion, drift, transition


@app.cell
def _(
    chosen_process,
    diffusion,
    drift,
    drift_rate,
    long_run,
    mo,
    np,
    plt,
    process_name,
    pull_speed,
    seed_input,
    start_position,
    time_passed,
    transition,
    volatility,
):
    _tau = time_passed.value
    _rng = np.random.default_rng(int(seed_input.value or 0))
    _paths = np.full(20_000, float(start_position.value))
    _dt = _tau / 200
    for _step in range(200):
        _noise = _rng.standard_normal(_paths.size) * np.sqrt(_dt)
        _paths = _paths + drift(_paths) * _dt + diffusion(_paths) * _noise

    _exact = transition(_tau)
    _xs = np.linspace(_exact.ppf(0.001), _exact.ppf(0.999), 400)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.hist(
        _paths,
        bins=60,
        range=(_xs[0], _xs[-1]),
        weights=np.full(_paths.size, 60 / (_paths.size * (_xs[-1] - _xs[0]))),
        alpha=0.35,
        label="Simulated",
    )
    _ax.plot(_xs, _exact.pdf(_xs), linewidth=2, label="Formula")
    _ax.set_xlabel("Later position y'")
    _ax.set_ylabel("Density")
    _ax.legend()
    _fig.tight_layout()

    _controls = [start_position, time_passed, volatility]
    if chosen_process == "Mean-reverting":
        _controls += [pull_speed, long_run]
    else:
        _controls += [drift_rate]

    mo.vstack(
        [
            mo.hstack(
                [process_name, *_controls, seed_input], justify="start", wrap=True
            ),
            mo.md(rf"""
    | | Formula | Simulation |
    |---|---|---|
    | Mean | {_exact.mean():.4f} | {_paths.mean():.4f} |
    | Standard deviation | {_exact.std():.4f} | {_paths.std():.4f} |
    | Chance of ending above the start | {_exact.sf(start_position.value):.4f} | {np.mean(_paths > start_position.value):.4f} |
    """),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Spreading over time

    The controls above also drive the rest of the notebook.  Just after the start the density is a tall narrow spike.  As time passes it spreads out and its centre moves.
    """)
    return


@app.cell
def _(chosen_process, np, plt, transition):
    _times = [0.1, 0.5, 1.0, 2.0, 5.0]
    _low = min(transition(_s).ppf(0.005) for _s in _times)
    _high = max(transition(_s).ppf(0.995) for _s in _times)
    _log = chosen_process == "Geometric"
    _xs = (np.geomspace if _log else np.linspace)(_low, _high, 1500)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    for _s in _times:
        _ax.plot(_xs, transition(_s).pdf(_xs), label=f"τ = {_s}")
    if _log:
        _ax.set_xscale("log")
    _ax.set_xlabel("Later position y'")
    _ax.set_ylabel("Density")
    _ax.legend()
    _fig.tight_layout()
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. The forward and backward equations
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\frac{\partial p}{\partial t'}$ | **Partial derivative**: how fast $p$ changes with $t'$, holding everything else fixed |
    | $\frac{\partial^2}{\partial y'^2}$ | Differentiate twice with respect to $y'$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    You do not need the exact formula to pin down $p$.  It solves a partial differential equation.

    **Forward equation** (Fokker–Planck): start fixed, look at where you go.

    $$\begin{aligned}
    \frac{\partial p}{\partial t'} &= \frac{1}{2}\frac{\partial^2}{\partial y'^2}\big(B(y')^2 p\big) \\
    &\quad - \frac{\partial}{\partial y'}\big(A(y') p\big)
    \end{aligned}$$

    The first term on the right spreads the density out.  The second carries it along.

    **Backward equation** (Kolmogorov): destination fixed, look at where you came from.

    $$\begin{aligned}
    \frac{\partial p}{\partial t} &+ \frac{1}{2}B(y)^2\frac{\partial^2 p}{\partial y^2} \\
    &+ A(y)\frac{\partial p}{\partial y} = 0
    \end{aligned}$$

    The chart computes both sides of the forward equation numerically from the exact density.  They agree when the multiplier is 1.  Change it, so the equation uses the wrong amount of randomness, and they part.  If a mean-reverting process has already settled, the left side is zero.
    """)
    return


@app.cell
def _(mo):
    spread_multiplier = mo.ui.slider(
        0.0,
        2.0,
        step=0.25,
        value=1.0,
        label="Multiplier on the spreading term",
        show_value=True,
    )
    return (spread_multiplier,)


@app.cell
def _(
    chosen_process,
    diffusion,
    drift,
    mo,
    np,
    plt,
    spread_multiplier,
    time_passed,
    transition,
):
    _tau = time_passed.value
    _now = transition(_tau)
    _log = chosen_process == "Geometric"
    _space = np.geomspace if _log else np.linspace
    _ys = _space(_now.ppf(0.001), _now.ppf(0.999), 4001)
    _k = 1e-4
    _left = (transition(_tau + _k).pdf(_ys) - transition(_tau - _k).pdf(_ys)) / (2 * _k)
    _p = _now.pdf(_ys)
    _spread = np.gradient(np.gradient(diffusion(_ys) ** 2 * _p, _ys), _ys) / 2
    _carry = np.gradient(drift(_ys) * _p, _ys)
    _right = spread_multiplier.value * _spread - _carry

    _fig, _ax = plt.subplots(figsize=(8, 4))
    _ax.plot(_ys[2:-2], _left[2:-2], linewidth=5, alpha=0.35, label="Left side")
    _ax.plot(_ys[2:-2], _right[2:-2], "--", color="black", label="Right side")
    _ax.set_xlabel("Later position y'")
    if _log:
        _ax.set_xscale("log")
    # Scale by the individual terms, so that two sides near zero look like zero
    _size = 1.1 * max(
        np.abs(_spread).max() * max(spread_multiplier.value, 1),
        np.abs(_carry).max(),
        np.abs(_left).max(),
        np.abs(_right).max(),
    )
    _ax.set_ylim(-_size, _size)
    _ax.set_ylabel("Rate of change of density")
    _ax.legend()
    _fig.tight_layout()

    mo.vstack([spread_multiplier, _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. By way of somewhere else
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $z$, $s$ | An intermediate position, at an intermediate time $s$ between $t$ and $t'$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    To get from $y$ to $y'$, the process must be **somewhere** at time $s$.  Add up over every possibility.  This is the **Chapman–Kolmogorov** equation:

    $$\begin{aligned}
    &p(y, t; y', t') \\
    &\quad = \int p(y, t; z, s)\,p(z, s; y', t')\,dz
    \end{aligned}$$

    It holds because these processes have no memory: where they go next depends only on where they are.
    """)
    return


@app.cell
def _(mo):
    split_fraction = mo.ui.slider(
        0.1,
        0.9,
        step=0.1,
        value=0.5,
        label="Intermediate time, as a fraction of τ",
        show_value=True,
    )
    return (split_fraction,)


@app.cell
def _(mo, np, split_fraction, stats, time_passed, transition):
    _tau = time_passed.value
    _first = split_fraction.value * _tau
    _target = transition(_tau).median()
    _middle = transition(_first)
    # Equally spaced Normal scores w, each mapped to an intermediate position z
    _ws = np.linspace(-6, 6, 4001)
    _zs = _middle.ppf(stats.norm.cdf(_ws))
    _onward = transition(_tau - _first, start=_zs).pdf(_target)
    _via = float(np.trapezoid(stats.norm.pdf(_ws) * _onward, _ws))

    mo.vstack(
        [
            split_fraction,
            mo.md(
                f"Density at $y' = {_target:.3f}$: direct "
                f"**{transition(_tau).pdf(_target):.5f}**, "
                f"by way of time $s$ **{_via:.5f}**."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. The long run
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $p_\infty(y')$ | The **steady state**: the density after a very long time |
    | $\to$ | Tends to |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    For the mean-reverting process, the factor $e^{-\gamma\tau} \to 0$ as $\tau \to \infty$.  The starting point is forgotten and the density settles:

    $$p_\infty(y') \text{ is } \mathcal{N}\left(\bar{y},\ \frac{\sigma^2}{2\gamma}\right)$$

    The pull inwards balances the random spreading outwards.  Brownian motion, with or without drift, has no steady state: it keeps spreading for ever.
    """)
    return


@app.cell
def _(long_run, np, plt, pull_speed, start_position, stats, volatility):
    _level = long_run.value
    _sd = volatility.value / np.sqrt(2 * pull_speed.value)
    _xs = np.linspace(_level - 4 * _sd, _level + 4 * _sd, 400)

    _fig, _ax = plt.subplots(figsize=(8, 4))
    for _s in [0.5, 1, 3]:
        _decay = np.exp(-pull_speed.value * _s)
        _mean = _level + (start_position.value - _level) * _decay
        _ax.plot(
            _xs,
            stats.norm.pdf(_xs, _mean, _sd * np.sqrt(1 - _decay**2)),
            label=f"τ = {_s}",
        )
    _ax.plot(_xs, stats.norm.pdf(_xs, _level, _sd), "k--", label="Steady state")
    _ax.set_title("Mean-reverting process settling down")
    _ax.set_xlabel("Later position y'")
    _ax.legend()
    _fig.tight_layout()
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    These ideas price options: the value of a contract is an average of what it pays, weighted by a transition density and discounted to today.  See the [lognormal distribution notebook](https://koysor.github.io/maths-python/lognormal_distribution.html) for the share price case.
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    For Brownian motion, if you wait four times as long, how much wider does the density become?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    **Twice** as wide.  The variance $\sigma^2\tau$ grows in proportion to time, so the standard deviation grows with its square root.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - $p(y, t; y', t')$ describes where a random process may be later; probabilities are areas under it.
    - Simple processes have exact Normal or lognormal densities.
    - The density solves a forward equation in $(y', t')$ and a backward equation in $(y, t)$.
    - Intermediate positions can be added up to get from start to finish.
    - A mean-reverting process settles to a steady state.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
