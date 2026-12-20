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
    # The Lognormal Distribution

    A positive random variable $Y$ is **lognormal** when its logarithm $\ln Y$ is Normally distributed.  Take logs and you are back on familiar ground; exponentiate a Normal and you get a lognormal.

    Lognormal variables are never negative and are skewed to the right, which makes them a natural model for share prices, incomes and other quantities that grow by percentages rather than by fixed amounts.  The Black–Scholes model assumes the future share price is lognormal.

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
def _(mo, np):
    rng_lognormal = np.random.default_rng(42)
    sim_mu, sim_sigma = 0.5, 0.6
    simulated_y = np.exp(rng_lognormal.normal(sim_mu, sim_sigma, size=5000))

    mo.show_code(mo.md(f"""
    | $\\mathrm{{LogN}}(0.5, 0.6^2)$ | Formula | Simulated |
    |---|---|---|
    | Median $e^\\mu$ | {np.exp(sim_mu):.3f} | {np.median(simulated_y):.3f} |
    | Mean $e^{{\\mu + \\sigma^2/2}}$ | {np.exp(sim_mu + sim_sigma**2 / 2):.3f} | {simulated_y.mean():.3f} |
    | Variance | {np.exp(2 * sim_mu + sim_sigma**2) * (np.exp(sim_sigma**2) - 1):.3f} | {simulated_y.var():.3f} |
    """))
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

    There is no need for a new table of probabilities.  Since $\ln$ is increasing, $Y \le y$ exactly when $\ln Y \le \ln y$, so

    $$P(Y \le y) = P(\ln Y \le \ln y) = \Phi\!\left(\frac{\ln y - \mu}{\sigma}\right),$$

    where $\Phi$ is the standard Normal cumulative distribution function.  Every lognormal probability is a Normal probability in disguise.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Worked example: a share price in one year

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
def _(mo, np, stats):
    bs_s0, bs_strike, bs_rate, bs_vol, bs_expiry = 100.0, 105.0, 0.04, 0.2, 1.0
    bs_d2 = (np.log(bs_s0 / bs_strike) + (bs_rate - 0.5 * bs_vol**2) * bs_expiry) / (
        bs_vol * np.sqrt(bs_expiry)
    )

    _log_mean = np.log(bs_s0) + (bs_rate - 0.5 * bs_vol**2) * bs_expiry
    _terminal = stats.lognorm(s=bs_vol * np.sqrt(bs_expiry), scale=np.exp(_log_mean))

    mo.show_code(mo.md(f"""
    With $S_0 = 100$, $K = 105$, $r = 4\\%$, $\\sigma = 20\\%$ and $T = 1$:

    - $\\mathbb{{E}}[S_T]$ from the lognormal: **{_terminal.mean():.4f}**, and $S_0 e^{{rT}}$ = **{bs_s0 * np.exp(bs_rate * bs_expiry):.4f}**
    - Median of $S_T$: **{_terminal.median():.4f}**
    - $\\Phi(d_2)$ = **{stats.norm.cdf(bs_d2):.4f}**, and $P(S_T > K)$ from the lognormal = **{_terminal.sf(bs_strike):.4f}**
    """))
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
