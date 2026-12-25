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
    # The Lognormal Distribution
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $Y$ | A random variable: a number decided by chance |
    | $\ln x$ | Natural logarithm: the power to which $e$ must be raised to give $x$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    A positive random variable $Y$ is **lognormal** when its logarithm $\ln Y$ is Normally distributed.  Take logs and you are back on familiar ground; exponentiate a Normal and you get a lognormal.

    Lognormal variables are never negative and are skewed to the right, which makes them a natural model for share prices, incomes and other quantities that grow by percentages rather than by fixed amounts.  The Black–Scholes model assumes the future share price is lognormal.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\sigma^2$ | Variance of $\ln Y$ (sigma is a Greek letter) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    This notebook covers:

    1. The definition and the density.
    2. Why the mean is larger than the median.
    3. An interactive chart showing the mode, median and mean.
    4. Probabilities by "take logs, then standardise".
    5. A worked share-price example.
    6. Where the $\tfrac{1}{2}\sigma^2$ in Black–Scholes comes from.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Definition and density
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\mu$, $\sigma$ | Mean and standard deviation of $\ln Y$ (Greek letters mu and sigma) |
    | $\mathcal{N}(\mu, \sigma^2)$ | Normal distribution with mean $\mu$ and variance $\sigma^2$ |
    | $\sim$ | Is distributed as |
    | $\mathrm{LogN}(\mu, \sigma^2)$ | Lognormal distribution |
    | $\iff$ | If and only if: each statement implies the other |
    | $e^x$, $\exp(x)$ | Euler's number $e \approx 2.71828$ raised to the power $x$ |
    | $\approx$ | Is approximately equal to |
    | $f(y)$ | Probability density at the value $y$ |
    | $\pi$ | Pi, about 3.14159 |
    | $\sqrt{x}$ | Square root of $x$ |
    | $>$ | Is greater than |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    $$\ln Y \sim \mathcal{N}(\mu, \sigma^2) \quad\iff\quad Y = e^{X} \text{ with } X \sim \mathcal{N}(\mu, \sigma^2)$$

    We write $Y \sim \mathrm{LogN}(\mu, \sigma^2)$.  Note carefully that $\mu$ and $\sigma^2$ are the mean and variance of $\ln Y$, **not** of $Y$ itself.

    Changing variables from $x = \ln y$ to $y$ gives the density

    $$f(y) = \frac{1}{y\,\sigma\sqrt{2\pi}} \exp\!\left(-\frac{(\ln y - \mu)^2}{2\sigma^2}\right), \qquad y > 0.$$

    The extra factor $1/y$ comes from $\dfrac{dx}{dy} = \dfrac{1}{y}$.  It is what squashes the left side of the curve against zero and stretches out the right tail.

    In SciPy the lognormal is `stats.lognorm(s=sigma, scale=np.exp(mu))`.  The code checks the formula against it and confirms the area is 1.
    """)
    return


@app.cell
def _(mo, np, stats):
    def lognormal_pdf(y, mu, sigma):
        """Lognormal density, written straight from the formula."""
        return np.exp(-((np.log(y) - mu) ** 2) / (2 * sigma**2)) / (
            y * sigma * np.sqrt(2 * np.pi)
        )

    _y = np.linspace(0.001, 60, 200_001)
    _formula = lognormal_pdf(_y, 0.5, 0.6)
    _scipy = stats.lognorm(s=0.6, scale=np.exp(0.5)).pdf(_y)

    mo.show_code(mo.md(f"""
    For $\\mathrm{{LogN}}(0.5, 0.6^2)$:

    - Matches `scipy.stats.lognorm.pdf`: **{np.allclose(_formula, _scipy)}**
    - Area under the curve from 0 to 60: **{np.trapezoid(_formula, _y):.6f}**
    """))
    return (lognormal_pdf,)


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. Median, mean and mode
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\mathbb{E}[Y]$ | Expectation: the long-run average of $Y$ |
    | $\text{Var}(Y)$ | Variance: the average squared distance from the mean |
    | $<$ | Is less than |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Because $\ln$ is increasing, it keeps the order of values, so the median of $Y$ is $e$ raised to the median of $\ln Y$:

    $$\text{median}(Y) = e^{\mu}.$$

    The mean is a different story.  Exponentiating stretches large values more than it shrinks small ones, so the right tail pulls the mean up:

    $$\mathbb{E}[Y] = e^{\mu + \frac{1}{2}\sigma^2}, \qquad \text{Var}(Y) = e^{2\mu + \sigma^2}\left(e^{\sigma^2} - 1\right).$$

    The peak of the density, the mode, is at $e^{\mu - \sigma^2}$.  So for every lognormal

    $$\text{mode} < \text{median} < \text{mean},$$

    and the gaps grow with $\sigma$.  The mean formula follows from the moment generating function of the Normal, $\mathbb{E}[e^{X}] = e^{\mu + \frac{1}{2}\sigma^2}$.  The code checks all three formulas against 5,000 simulated values.
    """)
    return


@app.cell
def _(mo, np, seed_input):
    rng_lognormal = np.random.default_rng(int(seed_input.value or 0))
    sim_mu, sim_sigma = 0.5, 0.6
    simulated_y = np.exp(rng_lognormal.normal(sim_mu, sim_sigma, size=5000))

    mo.show_code(
        mo.vstack(
            [
                seed_input,
                mo.md(f"""
    | $\\mathrm{{LogN}}(0.5, 0.6^2)$ | Formula | Simulated |
    |---|---|---|
    | Median $e^\\mu$ | {np.exp(sim_mu):.3f} | {np.median(simulated_y):.3f} |
    | Mean $e^{{\\mu + \\sigma^2/2}}$ | {np.exp(sim_mu + sim_sigma**2 / 2):.3f} | {simulated_y.mean():.3f} |
    | Variance | {np.exp(2 * sim_mu + sim_sigma**2) * (np.exp(sim_sigma**2) - 1):.3f} | {simulated_y.var():.3f} |
    """),
            ]
        )
    )
    return


@app.cell
def _(mo):
    mu_slider = mo.ui.slider(
        -1.0, 1.0, step=0.1, value=0.0, label="$\\mu$ (mean of $\\ln Y$)"
    )
    sigma_slider = mo.ui.slider(
        0.1, 1.5, step=0.05, value=0.5, label="$\\sigma$ (sd of $\\ln Y$)"
    )

    mo.vstack(
        [
            mo.md(r"""
    ## 3. Exploring the distribution

    Changing $\mu$ rescales the curve: every value of $Y$ is multiplied by $e^{\mu}$.  Changing $\sigma$ changes the shape: small $\sigma$ gives a nearly symmetric bell, large $\sigma$ a sharp peak near zero and a long right tail.  Watch the mode, median and mean separate as $\sigma$ grows.
    """),
            mo.hstack([mu_slider, sigma_slider], justify="start"),
        ]
    )
    return mu_slider, sigma_slider


@app.cell
def _(lognormal_pdf, mu_slider, np, plt, sigma_slider):
    chart_mu = mu_slider.value
    chart_sigma = sigma_slider.value
    chart_mode = np.exp(chart_mu - chart_sigma**2)
    chart_median = np.exp(chart_mu)
    chart_mean = np.exp(chart_mu + chart_sigma**2 / 2)

    _upper = np.exp(chart_mu + 3 * chart_sigma)
    _y = np.linspace(_upper / 2000, _upper, 1000)

    fig_lognormal, ax_lognormal = plt.subplots(figsize=(8, 4))
    ax_lognormal.plot(_y, lognormal_pdf(_y, chart_mu, chart_sigma), color="C0")
    for _value, _name, _colour in [
        (chart_mode, "Mode", "C2"),
        (chart_median, "Median", "C1"),
        (chart_mean, "Mean", "C3"),
    ]:
        ax_lognormal.axvline(
            _value, color=_colour, linestyle="--", label=f"{_name} = {_value:.3f}"
        )
    ax_lognormal.set_xlabel("$y$")
    ax_lognormal.set_ylabel("Density $f(y)$")
    ax_lognormal.set_title(
        f"$Y \\sim \\mathrm{{LogN}}({chart_mu:.1f}, {chart_sigma:.2f}^2)$"
    )
    ax_lognormal.grid(True, alpha=0.3)
    ax_lognormal.legend()
    fig_lognormal.tight_layout()

    fig_lognormal
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. Probabilities: take logs, then standardise
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $P(Y \le y)$ | Probability that $Y$ is at most $y$ |
    | $\le$ | Is less than or equal to (at most) |
    | $\Phi(x)$ | Probability that a standard Normal value is at most $x$ (Greek capital phi) |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    There is no need for a new table of probabilities.  Since $\ln$ is increasing, $Y \le y$ exactly when $\ln Y \le \ln y$, so

    $$P(Y \le y) = P(\ln Y \le \ln y) = \Phi\!\left(\frac{\ln y - \mu}{\sigma}\right),$$

    where $\Phi$ is the standard Normal cumulative distribution function.  Every lognormal probability is a Normal probability in disguise.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Worked example: a share price in one year
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $S_0$, $S_1$ | Share price today and in one year |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Problem.**  A share costs $S_0 = 50$ today.  Its price $S_1$ in one year satisfies

    $$\ln\frac{S_1}{S_0} \sim \mathcal{N}(0.05,\ 0.25^2).$$

    Find the median and mean of $S_1$, and the probability that it ends above 60.

    **Solution.**  $\ln S_1 = \ln 50 + \ln(S_1/S_0)$, so $\ln S_1 \sim \mathcal{N}(\ln 50 + 0.05,\ 0.25^2)$.

    - Median: $50\,e^{0.05} \approx 52.56$.
    - Mean: $50\,e^{0.05 + \frac{1}{2}(0.25)^2} = 50\,e^{0.08125} \approx 54.23$.
    - $P(S_1 > 60) = 1 - \Phi\!\left(\dfrac{\ln(60/50) - 0.05}{0.25}\right) = 1 - \Phi(0.529) \approx 0.298.$
    """)
    return


@app.cell
def _(mo, np, stats):
    share_s0 = 50.0
    share_mu, share_sigma = 0.05, 0.25
    share_z = (np.log(60 / share_s0) - share_mu) / share_sigma
    share_prob_above = 1 - stats.norm.cdf(share_z)

    _share_dist = stats.lognorm(s=share_sigma, scale=share_s0 * np.exp(share_mu))

    mo.show_code(mo.md(f"""
    - Median: **{share_s0 * np.exp(share_mu):.2f}**; mean: **{share_s0 * np.exp(share_mu + share_sigma**2 / 2):.2f}**
    - $z = $ **{share_z:.4f}**, so $P(S_1 > 60) =$ **{share_prob_above:.4f}**
    - Same answer from `scipy.stats.lognorm`: **{_share_dist.sf(60):.4f}**
    """))
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. The $\tfrac{1}{2}\sigma^2$ in Black–Scholes
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $r$ | Risk-free interest rate |
    | $\sigma$ | Volatility of the share price |
    | $T$ | Time to expiry, in years |
    | $S_T$ | Share price at expiry |
    | $K$ | Strike price of the option |
    | $d_{1,2}$ | The two numbers $d_1$ and $d_2$: take $+$ for $d_1$, $-$ for $d_2$ |
    | $\pm$ | Plus or minus |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    In the Black–Scholes model, with risk-free rate $r$, volatility $\sigma$ and time to expiry $T$, the share price at expiry is lognormal under the risk-neutral measure:

    $$\ln S_T \sim \mathcal{N}\!\left(\ln S_0 + \left(r - \tfrac{1}{2}\sigma^2\right)T,\ \sigma^2 T\right).$$

    Apply the mean formula from section 2:

    $$\mathbb{E}[S_T] = \exp\!\left(\ln S_0 + \left(r - \tfrac{1}{2}\sigma^2\right)T + \tfrac{1}{2}\sigma^2 T\right) = S_0\,e^{rT}.$$

    The $-\tfrac{1}{2}\sigma^2 T$ in the log-mean exactly cancels the $+\tfrac{1}{2}\sigma^2 T$ that the lognormal mean adds, so the share grows on average at the risk-free rate, as it must.  The median, $S_0\,e^{(r - \frac{1}{2}\sigma^2)T}$, sits below the mean.

    The same term appears in the Black–Scholes formula:

    $$d_{1,2} = \frac{\ln(S_0/K) + \left(r \pm \tfrac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}},$$

    where $K$ is the strike, and the risk-neutral probability that a call finishes in the money is $P(S_T > K) = \Phi(d_2)$, which is section 4's "take logs, then standardise" applied to $S_T$.
    """)
    return


@app.cell
def _(mo):
    strike_slider = mo.ui.slider(
        60, 140, step=5, value=105, label="Strike $K$", show_value=True
    )
    bs_vol_slider = mo.ui.slider(
        0.05, 0.8, step=0.05, value=0.2, label=r"Volatility $\sigma$", show_value=True
    )
    bs_rate_slider = mo.ui.slider(
        0.0, 0.10, step=0.01, value=0.04, label="Rate $r$", show_value=True
    )
    expiry_slider = mo.ui.slider(
        0.25, 5.0, step=0.25, value=1.0, label="Expiry $T$ (years)", show_value=True
    )
    return bs_rate_slider, bs_vol_slider, expiry_slider, strike_slider


@app.cell
def _(bs_rate_slider, bs_vol_slider, expiry_slider, mo, np, plt, stats, strike_slider):
    _s0, _strike = 100.0, strike_slider.value
    _rate, _vol, _expiry = (
        bs_rate_slider.value,
        bs_vol_slider.value,
        expiry_slider.value,
    )
    _log_mean = np.log(_s0) + (_rate - 0.5 * _vol**2) * _expiry
    _spread = _vol * np.sqrt(_expiry)
    _d2 = (_log_mean - np.log(_strike)) / _spread
    _terminal = stats.lognorm(s=_spread, scale=np.exp(_log_mean))
    _mean = _s0 * np.exp(_rate * _expiry)
    _x = np.linspace(1, 300, 600)

    fig_terminal, ax_terminal = plt.subplots(figsize=(8, 3.5))
    ax_terminal.plot(_x, _terminal.pdf(_x))
    ax_terminal.fill_between(
        _x, _terminal.pdf(_x), where=_x >= _strike, alpha=0.3, label="$S_T > K$"
    )
    ax_terminal.axvline(_mean, color="C3", linestyle="--", label="Mean")
    ax_terminal.axvline(np.exp(_log_mean), color="C1", linestyle=":", label="Median")
    ax_terminal.set_xlabel("$S_T$")
    ax_terminal.legend()
    fig_terminal.tight_layout()

    mo.show_code(
        mo.vstack(
            [
                mo.hstack([strike_slider, bs_vol_slider], justify="start"),
                mo.hstack([bs_rate_slider, expiry_slider], justify="start"),
                mo.md(f"""
    With $S_0 = 100$:

    - $\\mathbb{{E}}[S_T]$ from the lognormal: **{_terminal.mean():.4f}**, and $S_0 e^{{rT}}$ = **{_mean:.4f}**
    - Median of $S_T$: **{_terminal.median():.4f}**
    - $\\Phi(d_2)$ = **{stats.norm.cdf(_d2):.4f}**, and $P(S_T > K)$ from the lognormal = **{_terminal.sf(_strike):.4f}**
    """),
                fig_terminal,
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

    A share price is lognormal.  Is it more likely to finish above or below its mean?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    Below.  The median is less than the mean, so more than half of outcomes lie under the mean.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Summary

    - $Y \sim \mathrm{LogN}(\mu, \sigma^2)$ means $\ln Y \sim \mathcal{N}(\mu, \sigma^2)$; $\mu$ and $\sigma^2$ describe $\ln Y$, not $Y$.
    - Median $e^{\mu}$, mean $e^{\mu + \frac{1}{2}\sigma^2}$, and mode $<$ median $<$ mean.
    - Probabilities: take logs, then standardise, $P(Y \le y) = \Phi\big((\ln y - \mu)/\sigma\big)$.
    - The half-variance gap between the mean and the median is the $\pm\tfrac{1}{2}\sigma^2$ in $d_1$ and $d_2$.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
