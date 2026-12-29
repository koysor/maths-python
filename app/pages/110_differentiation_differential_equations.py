import streamlit as st

st.set_page_config(page_title="Differential Equations", page_icon="📐", layout="wide")
st.header("Differential Equations")


col1, col2 = st.columns([4, 3])

with col1:
    st.write(
        "A differential equation relates a function to its derivatives.  Solving it means "
        "finding the function."
    )

    st.markdown("#### Separation of variables")

    st.write(
        r"If the gradient is a product of a function of $x$ and a function of $y$, move each variable to its own side and integrate both sides:"
    )

    latex_code = r"""
    \frac{dy}{dx} = f(x) g(y) \quad \Rightarrow \quad \int \frac{1}{g(y)} \, dy = \int f(x) \, dx
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### Worked example")

    st.write(r"Solve the differential equation below, given that $y = 2$ when $x = 0$.")

    latex_code = r"""
    \frac{dy}{dx} = xy
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.write(r"1. Separate the variables and integrate both sides.")

    latex_code = r"""
    \int \frac{1}{y} \, dy = \int x \, dx \quad \Rightarrow \quad \ln|y| = \frac{x^2}{2} + C
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.write(
        r"2. Take the exponential of both sides, writing $A$ for the constant $\pm e^C$."
    )

    latex_code = r"""
    y = A e^{x^2 / 2}
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.write(r"3. Substitute $x = 0$ and $y = 2$ to find $A = 2$.")

    latex_code = r"""
    y = 2 e^{x^2 / 2}
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### The same solution with SymPy")

    code_snippet = """
import sympy as sp
import streamlit as st

x = sp.symbols("x")
y = sp.Function("y")

equation = sp.Eq(y(x).diff(x), x * y(x))
solution = sp.dsolve(equation, y(x), ics={y(0): 2})

st.latex(sp.latex(solution))
"""
    st.code(code_snippet, language="python")
    exec(code_snippet)

with col2:
    st.video(
        "https://www.youtube.com/watch?v=ao9YmyNTLN4&list=PLHnDkwDE03A88Tj3mrg_LRpUWqyVipHkM&index=112"
    )
