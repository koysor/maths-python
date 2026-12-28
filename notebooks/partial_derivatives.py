import marimo

__generated_with = "0.26.1"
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
    # Partial Derivatives

    The temperature in a room depends on where you stand, both along it and across it.  When a quantity depends on **more than one input**, we ask how fast it changes as one input moves and the others stay still.  That is a partial derivative.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    This notebook covers:

    1. Surfaces and contours.
    2. Partial derivatives.
    3. Second and mixed derivatives.
    4. The gradient.
    5. Maxima, minima and saddle points.
    6. The chain rule.
    7. A surprise that cannot happen with one input.

    It builds on the [derivatives notebook](https://koysor.github.io/maths-python/derivatives.html).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 1. Surfaces and contours
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $x$, $y$ | The two inputs |
    | $f(x, y)$ | A function of both; its value is the height $z$ of a surface |
    | $e^x$ | The exponential function |
    | $\sin x$, $\cos x$ | Sine and cosine, in radians |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    The graph of $z = f(x, y)$ is a surface.  A **contour** plot shows it from above, joining points of equal height, like the lines on a map.
    """)
    return


@app.cell
def _(mo, np):
    surfaces = {
        "Bowl": lambda x, y: x**2 + y**2,
        "Saddle": lambda x, y: x**2 - y**2,
        "Hill": lambda x, y: np.exp(-(x**2) - y**2),
        "Waves": lambda x, y: np.sin(x) * np.cos(y),
    }
    surface_name = mo.ui.dropdown(
        options=list(surfaces), value="Saddle", label="Surface"
    )
    grid_x, grid_y = np.meshgrid(np.linspace(-3, 3, 61), np.linspace(-3, 3, 61))
    return grid_x, grid_y, surface_name, surfaces


@app.cell
def _(grid_x, grid_y, mo, plt, surface_name, surfaces):
    _z = surfaces[surface_name.value](grid_x, grid_y)
    _fig = plt.figure(figsize=(8, 4))
    _left = _fig.add_subplot(1, 2, 1, projection="3d")
    _left.plot_surface(grid_x, grid_y, _z, cmap="viridis")
    _right = _fig.add_subplot(1, 2, 2)
    _lines = _right.contour(grid_x, grid_y, _z, levels=12)
    _right.clabel(_lines, fontsize=7)
    _right.set_aspect("equal")
    _right.set_xlabel("x")
    _right.set_ylabel("y")
    _fig.tight_layout()
    mo.vstack([surface_name, _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 2. Partial derivatives
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\partial$ | A curly d: differentiate with respect to one variable, holding the others fixed |
    | $\frac{\partial f}{\partial x}$, $f_x$ | Partial derivative of $f$ with respect to $x$ |
    | $\frac{\partial f}{\partial y}$, $f_y$ | Partial derivative of $f$ with respect to $y$ |
    | $x_0$, $y_0$ | Fixed values of $x$ and $y$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    To find $\dfrac{\partial f}{\partial x}$, treat $y$ as a constant and differentiate as usual.  For $f(x, y) = x^2 y + y^3$:

    $$f_x = \frac{\partial f}{\partial x} = 2xy, \qquad f_y = \frac{\partial f}{\partial y} = x^2 + 3y^2$$

    Fixing $y = y_0$ slices the surface and leaves an ordinary curve.  Its gradient is $f_x$.  Fixing $x = x_0$ gives a slice whose gradient is $f_y$.
    """)
    return


@app.cell
def _(mo):
    slice_x = mo.ui.slider(
        -2.0, 2.0, step=0.25, value=1.0, label="x position", show_value=True
    )
    slice_y = mo.ui.slider(
        -2.0, 2.0, step=0.25, value=1.0, label="y position", show_value=True
    )
    return slice_x, slice_y


@app.cell
def _(mo, np, plt, slice_x, slice_y):
    _a, _b = slice_x.value, slice_y.value
    _s = np.linspace(-2.5, 2.5, 200)
    _value = _a**2 * _b + _b**3
    _fx = 2 * _a * _b
    _fy = _a**2 + 3 * _b**2

    _fig, (_left, _right) = plt.subplots(1, 2, figsize=(8, 3.5))
    for _ax, _curve, _at, _slope, _name in (
        (_left, _s**2 * _b + _b**3, _a, _fx, "x"),
        (_right, _a**2 * _s + _s**3, _b, _fy, "y"),
    ):
        _ax.plot(_s, _curve, linewidth=2)
        _near = np.array([_at - 0.8, _at + 0.8])
        _ax.plot(_near, _value + _slope * (_near - _at), "--", color="darkorange")
        _ax.plot(_at, _value, "ko")
        _ax.set_xlabel(_name)
        _ax.set_title(f"Slice along {_name}: gradient {_slope:.2f}")
        _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack([mo.hstack([slice_x, slice_y], justify="start", wrap=True), _fig])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 3. Second and mixed derivatives
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $f_{xx}$, $\frac{\partial^2 f}{\partial x^2}$ | Differentiate twice with respect to $x$ |
    | $f_{yy}$ | Differentiate twice with respect to $y$ |
    | $f_{xy}$, $f_{yx}$, $\frac{\partial^2 f}{\partial y\,\partial x}$ | **Mixed** derivatives: once with respect to each |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Continuing with $f(x, y) = x^2 y + y^3$:

    $$f_{xx} = \frac{\partial^2 f}{\partial x^2} = 2y, \qquad f_{yy} = 6y$$

    $$f_{xy} = \frac{\partial^2 f}{\partial y\,\partial x} = 2x = f_{yx}$$

    The two mixed derivatives agree.  This is **Clairaut's theorem**: it holds wherever the second derivatives are continuous (have no jumps).
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 4. The gradient
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $\nabla f$ ("grad f") | The **gradient**: the pair $(f_x, f_y)$, drawn as an arrow |
    | $\theta$ (theta) | The direction you walk, as an angle from the $x$ axis |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Walk in direction $\theta$ and the height changes at the rate

    $$f_x \cos\theta + f_y \sin\theta.$$

    This is largest when you walk along $\nabla f = (f_x, f_y)$, so the gradient points **steepest uphill**.  It is at right angles to the contour, and walking along the contour gives a rate of zero.  Here $f(x, y) = x^2 + 2y^2$ at the point $(1, 1)$, where $\nabla f = (2, 4)$.
    """)
    return


@app.cell
def _(mo):
    heading = mo.ui.slider(
        0, 360, step=5, value=0, label="Direction (degrees)", show_value=True
    )
    return (heading,)


@app.cell
def _(grid_x, grid_y, heading, mo, np, plt):
    _angle = np.radians(heading.value)
    _rate = 2 * np.cos(_angle) + 4 * np.sin(_angle)

    _fig, _ax = plt.subplots(figsize=(5, 5))
    _ax.contour(
        grid_x, grid_y, grid_x**2 + 2 * grid_y**2, levels=[0.5, 1.5, 3, 5, 8, 12]
    )
    _ax.annotate(
        "",
        xy=(1 + 2 / np.sqrt(5), 1 + 4 / np.sqrt(5)),
        xytext=(1, 1),
        arrowprops={"color": "green", "width": 2},
    )
    _ax.annotate(
        "",
        xy=(1 + np.cos(_angle), 1 + np.sin(_angle)),
        xytext=(1, 1),
        arrowprops={"color": "darkorange", "width": 2},
    )
    _ax.plot(1, 1, "ko")
    _ax.set_xlim(-2, 3)
    _ax.set_ylim(-2, 3)
    _ax.set_aspect("equal")
    _ax.set_title("Green: steepest uphill.  Orange: your direction")
    _fig.tight_layout()

    mo.vstack(
        [
            heading,
            mo.md(
                f"Rate of change **{_rate:.3f}** (largest possible **{np.sqrt(20):.3f}**)."
            ),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 5. Maxima, minima and saddle points
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $D$ | The **discriminant**, $f_{xx}f_{yy} - f_{xy}^2$ |
    | $a$, $b$, $c$ | Numbers that set the shape of the surface |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    At a **stationary point** both $f_x = 0$ and $f_y = 0$.  The second derivatives decide what kind it is:

    | $D$ | $f_{xx}$ | Type |
    |---|---|---|
    | positive | positive | Minimum |
    | positive | negative | Maximum |
    | negative | either | Saddle: up one way, down another |
    | zero | either | The test cannot say |

    The surface $f(x, y) = ax^2 + by^2 + cxy$ has a stationary point at the origin with $D = 4ab - c^2$.  Start with a minimum and increase $c$: it becomes a saddle, although both squared terms still curve upwards.
    """)
    return


@app.cell
def _(mo):
    shape_a = mo.ui.slider(-3.0, 3.0, step=0.5, value=1.0, label="a", show_value=True)
    shape_b = mo.ui.slider(-3.0, 3.0, step=0.5, value=1.0, label="b", show_value=True)
    shape_c = mo.ui.slider(-5.0, 5.0, step=0.5, value=0.0, label="c", show_value=True)
    return shape_a, shape_b, shape_c


@app.cell
def _(grid_x, grid_y, mo, plt, shape_a, shape_b, shape_c):
    _a, _b, _c = shape_a.value, shape_b.value, shape_c.value
    _d = 4 * _a * _b - _c**2
    if _d > 0:
        _kind = "a minimum" if _a > 0 else "a maximum"
    elif _d < 0:
        _kind = "a saddle point"
    else:
        _kind = "not settled by this test"

    _fig = plt.figure(figsize=(8, 4))
    _ax = _fig.add_subplot(1, 1, 1, projection="3d")
    _ax.plot_surface(
        grid_x,
        grid_y,
        _a * grid_x**2 + _b * grid_y**2 + _c * grid_x * grid_y,
        cmap="viridis",
    )
    _fig.tight_layout()

    mo.vstack(
        [
            mo.hstack([shape_a, shape_b, shape_c], justify="start", wrap=True),
            mo.md(f"$D = {_d:g}$: the origin is **{_kind}**."),
            _fig,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 6. The chain rule
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $t$ | Time, or any variable that moves you along a path |
    | $x(t)$, $y(t)$ | Your position on the path at time $t$ |
    | $\frac{dx}{dt}$, $\frac{dy}{dt}$, $\frac{dz}{dt}$ | How fast $x$, $y$ and the height $z$ change with $t$ |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    If you walk along a path, both inputs change at once, and each contributes to the change in height:

    $$\frac{dz}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$$

    Take $z = x^2 y$ on the circle $x(t) = \cos t$, $y(t) = \sin t$:

    $$\frac{dz}{dt} = (2xy)(-\sin t) + (x^2)(\cos t)$$
    """)
    return


@app.cell
def _(mo):
    path_time = mo.ui.slider(
        0.0, 6.3, step=0.1, value=0.5, label="Time t", show_value=True
    )
    return (path_time,)


@app.cell
def _(mo, np, path_time, plt):
    _t = path_time.value
    _ts = np.linspace(0, 6.3, 300)
    _z = np.cos(_ts) ** 2 * np.sin(_ts)
    _here = np.cos(_t) ** 2 * np.sin(_t)
    _from_x = 2 * np.cos(_t) * np.sin(_t) * -np.sin(_t)
    _from_y = np.cos(_t) ** 2 * np.cos(_t)

    _fig, _ax = plt.subplots(figsize=(8, 3.5))
    _ax.plot(_ts, _z, linewidth=2)
    _near = np.array([_t - 0.5, _t + 0.5])
    _ax.plot(
        _near, _here + (_from_x + _from_y) * (_near - _t), "--", color="darkorange"
    )
    _ax.plot(_t, _here, "ko")
    _ax.set_xlabel("t")
    _ax.set_ylabel("Height z")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack(
        [
            path_time,
            _fig,
            mo.md(
                f"From $x$: **{_from_x:.3f}**.  From $y$: **{_from_y:.3f}**.  Total gradient: **{_from_x + _from_y:.3f}**."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## 7. A surprise
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ### Predict, then reveal

    With one input, a function that has a derivative at a point cannot jump there.  If $f_x$ and $f_y$ both exist at a point, must $f(x, y)$ be free of jumps there?
    """),
            mo.accordion({"Show the answer": mo.md(r"""
    No.  Partial derivatives only look along the two axis directions, and the function can misbehave in every other direction.
    """)}),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Notation**

    | Symbol | Meaning |
    |---|---|
    | $m$ | The gradient of a straight line $y = mx$ towards the origin |
    """).callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md(r"""
    Let $f(x, y) = \dfrac{xy}{x^2 + y^2}$, with $f(0, 0) = 0$.  It is zero all along both axes, so $f_x = 0$ and $f_y = 0$ at the origin.  But along the line $y = mx$ it equals $\dfrac{m}{1 + m^2}$ everywhere except the origin, so different lines arrive at different heights.
    """)
    return


@app.cell
def _(mo):
    line_slope = mo.ui.slider(
        -3.0, 3.0, step=0.25, value=1.0, label="m", show_value=True
    )
    return (line_slope,)


@app.cell
def _(line_slope, mo, np, plt):
    _m = line_slope.value
    _xs = np.linspace(-1, 1, 101)
    _height = np.full_like(_xs, _m / (1 + _m**2))
    _height[50] = 0

    _fig, _ax = plt.subplots(figsize=(8, 3))
    _ax.plot(_xs, _height, ".")
    _ax.plot(0, 0, "ko")
    _ax.set_ylim(-0.7, 0.7)
    _ax.set_xlabel("x, moving along the line y = mx")
    _ax.set_ylabel("Height")
    _ax.grid(alpha=0.3)
    _fig.tight_layout()

    mo.vstack(
        [
            line_slope,
            _fig,
            mo.md(
                f"Approaching along $y = {_m:g}x$, the height is **{_m / (1 + _m**2):.3f}**."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Summary**

    - A partial derivative changes one input and holds the others fixed.
    - Mixed derivatives usually agree.
    - The gradient $\nabla f$ points steepest uphill, at right angles to the contours.
    - At a stationary point, $D$ and $f_{xx}$ distinguish maxima, minima and saddles.
    - The chain rule adds the contribution from each input.
    - Having both partial derivatives does not rule out a jump.
    """).callout(kind="info")
    return


if __name__ == "__main__":
    app.run()
