# Notation guide

Every mathematical symbol used in [maths-python](https://github.com/koysor/maths-python) and [quant-finance](https://github.com/koysor/quant-finance), plus the notation of the private study notes that sit alongside them, with what each symbol means.  Where one symbol has several meanings, or one idea has several symbols, the [Overloaded symbols](#overloaded-symbols) section says which to read where.

**How to read the tables.**  The *Used in* column says which public repo uses the symbol: **MP** is maths-python, **QF** is quant-finance.  A dash means the symbol appears only in the private notes.  The *Meaning* column gives the usual meaning; *Notes* gives alternatives and traps.

**Keeping it current.**  This guide must be checked on every code change in maths-python, quant-finance or the private notes.  When a change adds a symbol, drops the last use of one, or gives a symbol a new meaning, update the table here in the same piece of work.  See the "Notation guide" section of each repo's `CLAUDE.md`.

## Contents

- [Writing maths](#writing-maths)
- [General and set notation](#general-and-set-notation)
- [Algebra, functions and logarithms](#algebra-functions-and-logarithms)
- [Calculus](#calculus)
- [Linear algebra](#linear-algebra)
- [Probability and statistics](#probability-and-statistics)
- [Time series and econometrics](#time-series-and-econometrics)
- [Stochastic calculus](#stochastic-calculus)
- [Options, pricing and Greeks](#options-pricing-and-greeks)
- [Volatility surfaces](#volatility-surfaces)
- [Interest rates and fixed income](#interest-rates-and-fixed-income)
- [Portfolio theory and risk](#portfolio-theory-and-risk)
- [Numerical methods](#numerical-methods)
- [Machine learning](#machine-learning)
- [Overloaded symbols](#overloaded-symbols)
- [Differences between repos](#differences-between-repos)

## Writing maths

| Where | Inline | Display |
|---|---|---|
| Streamlit pages (MP, QF apps) | `$...$` in `st.markdown`, or `st.latex(r"...")` | `$$...$$` or `st.latex` |
| marimo and Jupyter notebooks | `$...$` | `$$...$$` |
| quant-finance library docs (Zensical/MathJax) and docstrings | `\( ... \)` | `\[ ... \]` |
| This guide (GitHub Markdown) | `$...$` | `$$...$$` |

Units (years, continuously compounded decimal rates, annualised volatility) and the scaling of the Greeks are defined in quant-finance's [Conventions](https://github.com/koysor/quant-finance/blob/main/docs/conventions.md) page; this guide does not repeat them.

## General and set notation

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$ | Natural numbers, integers, rationals, reals, complex numbers | MP | $\mathbb{Q}$ also names the risk-neutral measure; see [Overloaded symbols](#overloaded-symbols) |
| $\mathbb{R}^n$ | $n$-dimensional real vectors | MP | |
| $x \in A$, $x \notin A$ | $x$ is (is not) an element of $A$ | MP | |
| $A \cup B$, $A \cap B$, $A \subset B$ | Union, intersection, subset | — | |
| $A'$ | Complement of event $A$ | — | Also the transpose of a matrix; see [Linear algebra](#linear-algebra) |
| $\emptyset$, $\mathcal{S}$ | Empty set; sample space | — | $\mathcal{S}$ is also a state space in reinforcement learning |
| $\lbrace 2, 4, 6 \rbrace$ | The set with the members listed | — | |
| $(a, b)$, $[a, b]$, $[a, b)$ | Open, closed and half-open intervals | — | $\infty$ always takes a round bracket, as in $[0, \infty)$ |
| $\overline{\mathbb{Q}}$ | Irrational numbers: the reals that are not rational | — | A bar also marks a complex conjugate $\bar{z}$ or a sample mean $\bar{x}$ |
| $\forall$, $\exists$ | For all, there exists | — | |
| $\Rightarrow$, $\Longrightarrow$, $\iff$ | Implies, if and only if | MP, QF | $\Longrightarrow$ is the same as $\Rightarrow$, written long between displayed steps |
| $\longrightarrow$, $\xrightarrow{n \to \infty}$ | Leads to; tends to, under the condition written over the arrow | MP | |
| $\mapsto$ | Maps to, as in $\mathbf{x} \mapsto A\mathbf{x}$ | — | |
| s.t. | Such that | — | |
| $\approx$, $\propto$, $\equiv$ | Approximately equal, proportional to, identically equal / equivalent | MP, QF | |
| $\neq$ | Not equal to | MP | |
| $\pm$ | Plus or minus: $2 \pm 3i$ is the pair $2 + 3i$ and $2 - 3i$ | MP, QF | In a formula such as $(A \pm B)_{ij} = a_{ij} \pm b_{ij}$, read it once with each sign |
| $\cdot$ | Multiplication of numbers | MP | Between vectors it is the dot product; see [Linear algebra](#linear-algebra) |
| $\dots$, $\ldots$, $\cdots$ | And so on, continuing the pattern | MP, QF | $\cdots$ is centred, for use between operators: $1 + 2 + \cdots + n$ |
| $\ll$, $\gg$ | Much less than, much greater than | — | |
| $\infty$ | Infinity | MP, QF | |
| $x \to a$ | $x$ tends to $a$: gets arbitrarily close without reaching it | MP | $x \to \infty$: $x$ grows without bound |
| $^\circ$ | Degrees, $180^\circ = \pi$ radians | — | |
| $\sum$, $\prod$ | Sum, product | MP, QF | |
| $n!$, $\binom{n}{k}$ | Factorial; binomial coefficient, $\frac{n!}{k!(n-k)!}$ | MP, QF | |
| $(-1)^n$ | A sign that alternates with $n$ | — | |
| $\lvert x \rvert$ | Absolute value | MP, QF | |
| $\lfloor x \rfloor$, $\lceil x \rceil$ | Floor, ceiling | — | |
| $\max$, $\min$, $\arg\max$, $\arg\min$, $\sup$, $\inf$ | Maximum, minimum, the argument achieving them, supremum, infimum | MP, QF | |
| $x^+$, $(x)^+$ | $\max(x, 0)$ | — | Payoffs are usually written with $\max$ in QF |
| $x^*$ | Optimal value of $x$ | QF | $w^*$ is the optimal weight |
| $a \bmod n$ | Remainder after dividing $a$ by $n$ | — | |
| $\begin{cases} \ldots \end{cases}$ | Piecewise definition: use the line whose condition holds | MP | |
| $\underbrace{\ldots}_{\text{label}}$ | A brace naming the term above it | MP | |

## Algebra, functions and logarithms

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $f(x)$, $g(x)$ | Functions of $x$ | MP, QF | |
| $f^{-1}$ | Inverse function | — | Not $1/f$ |
| $f \circ g$, $fg(x)$ | Composition, $f(g(x))$ | — | $fg$ is the A Level form: apply $g$ first |
| $e$ | Euler's number, $2.71828\ldots$ | MP, QF | |
| $\exp(x)$ | $e^x$ | MP, QF | |
| $\ln x$ | Natural logarithm (base $e$) | MP, QF | |
| $\log x$, $\log_b x$ | Logarithm; to base $b$ | MP | Unsubscripted $\log$ means $\ln$ in the finance material |
| $i$ | Imaginary unit, $i^2 = -1$ | MP | Also an index; see [Overloaded symbols](#overloaded-symbols) |
| $z = a + bi$, $\bar{z}$, $\lvert z \rvert$ | Complex number, its conjugate, its modulus | MP | |
| $\arg z$; $z = re^{i\theta}$ | Argument of $z$; polar form with modulus $r$ and argument $\theta$ | — | $r$ is not a rate here; $e^{i\theta} = \cos\theta + i\sin\theta$ |
| $\alpha \pm i\beta$ | A complex-conjugate pair, real part $\alpha$, imaginary part $\beta$ | — | Roots of a real auxiliary equation come in such pairs |
| $\sin, \cos, \tan, \sec, \mathrm{cosec}, \cot$ | Trigonometric functions | MP | $\sin^2 x$ means $(\sin x)^2$; the exception is $\sin^{-1} x$ |
| $\arcsin, \arctan$, $\sin^{-1}$ | Inverse trigonometric functions | — | $\sin^{-1}x$ means $\arcsin x$, not $1/\sin x$ |
| $\sinh, \cosh, \tanh$ | Hyperbolic functions | — | |
| $R\sin(x + \alpha)$ | Harmonic form of $a\sin x + b\cos x$: amplitude $R = \sqrt{a^2 + b^2}$, phase angle $\alpha$ | — | |
| $\pi$ | $3.14159\ldots$ | MP, QF | Also a policy in reinforcement learning |
| $a, b, c$ | Coefficients of a polynomial, e.g. $ax^2 + bx + c$ | MP | |
| $\deg(p)$ | Degree of a polynomial, its highest power | — | |
| $F(x, y) = 0$ | Implicit equation of a curve | — | |
| $a^x$, $a$ | Exponential with constant base $a$ | — | $\frac{d}{dx}a^x = a^x \ln a$ |
| $C$ | Constant of integration | MP | Also a call price; see [Overloaded symbols](#overloaded-symbols) |
| $c_1$, $c_2$ | Constants of integration, when there are several | — | |
| $A$, $B$, $C$, $D$, $E$ | Constants: in partial fractions, in a general solution, or unknowns in a trial solution | — | $\bar C$ is the conjugate of a complex constant $C$ |

## Calculus

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $\frac{dy}{dx}$, $f'(x)$, $\dot{x}$ | First derivative | MP | $\dot{x}$, a derivative with respect to time, appears only in the private notes |
| $\frac{d^2y}{dx^2}$, $f''(x)$ | Second derivative | MP | |
| $f^{(n)}(x)$, $\frac{d^n f}{dx^n}$, $y^{(n)}$ | $n$-th derivative | MP | The bracket marks a count of derivatives, not a power |
| $\dot{y}$, $\ddot{y}$ | First and second derivatives with respect to $t$ | — | Also with respect to $t = \ln x$ in an Euler equation |
| $\frac{\partial f}{\partial x}$, $f_x$, $\partial_x f$ | Partial derivative | MP, QF | Subscripts such as $V_S$, $w_\tau$, $w_y$ are partial derivatives |
| $\frac{\partial^2 f}{\partial x\thinspace\partial y}$ | Mixed partial derivative | MP | |
| $\nabla f$, $\nabla_x f$ | Gradient (vector of partial derivatives) | MP | |
| $\int f(x)\thinspace dx$, $\int_a^b f(x)\thinspace dx$ | Indefinite and definite integral | MP | |
| $\left[F(x)\right]_a^b$ | $F(b) - F(a)$, with $F$ an antiderivative | MP | |
| $A(x)$ | Area under $f$ from 0 to $x$, $\int_0^x f(t)\thinspace dt$ | MP | |
| $\text{erf}(x)$ | Error function, $\frac{2}{\sqrt{\pi}}\int_0^x e^{-t^2}\thinspace dt$ | MP | An antiderivative of $e^{-x^2}$ is $\frac{\sqrt{\pi}}{2}\text{erf}(x)$ |
| $\bar{f}$ | Average value of $f$ over $[a, b]$, $\frac{1}{b-a}\int_a^b f(x)\thinspace dx$ | MP | |
| $s(t)$, $u$, $g$ | Height of a thrown ball, its launch speed and gravity | MP | $u$ is not a substitution here |
| $\varepsilon$ | A small positive number, here how close to a singularity an integral stops | MP | Also a random draw; see [Stochastic calculus](#stochastic-calculus) |
| $m$ | Gradient of a straight line $y = mx$ | MP | Also the root of an auxiliary equation, and a number of tests |
| $I_n$ | An integral indexed by $n$, as in a reduction formula | — | Also the identity matrix $I_n$ |
| $\iint$, $\iint_R f\thinspace dA$ | Double integral; over the region $R$, with area element $dA$ | — | In polar coordinates $dA = r\thinspace dr\thinspace d\theta$ |
| $\lim_{x \to a}$ | Limit | MP | $L$ is often the value of the limit |
| $\frac{0}{0}$, $\frac{\infty}{\infty}$ | Indeterminate forms of a limit | — | |
| $\overset{\frac{0}{0}}{=}$ | An equals sign labelled with its reason, here a L'Hôpital step on a $\frac{0}{0}$ form | — | |
| $x_0$ | The point a Taylor series is expanded about | MP | Maclaurin series when $x_0 = 0$ |
| $P_n(x)$ | Taylor polynomial of degree $n$, the partial sum of the series | MP | |
| $R_n(x)$ | Remainder $f(x) - P_n(x)$ | MP | Lagrange form $\frac{f^{(n+1)}(c)}{(n+1)!}(x - x_0)^{n+1}$, with $c$ between $x_0$ and $x$ |
| $R$ | Radius of convergence of a power series | MP | Also a return and a rate; see [Overloaded symbols](#overloaded-symbols) |
| $\delta x$ | A small (finite) increment of $x$ | MP | $\delta t$ is a small time step and $\delta y$ a small move of a random walk |
| $\Delta x$ | A finite change in $x$ | MP, QF | $\Delta t$ is a time step; $\Delta$ is also the option delta |
| $h$ | Step size in a finite difference | MP | |
| $h(x)$ | A smooth test function in a derivation | — | Not the step size $h$ |
| $O(h^n)$ | Order of the error, $\le c\thinspace h^n$ for small $h$ | MP, QF | |
| $u, v$ | Parts in integration by parts, $\int u\thinspace dv = uv - \int v\thinspace du$; the substitution variable | MP | |
| $x(t), y(t)$ | Parametric curve | MP | |
| $L(x, y, \lambda)$, $\mathcal{L}$ | Lagrangian | MP | |
| $\lambda$ | Lagrange multiplier | MP | |
| $D = f_{xx}f_{yy} - f_{xy}^2$ | Discriminant of the second-derivative test (the determinant of the Hessian) | MP | $D > 0$ with $f_{xx} > 0$ is a minimum; $D < 0$ a saddle |
| $y(a)$, $y'(a)$ | Value and gradient at $x = a$: an initial or boundary condition | — | |
| $a_n(x), \ldots, a_0(x)$; $g(x)$ | Coefficients and forcing term of a linear ODE | — | |
| $P(x)$, $Q(x)$; $\mu$ | The linear first-order ODE $y' + Py = Q$; its integrating factor $\mu = e^{\int P\thinspace dx}$ | — | $\mu$ is not a mean or drift here |
| $p = y'$ | Substitution that lowers the order of an ODE | — | |
| $m$ | Root of an auxiliary equation (trial $e^{mx}$) or indicial equation (trial $x^m$) | — | |
| $y_c$, $y_p$ | Complementary function and particular integral | — | Also written CF and PI |
| $W$ | Wronskian, a determinant of solutions and their derivatives | — | Not Brownian motion |
| $t = \ln x$ | Substitution reducing an Euler equation to constant coefficients | — | $t$ is not time here |
| $\xi$ | Similarity variable in a PDE, e.g. $\xi = y/\sqrt{t}$ | MP | |
| $u(x, t)$, $v(x, t)$ | Unknown functions in a PDE, before and after a substitution; $u$ is also the temperature in the heat equation | MP | $a$ and $b$ are constant coefficients in $u_t = u_{xx} + a u_x + b u$ |
| $k$ | Diffusivity in the heat equation $u_t = k u_{xx}$ | MP | |
| $u_0(x)$ | Starting temperature, $u(x, 0)$ | MP | |
| $u_i^m$, $r = k\thinspace\delta t/\delta x^2$ | Value at grid point $i$ after $m$ time steps, and the mesh ratio of the explicit scheme | MP | The scheme is stable for $r \le \tfrac{1}{2}$ |
| $b_n$, $a_n$ | Fourier sine and cosine coefficients of the starting temperature | MP | |
| $G(x, t)$ | Fundamental solution of the heat equation | MP | |
| $\alpha, \beta$ | Constants in the substitution $u = e^{\alpha x + \beta t}v$ | — | Chosen to reduce a PDE to the heat equation $v_t = v_{xx}$ |
| $w(z, t)$, $z = x + at$ | Unknown function and position in a moving frame | — | |

## Linear algebra

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $\mathbf{a}, \mathbf{v}, \vec{v}$ | Vector | MP, QF | Bold lower case |
| $a_1, \ldots, a_n$ | Components of the vector $\mathbf{a}$ | — | |
| $\lambda$, $\mu$ | Scalars in a linear combination $\lambda\mathbf{u} + \mu\mathbf{v}$ | — | $\mu$ is not a mean here |
| $\alpha, \beta, \gamma$ | Angles a vector makes with the axes; $\cos\alpha$, $\cos\beta$, $\cos\gamma$ are its direction cosines | — | |
| $\hat{\mathbf{a}}$ | Unit vector, $\mathbf{a}/\lVert\mathbf{a}\rVert$ | MP | A hat also marks an estimate |
| $\lVert \mathbf{a} \rVert$, $\lvert \mathbf{a} \rvert$ | Euclidean norm (length) | MP | A Level writes single bars |
| $\mathbf{a} \cdot \mathbf{b}$, $\mathbf{a}^\top \mathbf{b}$ | Dot product | MP, QF | |
| $\mathbf{a} \times \mathbf{b}$ | Cross product | MP | |
| $A, B, \mathbf{A}$ | Matrix | MP, QF | |
| $m \times n$ | Order of a matrix: $m$ rows by $n$ columns | — | |
| $\begin{pmatrix} \ldots \end{pmatrix}$, $\begin{vmatrix} \ldots \end{vmatrix}$ | A matrix written out in full; its determinant | MP | |
| $(A \mid \mathbf{b})$ | Augmented matrix of $A\mathbf{x} = \mathbf{b}$ | — | |
| $a_{ij}$, $C_{ij}$ | Entry in row $i$, column $j$ | MP, QF | |
| $A^\top$, $A'$ | Transpose | MP, QF | QF uses $^\top$; the private notes often use $'$, e.g. $w'\Sigma w$ |
| $A^{-1}$ | Inverse | MP, QF | |
| $\det(A)$, $\lvert A \rvert$ | Determinant | MP | |
| $M_{ij}$, $A_{ij}$ | Minor and cofactor of entry $(i, j)$ | — | $A_{ij}$ is the cofactor, not the entry $a_{ij}$ |
| $\mathrm{adj}(A)$ | Adjugate | — | |
| $\mathrm{tr}(A)$ | Trace | — | |
| $\mathrm{diag}(\sigma)$ | Diagonal matrix with $\sigma$ on the diagonal | MP, QF | |
| $I$, $I_n$ | Identity matrix | MP | Also an information set; see [Time series](#time-series-and-econometrics) |
| $\mathbf{0}$, $\mathbf{1}$ | Vector of zeros; vector of ones | MP | $\mathbf 1_A$ is also an indicator; see [Probability](#probability-and-statistics) |
| $\lambda$, $\mathbf{v}$ | Eigenvalue and eigenvector, $A\mathbf{v} = \lambda\mathbf{v}$ | MP | |
| $\Lambda$, $Q$ | Diagonal matrix of eigenvalues; matrix of eigenvectors, $A = Q \Lambda Q^\top$ | — | |
| $P$, $D$ | Matrix of eigenvectors and diagonal matrix of eigenvalues, $A = PDP^{-1}$ | — | The A Level letters for $Q$ and $\Lambda$ |
| $\Sigma^{1/2}$ | Matrix square root, a matrix whose square is $\Sigma$ | — | $\Sigma^{1/2} = PD^{1/2}P^\top$ |
| $L^1$ norm | $\sum_i \lvert x_i \rvert$ | — | |
| $L$, $U$ | Lower and upper triangular factors (Cholesky, LU) | — | |
| $\mathbf{x} = A^{-1}\mathbf{b}$ | Solution of $A\mathbf{x} = \mathbf{b}$ | MP | |

## Probability and statistics

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $X, Y, Z$ | Random variables | MP, QF | $Z$ is usually standard normal |
| $x, y$ | Values (realisations) of $X, Y$ | MP, QF | |
| $p_i$ | Probability of the value $x_i$ of a discrete random variable | — | |
| $\mu_X$, $\sigma_X$ | Mean and standard deviation of $X$ | MP | |
| $P(A)$, $\Pr(A)$, $\mathrm{P}(A)$ | Probability of event $A$ | MP, QF | Not the same as the measure $\mathbb{P}$ |
| $P(A \mid B)$ | Conditional probability | — | |
| $\mathbb{E}[X]$, $E[X]$, $E(X)$ | Expectation | MP, QF | Preferred: $\mathbb{E}[X]$ |
| $\mathbb{E}[X \mid \mathcal{F}_t]$ | Conditional expectation given information at time $t$ | QF | |
| $\mathrm{Var}(X)$, $\text{Var}[X]$ | Variance | MP, QF | Written `\operatorname{Var}` in quant-finance and `\text{Var}` elsewhere |
| $\mathbb{V}[X]$ | Variance | — | The lecture-note form of $\mathrm{Var}[X]$ |
| $\mathrm{Cov}(X, Y)$ | Covariance | MP, QF | |
| $\mu$ | Mean | MP, QF | Also drift; see [Stochastic calculus](#stochastic-calculus) |
| $\sigma$, $\sigma^2$ | Standard deviation, variance | MP, QF | Also volatility |
| $\sigma_{ij}$, $\sigma_{XY}$ | Covariance of $i$ and $j$ | MP, QF | |
| $\rho$, $\rho_{XY}$, $\rho_{ij}$ | Correlation coefficient | MP, QF | Also the option Greek rho |
| $\bar{x}$, $s$ | Sample mean, sample standard deviation | MP, QF | $\bar{\phi}$ is the sample mean of draws of $\phi$ |
| $\bar{X}$ | Sample mean viewed as a random variable | MP | |
| $\text{SE} = \sigma/\sqrt{n}$ | Standard error: standard deviation of $\bar{X}$ | MP | |
| $S_{xx}$, $S_{yy}$, $S_{xy}$ | Sums of squared deviations and of products of deviations, e.g. $S_{xy} = \sum (x - \bar{x})(y - \bar{y})$ | — | |
| $Q_1$, $Q_3$, $\text{IQR}$ | Lower and upper quartiles; interquartile range $Q_3 - Q_1$ | — | |
| $r$, $r_s$, $d$ | Pearson correlation; Spearman's rank correlation; difference in ranks | — | |
| $a$, $b$, $\hat{y}_i$ | Intercept and slope of a regression line $y = a + bx$; fitted value | — | |
| $\hat{\theta}$ | Estimate of parameter $\theta$ | — | e.g. $\hat{\beta}$ |
| $n$ | Sample size; number of trials | MP, QF | |
| $X \sim D$ | $X$ has distribution $D$ | MP, QF | |
| $\mathcal{N}(\mu, \sigma^2)$ | Normal distribution | MP | QF writes $N(0, \Delta t)$; see [Differences](#differences-between-repos) |
| $\phi(x)$ | Standard normal PDF | MP | QF writes $n(x)$; MP writes $f(x)$ where $\phi$ is the random variable |
| $\phi$, $\phi_i$ | Standard normal random variable; its $i$-th realisation | MP | $\phi \sim \mathcal{N}(0, 1)$; not the density $\phi(x)$ |
| $\Phi(x)$, $N(x)$ | Standard normal CDF | MP, QF | $N$ in pricing formulas, $\Phi$ in statistics |
| $\Phi^{-1}$, $N^{-1}$, $F^{-1}$ | Inverse normal CDF (quantile); inverse of a general CDF $F$ | MP | MP writes $\Phi^{-1}$ |
| $z$, $z_\alpha$ | $z$-score; normal quantile at level $\alpha$ | MP | |
| $\mathrm{LogN}(\mu, \sigma^2)$ | Lognormal distribution | MP | |
| $\mathrm{Bin}(n, p)$, $B(n, p)$, $p$, $q$ | Binomial distribution; success probability; failure probability $q = 1 - p$ | MP, QF | $p$ is also a probability in a tree; $r$ is often the number of successes |
| $\mathrm{Po}(\lambda)$, $\lambda$ | Poisson distribution; its rate | MP | |
| $\mathrm{Exp}(\lambda)$ | Exponential distribution with rate $\lambda$ | MP | $\lambda$ is also the hazard rate of a default time |
| $\mathrm{Ber}(p)$ | Bernoulli distribution: 1 with probability $p$, otherwise 0 | MP | |
| $\mathrm{Geo}(p)$ | Geometric distribution: trial number of the first success | MP | Starts at 1, not 0 |
| $U\lbrace a, \ldots, b \rbrace$ | Discrete uniform distribution on the whole numbers $a$ to $b$ | MP | |
| $\mathrm{Beta}(\alpha, \beta)$, $\mathrm{B}(\alpha, \beta)$ | Beta distribution; the beta function | MP | Upright $\mathrm{B}$ is not the binomial $B(n, p)$ |
| $\Gamma(k)$ | Gamma function, $(k-1)!$ for whole $k$ | MP | $\Gamma$ is also the option Greek gamma |
| $F_{d_1, d_2}$, $d_1$, $d_2$ | $F$-distribution; numerator and denominator degrees of freedom | MP | Not the Black–Scholes $d_1$, $d_2$ |
| $\hat{N}$ | Estimate of the largest value $N$ of a discrete uniform | MP | |
| $O_i$, $E_i$ | Observed and expected counts in a goodness-of-fit test | MP | |
| $\mathbb{E}[e^{iuX}]$ | Characteristic function of $X$ at the real argument $u$ | — | The basis of Fourier option pricing |
| $k$, $\theta$ | Shape and scale of a gamma or Weibull distribution | MP | Gamma density proportional to $x^{k-1}e^{-x/\theta}$ |
| $U[a, b]$, $U[0, 1]$, $u$ | Uniform distribution; a draw from it | MP | $\phi = \Phi^{-1}(u)$ in inverse transform sampling |
| $a, b$ | Endpoints of an interval, as in $P(a \le \phi \le b)$ | MP | Also polynomial coefficients |
| $t_\nu$, $\nu$ | Student's $t$ distribution; degrees of freedom | MP | |
| $\chi^2_k$ | Chi-squared distribution with $k$ degrees of freedom | MP | |
| $f(x)$, $F(x)$ | PDF, CDF | MP, QF | $f_{\mathbb{Q}}$ is the risk-neutral density |
| $\mathbf 1_A$, $\mathbf 1_{\lbrace S_T \ge K \rbrace}$ | Indicator: 1 if $A$ holds, else 0 | — | |
| $\boldsymbol{\mu}$, $\Sigma$, $\boldsymbol{\Sigma}$ | Mean vector; covariance matrix | MP, QF | |
| $\mathbf{R}$, $R$ | Correlation matrix, $\Sigma = DRD$ | MP, QF | Also a return; see [Overloaded symbols](#overloaded-symbols) |
| $H_0$, $H_1$ | Null and alternative hypotheses | MP | |
| $\beta$, $1 - \beta$ | Probability of a Type II error; power of a test | MP | $\beta$ is also a regression coefficient and a beta distribution parameter |
| $\delta$ | True effect size in a power calculation | MP | |
| $m$ | Number of hypothesis tests | MP | |
| $\mu_0$ | Mean claimed by the null hypothesis | MP | |
| $d_i$, $\bar{d}$, $s_d$ | Paired differences, their mean and standard deviation | MP | |
| $O_{ij}$, $E_{ij}$, $R_i$, $C_j$, $N$ | Observed and expected counts, row and column totals and grand total of a contingency table | MP | |
| $V$ | Cramér's $V$, strength of association | MP | Also an option value |
| $\alpha$ | Significance level, or confidence level for VaR | MP | Also Jensen's alpha and a GARCH coefficient |
| $\kappa$ | Kurtosis, $\mathbb{E}[(X-\mu)^4]/\sigma^4$ | — | Also a mean-reversion speed and a cost rate |
| $\text{Skew}$, $\text{Kurt}$ | Skewness and kurtosis, written out | — | |
| $S$, $K$ (in $\text{JB}$) | Skewness, kurtosis in the Jarque–Bera statistic | — | Clashes with spot and strike |
| $\text{JB}$, $\text{LR}$ | Jarque–Bera statistic; likelihood ratio statistic | — | |
| $L(\theta)$, $\ell(\theta)$ | Likelihood, log-likelihood | — | |
| $f(x; \theta)$ | Density at $x$ with parameter $\theta$ | — | |
| $\zeta$ | $1/\nu$, tail-heaviness parameter | — | |
| $\psi_i$ | Uniform random variates; a sampling density | — | |

## Time series and econometrics

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $r_t$ | Return at time $t$ | — | Also the short rate |
| $\text{AR}(p)$, $\text{MA}(q)$ | Autoregressive model of order $p$; moving-average model of order $q$ | — | |
| $x_t$, $\phi$, $\theta_i$ | Value of a series at time $t$; AR coefficient; MA coefficients | — | $\lvert \phi \rvert < 1$ is the AR(1) stationarity condition |
| $\varepsilon_t$, $u_t$ | Error or shock term | — | $\sigma_\varepsilon^2$ is its variance |
| $\mathcal{I}_{t-1}$ | Information set up to $t-1$ | — | |
| $h_t$, $\sigma_t^2$ | Conditional variance | — | |
| $\omega, \alpha, \beta$ | GARCH(1,1): $\sigma_t^2 = \omega + \alpha r_{t-1}^2 + \beta \sigma_{t-1}^2$ | — | |
| $\gamma$ | GJR-GARCH leverage coefficient | — | |
| $V$ | Long-run variance, $\omega/(1 - \alpha - \beta)$ | — | Also an option value |
| $L$ | Lag operator, $L r_t = r_{t-1}$ | — | |
| $X$, $\beta$, $\hat{\beta}$ | Regressor matrix, coefficients and their estimate | — | |
| $\Omega$ | Residual covariance in GLS | — | Also the view uncertainty in Black–Litterman |
| $\mathbb{R}^2$, $R^2$ | Coefficient of determination | — | |

## Stochastic calculus

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $W_t$, $W(t)$ | Brownian motion (Wiener process) | MP, QF | Preferred letter.  $B_t$ appears occasionally |
| $dW_t$, $dX$ | Brownian increment | MP, QF | $dX$ is the lecture-note letter for the same thing; see [Differences](#differences-between-repos) |
| $W^{\mathbb{Q}}_t$ | Brownian motion under $\mathbb{Q}$ | QF | |
| $\mathbb{P}$ | Real-world (physical) measure | QF | |
| $\mathbb{Q}$ | Risk-neutral measure | QF | |
| $\mathbb{E}^{\mathbb{Q}}[\cdot]$, $\mathbb{E}^{\mathbb{P}}[\cdot]$ | Expectation under $\mathbb{Q}$; under $\mathbb{P}$ | QF | |
| $\frac{d\mathbb{Q}}{d\mathbb{P}}$, $\Lambda$, $\Lambda_T$, $Z_t$ | Radon–Nikodym derivative; its density process | QF | $\Lambda_T$ is its value at expiry |
| $\theta_t$, $\theta$ | Girsanov kernel (market price of risk) | QF | Constant $\theta = (\mu - r)/\sigma$ under geometric Brownian motion |
| $\mathcal{F}_t$ | Filtration: the information known at time $t$ | QF | |
| $M_t$ | Martingale | QF | |
| $dS = \mu S\thinspace dt + \sigma S\thinspace dW_t$ | Geometric Brownian motion | MP, QF | |
| $\mu$ | Drift | MP, QF | |
| $\sigma$ | Volatility (diffusion coefficient) | MP, QF | |
| $A(\cdot)$, $B(\cdot)$ | Drift and diffusion of a general SDE, $dG = A\thinspace dt + B\thinspace dX$ | MP | Sometimes the other way round, $dS = A\thinspace dW_t + B\thinspace dt$: read which differential each multiplies |
| $G$ | A generic diffusion process | — | $A$, $B$, $C$ can also be constants inside a particular SDE |
| $\delta W$ | Brownian increment over a finite step $\delta t$ | — | |
| $\psi = \sqrt{dt}\thinspace\phi$ | Standard normal draw scaled to one time step | — | Mean $0$, variance $dt$ |
| $F(W_t, t)$ | Function of Brownian motion and time in Itô's lemma | QF | $q(t)$ is an arbitrary function of time added to $F$ |
| $\overline{F}(W_t)$, $G(W_\tau)$ | Boundary term and integrand of the time integral when a stochastic integral is rewritten | — | $\int_0^t f(W_\tau)\thinspace dW_\tau = \overline{F}(W_t) + \int_0^t G(W_\tau)\thinspace d\tau$ |
| $F_t$, $G_t$; $F_0$, $G_0$ | A process defined as a function of $W_t$ and $t$; its starting value | — | $F_t$ is not a forward price here |
| $Y = f(Z)$ | A process $Z$ and its transform $Y$ | — | e.g. $Z = \log y$, so $Y = e^Z = y$; $Z$ is not a normal draw here |
| $\alpha$, $\beta$, $\delta$ | Drift constant, mean-reversion speed and diffusion constant of a log process | — | $d(\log y) = (\alpha - \beta\log y)\thinspace dt + \delta\thinspace dW_t$ |
| $m(t)$ | Mean of a stochastic process at time $t$ | — | Found by averaging its SDE, e.g. $dm/dt = \tfrac{1}{2}(\ln a)^2 m$ for $a^{W_t}$ |
| $\int_0^t H_\tau\thinspace dW_\tau$ | Stochastic (Itô) integral of the integrand $H$ | QF | $\tau$ is the running time; each $H_{t_i}$ is taken at the start of its step |
| $W_i$ | Brownian motion after $i$ time steps | — | $W_{i+1} - W_i$ is the next increment |
| $(dW)^2 = dt$ | Itô multiplication rule | QF | |
| $H_i$, $\Delta W_i$, $G_n$ | Stake held over step $i$, chosen at its start; Brownian change over the step; total gain after $n$ steps, $G_n = \sum H_i\thinspace\Delta W_i$ | QF | $G$ is also a generic process |
| $-\tfrac{1}{2}\sigma^2$ | Itô correction | QF | |
| $p(y, t; y', t')$ | Transition probability density | MP | $y'$ and $t'$ are later values, not derivatives.  Used in Fokker–Planck and backward Kolmogorov equations |
| $p(r, t)$, $p_\infty(r)$, $p_\infty(y')$ | Probability density of a process; its steady state | MP | |
| $\alpha$, $\beta$; $q$ | Probabilities of a trinomial walk moving up and down; $q = \alpha + \beta$ | MP | $\delta y = B\sqrt{\delta t / q}$; $f(\xi)$ is the similarity shape of the density |
| $\tau = t' - t$ | Time passed between the two ends of a transition density | MP | Elsewhere time to expiry, or a running time |
| $z$, $s$ | Intermediate position and time in the Chapman–Kolmogorov equation | MP | |
| $u(r, t)$, $w(r, t)$ | Drift and diffusion in the Fokker–Planck equation | — | $dr = u\thinspace dt + w\thinspace dW_t$ |
| $J$ | Probability flux; heat flux | MP | $J = up - \tfrac{1}{2}\partial_r(w^2 p)$, zero at a no-flow boundary; $J = -k u_x$ for heat |
| $\nu$, $\beta$ | Scale and power of a rate-dependent diffusion | — | $w = \nu r^\beta$ |
| $c^2$ | Diffusion coefficient of a random walk | — | |
| $p_u$, $p_m$, $p_d$ | Probabilities of an up, middle and down move in a trinomial walk | QF | |
| $X_i$, $x_n$ | Move $+1$, $0$ or $-1$ at step $i$ of a trinomial walk; position after $n$ steps | QF | |
| $\Delta x$, $\lambda$ | Size of a move and stretch factor in a trinomial walk, $\Delta x = \sigma\sqrt{\lambda\thinspace\Delta t}$ | QF | |
| $\nu$ | Drift of the position, or of the log price, per unit time | QF | $\nu = r - \tfrac{1}{2}\sigma^2$ under $\mathbb{Q}$ |
| $\gamma$, $\kappa$ | Mean-reversion speed | MP | $\gamma(\bar{y} - y)$ in maths-python.  Vasicek: $dr = \gamma(\bar{r} - r)\thinspace dt + \sigma\thinspace dX$, or $\kappa(\theta - r)$ |
| $\bar{r}$, $\bar{y}$, $\theta$ | Long-run mean level | MP | |
| $\phi$, $\varepsilon$ | Standard normal draw in a discretised SDE, e.g. $\sigma\phi\sqrt{\delta t}$ | MP | QF writes $Z$ |

## Options, pricing and Greeks

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $S$, $S_t$, $S_0$ | Underlying price; at time $t$; today | MP, QF | |
| $S_T$ | Underlying price at expiry | MP, QF | |
| $S_i$ | Underlying price after $i$ time steps | — | |
| $K$ | Strike | MP, QF | |
| $T$ | Expiry; in QF also the time to expiry in years | MP, QF | See $\tau$ |
| $t$ | Current time | MP, QF | |
| $\tau = T - t$ | Time to expiry | — | QF uses $T$ for this |
| $r$ | Risk-free rate, continuously compounded | MP, QF | |
| $q$ | Continuous dividend yield | QF | Also a position quantity in payoffs |
| $\sigma$ | Volatility | MP, QF | $\sigma_{\text{imp}}$ implied, $\sigma_{\text{loc}}$ local |
| $V$, $V(S, t)$ | Option value (generic) | QF | |
| $C$, $P$ | Call and put prices | QF | |
| $c$, $p$ | Call and put premiums paid | QF | $p$ is also a probability |
| $d_1, d_2$ | Black–Scholes terms, $d_{1,2} = \frac{\ln(S/K) + (r - q \pm \frac{1}{2}\sigma^2)T}{\sigma\sqrt{T}}$ | MP, QF | |
| $C_{\text{BS}}(\sigma)$, $C_{\text{mkt}}$ | Black–Scholes call price as a function of volatility; the market call price | — | Implied volatility solves $C_{\text{BS}}(\sigma) = C_{\text{mkt}}$ |
| $\phi$ | $+1$ for a call, $-1$ for a put | QF | Also the normal PDF and a normal draw |
| $\phi_i$, $q_i$ | Sign and quantity of leg $i$ of a strategy | QF | |
| $\Pi$ | Value of a hedged portfolio, e.g. $\Pi = V - \Delta S$ | QF | Also Black–Litterman equilibrium returns |
| $\Delta$ | Delta, $\partial V/\partial S$ | QF | Also the hedge ratio held |
| $\Gamma$ | Gamma, $\partial^2 V/\partial S^2$ | QF | |
| $\Theta$ | Theta, $\partial V/\partial t$ | QF | |
| $\mathcal{V}$ | Vega, $\partial V/\partial \sigma$ | QF | Not $\nu$ |
| $\rho$ | Rho, $\partial V/\partial r$ | QF | Also correlation |
| $\delta_{BS}$ | Black–Scholes delta, lower case to keep it apart from a price change $\Delta S$ | — | |
| $\text{Payoff}(S_T)$ | Payoff at expiry | QF | e.g. $\max(S_T - K, 0)$ |
| $u$, $d$ | Up and down factors in a binomial tree | MP, QF | $d$ is also a differential |
| $p$ | Risk-neutral probability of an up move | QF | |
| $p^{\mathbb{P}}$ | Real-world probability of an up move, $\frac{e^{\mu\Delta t} - d}{u - d}$ | QF | Does not enter the price |
| $V^+$, $V^-$ | Option values after an up and a down move in a binomial tree | QF | |
| $S_{i,j}$, $V_{i,j}$ | Stock price and option value at node $(i, j)$ of a tree: step $i$, after $j$ down moves | QF | |
| $D_T$, $F_T$ | Discount factor and forward price to $T$ | QF | |
| $\kappa$, $\nu$ | Transaction cost rate; shares traded | — | |
| $\Lambda(S)$ | Exotic payoff in static hedging | — | |
| $r_b$, $r_q$ | Interest rates of the base and quote currencies of an FX pair (Garman–Kohlhagen) | — | $r_b$ plays the role of $q$; written this way because "domestic" and "foreign" are used both ways round |

## Volatility surfaces

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $\sigma_{\text{imp}}$, $\sigma^{\text{mkt}}_{ij}$ | Implied volatility; market quote at expiry $T_i$, strike $K_j$ | QF | |
| $\sigma_{\text{loc}}$ | Local volatility (Dupire) | — | |
| $y = \ln(K/F_T)$ | Log-moneyness | QF | Also a generic variable |
| $w(T, y) = T\thinspace\sigma_{\text{imp}}^2$ | Total implied variance | QF | Also portfolio weights |
| $g$ | Denominator of the Dupire formula in $(w, y)$ form | — | |
| $`\text{RR}_{25}`$, $`\text{BF}_{25}`$ | 25-delta risk reversal (call vol minus put vol, a measure of skew) and butterfly (average wing vol minus ATM vol, a measure of curvature) | — | FX quoting convention |

## Interest rates and fixed income

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $r$, $r_t$ | Short rate; risk-free rate | QF | |
| $R$ | Annually compounded rate, $r = \ln(1 + R)$ | QF | |
| $z(T)$ | Zero-coupon (spot) rate to $T$ | QF | |
| $P(T)$, $Z(t; T)$ | Discount factor (zero-coupon bond price), $P(T) = e^{-z(T)T}$ | QF | $P$ is also a put price |
| $\text{PV}$ | Present value | — | |
| $\text{XCCY}$ | Cross-currency basis | — | |
| $P$ | Dirty price of a bond per 100 nominal; the clean price is $P$ less accrued interest | QF | Not a discount factor or a put price here |
| $c$ | Annual coupon rate, as a decimal | QF | Also a call premium |
| $y$ | Yield to maturity, compounded $f$ times a year | QF | Not continuously compounded |
| $f$ | Coupon payments a year | QF | |
| $v = 1/(1 + y/f)$ | Discount factor for one coupon period | QF | |
| $w$ | Time to the next coupon as a fraction of the coupon period | QF | |
| $n$ | Full coupon periods after the next coupon date; in the bond notebook, the number of coupons left | QF | |
| $t_i$, $\text{PV}_i$ | Time to payment $i$ and its present value | QF | |
| $D_{\text{mac}}$, $D_{\text{mod}}$ | Macaulay and modified duration | QF | |
| $\text{DV01}$ | Fall in price for a one basis point rise in yield | QF | |
| $\mathcal{C}$ | Convexity, $\frac{1}{P} \frac{d^2P}{dy^2}$ | QF | |
| $D(t)$ | Discount factor from a zero curve, value today of 1 paid after $t$ years | QF | The same quantity as $P(T)$; $D$ is used where $P$ is a bond price |
| $z(t)$, $z_i$, $z_c$ | Zero rate compounded $f$ times a year, to time $t$ or to payment $i$; $z_c$ the continuously compounded rate | QF | With credit spreads $z$ compounds $f$ times a year, unlike $z(T)$ above |
| $y_{\text{par}}$, $y_{\text{gov}}$ | Par yield; government par yield at a bond's maturity | QF | |
| $C_i$ | Payment $i$ of a bond | QF | Not a call price |
| $G$ | G-spread, $y - y_{\text{gov}}$ | QF | |
| $s$ | Z-spread, added to every zero rate | QF | |
| $\text{SDV01}$ | Fall in price for a one basis point rise in the Z-spread | QF | |

## Portfolio theory and risk

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $\mathbf{w}$, $w_i$ | Portfolio weights, summing to one | MP, QF | $\mathbf{w}^\top\mathbf{r}$ is the portfolio return, with $\mathbf{r}$ the vector of asset returns |
| $\mu_p$, $\sigma_p$ | Portfolio expected return and volatility | QF | Private notes write $\mu_\Pi$, $\sigma_\Pi$ |
| $R_i$, $R_m$, $R_f$ | Return on asset $i$, the market, the risk-free asset | QF | $R_i$ is also the return over step $i$ of a random walk, $R_i = (S_{i+1} - S_i)/S_i$ |
| $\beta_i$ | Beta, $\mathrm{Cov}(R_i, R_m)/\sigma_m^2$ | QF | |
| $\alpha_i$ | Jensen's alpha | QF | |
| $\lambda$ | Risk aversion; a factor risk premium (APT) | — | Also eigenvalue, Lagrange multiplier, Poisson rate |
| $\Pi$, $P$, $Q$, $\Omega$, $\tau$ | Black–Litterman: equilibrium returns, pick matrix, view returns, view uncertainty, prior scaling | — | Every one of these letters means something else elsewhere |
| $\text{VaR}_\alpha$, $\text{ES}$ | Value at Risk at level $\alpha$; Expected Shortfall | — | |
| $L$ | Loss | — | |
| $\text{PD}$, $\text{LGD}$, $\text{EAD}$ | Probability of default, loss given default, exposure at default | — | |
| $\text{IR}$, $\omega_I$ | Information ratio; tracking error | — | |
| $\text{SR}$ | Sharpe ratio, $(\mu_p - R_f)/\sigma_p$ | QF | QF names it in words rather than with a symbol |
| $w$, $w^*$, $g(w)$ | Fraction of wealth in the risky asset; the growth-optimal (Kelly) fraction $(\mu - r)/\sigma^2$; expected growth rate of log wealth | QF | |
| $\Pi^*_t$ | Value of the growth-optimal (numéraire) portfolio, $\Pi^*_0 = 1$; $1/\Pi^*_T$ is the deflator | QF | |
| $\mu_V$ | Expected growth rate of an option over its life under $\mathbb{P}$ | QF | |

## Numerical methods

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $\delta t$, $\Delta t$ | Time step | MP, QF | |
| $n$, $N$ | Number of time steps | QF | |
| $M$ | Number of Monte Carlo paths | QF | Standard error $s/\sqrt{M}$ |
| $Z$ | Standard normal draw | QF | |
| $\varepsilon_1, \varepsilon_2$ | Independent standard normals before Cholesky correlation | — | |
| $h$ | Step in a finite difference | MP | |
| $V_i^j$ | Grid value at asset node $i$, time step $j$ | — | |
| $\text{SE}$ | Standard error | — | |

## Machine learning

| Symbol | Meaning | Used in | Notes |
|---|---|---|---|
| $\theta$ | Model parameters | — | |
| $J(\theta)$, $\mathcal{L}$ | Cost or loss function | — | |
| $\eta$ | Learning rate, $\theta \leftarrow \theta - \eta \nabla J(\theta)$ | — | |
| $\xi_i$ | Slack variables in a soft-margin SVM | — | |
| $\mathcal{S}, \mathcal{A}, P, r, \gamma$ | Markov decision process: states, actions, transitions, reward, discount factor | — | |
| $\pi_\theta$, $Q_\theta(s, a)$ | Policy; action-value function | — | |
| $\text{TP}, \text{FP}, \text{TN}, \text{FN}$ | Confusion matrix counts | — | |

## Overloaded symbols

The same letter means different things in different places.  Read the context.

| Symbol | Meanings |
|---|---|
| $\mathbb{Q}$ | Rational numbers; the risk-neutral measure.  (Plain $Q$: Black–Litterman views; eigenvector matrix; RL action value.) |
| $\mathbb{P}$ vs $P$ | $\mathbb{P}$ is the real-world measure; $P(A)$ is a probability; $P$ is a put price, a discount factor, a bond's dirty price or the Black–Litterman pick matrix |
| $N$ | Standard normal CDF in pricing; the normal distribution in QF's $N(0, \Delta t)$; a count |
| $\phi$ | Standard normal PDF; a standard normal draw; $\pm 1$ call/put sign in QF |
| $\rho$ | Correlation; the Greek rho |
| $\mu$ | Mean; drift; an integrating factor; a scalar in a linear combination |
| $\lvert \cdot \rvert$ | Absolute value; complex modulus; vector length; determinant $\lvert A \rvert$.  A single bar also means *given* in $P(A \mid B)$ and separates an augmented matrix |
| $\Delta$ / $\delta$ | Option delta; a finite change $\Delta x$; a small increment $\delta t$; a constant diffusion; $\delta_{BS}$ |
| $\Pi$ | Hedged portfolio value; Black–Litterman equilibrium returns; portfolio subscript in $\sigma_\Pi$ |
| $\lambda$ | Eigenvalue; Lagrange multiplier; Poisson rate; risk aversion; APT factor premium; hazard rate; trinomial stretch factor |
| $\Lambda$ | Eigenvalue matrix; Radon–Nikodym derivative; exotic payoff |
| $\gamma$ / $\Gamma$ | Mean-reversion speed; GJR leverage; RL discount factor / option gamma; the gamma function $\Gamma(k)$ |
| $\theta$ / $\Theta$ | Long-run mean; market price of risk; model parameters; a gamma or Weibull scale; a direction angle / option theta |
| $\kappa$ | Mean-reversion speed; kurtosis; transaction cost rate |
| $\nu$ | Degrees of freedom; shares traded; a drift constant; a diffusion scale.  Vega is $\mathcal{V}$, never $\nu$ |
| $\tau$ | Time to expiry $T - t$; running time inside an integral; time passed $t' - t$; Black–Litterman scaling constant |
| $\alpha$, $\beta$ | Significance level; Jensen's alpha and market beta; GARCH coefficients; exponents in a PDE substitution; drift constant and mean-reversion speed; up and down probabilities of a trinomial walk; $\beta$ is also a power in a diffusion |
| $\psi$ | Uniform variates or a sampling density; a scaled normal draw $\sqrt{dt}\thinspace\phi$ |
| $a$, $b$ | Polynomial coefficients; constant PDE coefficients; $a$ is also the base of $a^x$ and a constant inside an SDE solution |
| $u$, $v$ | Parts in integration by parts; unknown functions in a PDE; $u$ is also an up factor, an error term and a drift; $v$ is also a variance |
| $T$ | Expiry date; time to expiry in years (QF); sample length in time series |
| $r$ | Risk-free rate; short rate; a return $r_t$; the sample correlation in school statistics; modulus or polar radius in $re^{i\theta}$; the mesh ratio of a finite-difference scheme |
| $R$ | Return; annually compounded rate; correlation matrix; radius of convergence ($R_n$ is a Taylor remainder) |
| $V$ | Option value; long-run variance in GARCH; the volume of a box.  Vega is $\mathcal{V}$ |
| $w$, $W$ | Portfolio weight; total implied variance; PDE unknown in a moving frame; a diffusion; a possible value of $W_t$; the fraction of a coupon period to the next payment.  Capital $W$: Brownian motion; the Wronskian |
| $C$ | Call price; constant of integration; a matrix product; a constant SDE coefficient.  Bond convexity is $\mathcal{C}$ |
| $p$ / $c$ | Put premium; probability; risk-neutral up probability / call premium; annual coupon rate; the unknown point in a Lagrange remainder |
| $q$ | Dividend yield; position quantity; an arbitrary function of time; a helper function or integrand |
| $A$, $B$ | Matrices; events; drift and diffusion of an SDE, in either order |
| $F$, $G$ | CDF $F$; forward price $F_T$; functions in Itô's lemma; names of processes; $G$ is also an integrand, the G-spread and the fundamental solution of the heat equation |
| $J$ | Cost function; probability flux; heat flux |
| $Z$ | Standard normal draw; a discount factor; a density process; the logarithm of a process |
| $h$, $k$ | Finite-difference step; small moves in a Taylor series; a test function $h(x)$; $k$ is also a gamma shape and the diffusivity in the heat equation |
| $d$, $D$ | Down factor in a tree; differential in $dx$; a rank difference.  Capital $D$: discount factor $D(t)$; diagonal eigenvalue matrix; second-derivative-test discriminant; a diagonal matrix in $\Sigma = DRD$ |
| $S$, $K$ | Spot, strike; skewness and kurtosis inside the Jarque–Bera statistic |
| $i$ | Imaginary unit; an index |
| $'$ | Derivative $f'(x)$; transpose $w'$; complement $A'$; a later value $y'$, $t'$ |

## Differences between repos

Where the repos write the same idea differently.  New work should follow the convention of the repo it lives in; this table is for translating between them.

| Idea | maths-python | quant-finance | Private notes |
|---|---|---|---|
| Time to expiry | — | $T$ (years) | $\tau = T - t$, with $T$ the expiry date |
| Brownian increment | $dW_t$ | $dW_t$, and $dX$ in the random-walk notebook | $dW_t$, and $dX$ in the lecture notes |
| Small time step | $\Delta t$ | $\Delta t$ | $\delta t$ |
| Binomial tree: down factor; risk-neutral up probability | — | $d$; $p$ | $v$; $q$ |
| Trinomial walk: up and down probabilities; move size | $\alpha$, $\beta$; $\delta y$ | $p_u$, $p_d$; $\Delta x$ | — |
| Normal distribution | $\mathcal{N}(\mu, \sigma^2)$ | $N(0, \Delta t)$ | $\mathcal{N}(\mu, \sigma^2)$ |
| Normal PDF | $\phi(x)$, or $f(x)$ where $\phi$ is the random variable | $n(x)$ | $\phi(x)$ |
| Normal CDF | $\Phi(x)$ | $N(x)$ | $N(x)$, with $\Phi$ in statistics |
| Standard normal draw | $\phi$, $\phi_i$ | $Z$ | $\phi$, $\varepsilon$ |
| Transpose | $^\top$ | $^\top$ | $'$ and $^\top$ |
| Portfolio volatility | — | $\sigma_p$ | $\sigma_\Pi$ |
| Mean reversion (Vasicek) | — | — | $\gamma(\bar{r} - r)$ and $\kappa(\theta - r)$ |
| Inline maths delimiters | `$...$` | `\( \)` in docs, `$...$` in apps | `$...$` |
