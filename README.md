# maths-python

An educational interactive web application that provides Python code snippets for mathematics and statistics. The application covers topics including calculus (differentiation and integration), stochastic calculus, linear algebra, and probability distributions. Each topic presents mathematical theory alongside executable Python code examples using libraries like SymPy, NumPy, SciPy, and Matplotlib.

Built with Streamlit, the application organises content into navigable pages where users can explore mathematical concepts through LaTeX-rendered equations and interactive visualisations. Users can adjust parameters with sliders and inputs to see how mathematical operations behave with different values, making it a useful reference for learning computational mathematics.

The codebase follows a modular architecture where each Python file in the `app/pages/` directory automatically becomes a page in the application. This makes it straightforward to add new mathematical topics by creating new page files following the established patterns.

## Key Technologies

### Symbolic and Numerical Computing

| Library          | Purpose                                                                                               |
| ---------------- | ----------------------------------------------------------------------------------------------------- |
| **SymPy**  | Computer algebra system for symbolic differentiation, integration, equation solving, and LaTeX output |
| **NumPy**  | Array operations, linear algebra, random number generation for numerical examples                     |
| **SciPy**  | Probability distributions, numerical integration, advanced linear algebra, special functions          |
| **pandas** | DataFrame structures for organising and presenting computational results                              |

### Visualisation

| Library              | Purpose                                                                                  |
| -------------------- | ---------------------------------------------------------------------------------------- |
| **Matplotlib** | Function plots, distribution visualisations, 3D surface plots for multivariable calculus |
| **Streamlit**  | Interactive web application with LaTeX rendering and parameter adjustment widgets        |

### Development Tools

| Tool                          | Purpose                                                |
| ----------------------------- | ------------------------------------------------------ |
| **JupyterLab / Marimo** | Interactive notebook environments for exploratory work |
| **pytest**              | Testing framework                                      |
| **Black / Ruff**        | Code formatting and linting                            |
| **pre-commit**          | Git hooks for automated code quality checks            |

## Library

Calculations the reader never sees, and helpers shared between pages, live in the installable `src/maths_lib/` package. Code displayed on a page as part of a lesson stays in that page. Exploratory notebooks are in `notebooks/`.

## Documentation

[`docs/notation.md`](docs/notation.md) is a guide to the mathematical notation used here and in [quant-finance](https://github.com/koysor/quant-finance): every symbol, what it means, and where one symbol has more than one meaning.

## Interactive Marimo Notebooks

The marimo notebooks in `notebooks/` are published to GitHub Pages at **https://koysor.github.io/maths-python/**.  They run entirely in your browser using WebAssembly (no server required).

Each notebook is published in two versions from the same source file.  **View** is a read-only page showing only the outputs and interactive widgets.  **Edit code** shows the Python code and lets you change and re-run it in the browser; changes are kept only in your browser.

| Notebook | View (read-only) | Code (editable) |
|----------|------------------|-----------------|
| The Bernoulli Distribution | [View](https://koysor.github.io/maths-python/bernoulli_distribution.html) | [Edit code](https://koysor.github.io/maths-python/bernoulli_distribution-edit.html) |
| The Beta Distribution | [View](https://koysor.github.io/maths-python/beta_distribution.html) | [Edit code](https://koysor.github.io/maths-python/beta_distribution-edit.html) |
| The Binomial Distribution | [View](https://koysor.github.io/maths-python/binomial_distribution.html) | [Edit code](https://koysor.github.io/maths-python/binomial_distribution-edit.html) |
| The Central Limit Theorem | [View](https://koysor.github.io/maths-python/central_limit_theorem.html) | [Edit code](https://koysor.github.io/maths-python/central_limit_theorem-edit.html) |
| The Chain Rule (Function of a Function) | [View](https://koysor.github.io/maths-python/chain_rule.html) | [Edit code](https://koysor.github.io/maths-python/chain_rule-edit.html) |
| The Chi-Squared Distribution | [View](https://koysor.github.io/maths-python/chi_squared_distribution.html) | [Edit code](https://koysor.github.io/maths-python/chi_squared_distribution-edit.html) |
| Chi-Squared Test of Independence | [View](https://koysor.github.io/maths-python/chi_squared_independence.html) | [Edit code](https://koysor.github.io/maths-python/chi_squared_independence-edit.html) |
| The Continuous Uniform Distribution | [View](https://koysor.github.io/maths-python/uniform_distribution.html) | [Edit code](https://koysor.github.io/maths-python/uniform_distribution-edit.html) |
| The Definite Integral | [View](https://koysor.github.io/maths-python/definite_integral.html) | [Edit code](https://koysor.github.io/maths-python/definite_integral-edit.html) |
| Derivatives | [View](https://koysor.github.io/maths-python/derivatives.html) | [Edit code](https://koysor.github.io/maths-python/derivatives-edit.html) |
| The Discrete Uniform Distribution | [View](https://koysor.github.io/maths-python/discrete_uniform_distribution.html) | [Edit code](https://koysor.github.io/maths-python/discrete_uniform_distribution-edit.html) |
| Errors and Power | [View](https://koysor.github.io/maths-python/errors_and_power.html) | [Edit code](https://koysor.github.io/maths-python/errors_and_power-edit.html) |
| Euler's Number | [View](https://koysor.github.io/maths-python/eulers_number.html) | [Edit code](https://koysor.github.io/maths-python/eulers_number-edit.html) |
| The Exponential Distribution | [View](https://koysor.github.io/maths-python/exponential_distribution.html) | [Edit code](https://koysor.github.io/maths-python/exponential_distribution-edit.html) |
| The F-Distribution | [View](https://koysor.github.io/maths-python/f_distribution.html) | [Edit code](https://koysor.github.io/maths-python/f_distribution-edit.html) |
| The Gamma and Weibull Distributions | [View](https://koysor.github.io/maths-python/gamma_weibull_distributions.html) | [Edit code](https://koysor.github.io/maths-python/gamma_weibull_distributions-edit.html) |
| The Gaussian Random Variable φ | [View](https://koysor.github.io/maths-python/gaussian_random_variable.html) | [Edit code](https://koysor.github.io/maths-python/gaussian_random_variable-edit.html) |
| The Geometric Distribution | [View](https://koysor.github.io/maths-python/geometric_distribution.html) | [Edit code](https://koysor.github.io/maths-python/geometric_distribution-edit.html) |
| Heat Equation | [View](https://koysor.github.io/maths-python/heat_equation.html) | [Edit code](https://koysor.github.io/maths-python/heat_equation-edit.html) |
| Higher Derivatives | [View](https://koysor.github.io/maths-python/higher_derivatives.html) | [Edit code](https://koysor.github.io/maths-python/higher_derivatives-edit.html) |
| Hypothesis Testing | [View](https://koysor.github.io/maths-python/hypothesis_testing.html) | [Edit code](https://koysor.github.io/maths-python/hypothesis_testing-edit.html) |
| The Indefinite Integral | [View](https://koysor.github.io/maths-python/indefinite_integral.html) | [Edit code](https://koysor.github.io/maths-python/indefinite_integral-edit.html) |
| Integration | [View](https://koysor.github.io/maths-python/integration.html) | [Edit code](https://koysor.github.io/maths-python/integration-edit.html) |
| The Lognormal Distribution | [View](https://koysor.github.io/maths-python/lognormal_distribution.html) | [Edit code](https://koysor.github.io/maths-python/lognormal_distribution-edit.html) |
| Multiple Testing | [View](https://koysor.github.io/maths-python/multiple_testing.html) | [Edit code](https://koysor.github.io/maths-python/multiple_testing-edit.html) |
| The Normal Distribution | [View](https://koysor.github.io/maths-python/normal_distribution.html) | [Edit code](https://koysor.github.io/maths-python/normal_distribution-edit.html) |
| Partial Derivatives | [View](https://koysor.github.io/maths-python/partial_derivatives.html) | [Edit code](https://koysor.github.io/maths-python/partial_derivatives-edit.html) |
| The Poisson Distribution | [View](https://koysor.github.io/maths-python/poisson_distribution.html) | [Edit code](https://koysor.github.io/maths-python/poisson_distribution-edit.html) |
| Student's t-Distribution | [View](https://koysor.github.io/maths-python/students_t_distribution.html) | [Edit code](https://koysor.github.io/maths-python/students_t_distribution-edit.html) |
| Taylor and Maclaurin Series | [View](https://koysor.github.io/maths-python/taylor_series.html) | [Edit code](https://koysor.github.io/maths-python/taylor_series-edit.html) |
| Tests for Means | [View](https://koysor.github.io/maths-python/tests_for_means.html) | [Edit code](https://koysor.github.io/maths-python/tests_for_means-edit.html) |
| Transition Density Functions | [View](https://koysor.github.io/maths-python/transition_density_functions.html) | [Edit code](https://koysor.github.io/maths-python/transition_density_functions-edit.html) |
| Transition Probability Density | [View](https://koysor.github.io/maths-python/transition_probability_density.html) | [Edit code](https://koysor.github.io/maths-python/transition_probability_density-edit.html) |

Notebooks run in Pyodide, so they can use numpy, matplotlib and other Pyodide packages, but not `maths_lib`.

## Pre-commit Hooks

This repository uses [pre-commit](https://pre-commit.com/) to run code quality checks automatically before each commit.

### Setup

```bash
uv add pre-commit --dev  # Install pre-commit (already in dev dependencies)
uv run pre-commit install  # Install git hooks
```

### Configured Hooks

| Hook               | Purpose                                     |
| ------------------ | ------------------------------------------- |
| **black**          | Auto-formats Python code                    |
| **ruff**           | Lints Python code for common issues         |
| **detect-secrets** | Prevents secrets from being committed       |

### Usage

Hooks run automatically on `git commit`. To run manually:

```bash
uv run pre-commit run --all-files  # Run on all files
uv run pre-commit autoupdate       # Update hook versions
```

## Live Application

- **AWS EC2:** https://koysor.duckdns.org/maths/
- **Notebooks (GitHub Pages):** https://koysor.github.io/maths-python/

## Docker Deployment

The application is containerised using Docker and deployed as part of a multi-container environment.

### Resource Limits

To ensure stability on resource-constrained environments (like AWS EC2 t3.micro), the following memory limits are enforced in production:

- **Memory Limit:** 180MB
- **Swap Limit:** 256MB

These limits prevent the application from consuming excessive system resources, which could impact other services on the same host.

### Local Build and Run

```bash
# Build the image
docker build -f docker/Dockerfile -t maths-python .

# Run the container
docker run -d -p 8505:8501 --name maths-python maths-python
```