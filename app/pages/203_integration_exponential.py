import streamlit as st

st.set_page_config(
    page_title="Integration with Exponentials and Logarithms",
    page_icon="📐",
    layout="wide",
)
st.header("Integration with Exponentials and Logarithms")


col1, col2 = st.columns([4, 3])

with col1:
    st.write(
        "Integration reverses differentiation, so each result below can be checked by "
        "differentiating the right-hand side."
    )

    st.markdown("#### Standard results")

    latex_code = r"""
    \begin{aligned}
    \int e^{kx} \, dx &= \frac{1}{k} e^{kx} + C \\
    \int a^x \, dx &= \frac{a^x}{\ln a} + C \quad (a > 0, a \neq 1) \\
    \int \frac{1}{ax + b} \, dx &= \frac{1}{a} \ln|ax + b| + C \\
    \int \frac{f'(x)}{f(x)} \, dx &= \ln|f(x)| + C
    \end{aligned}
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### Worked example: an exponential")

    latex_code = r"""
    \int_0^1 6 e^{3x} \, dx = \left[ 2 e^{3x} \right]_0^1 = 2 (e^3 - 1) \approx 38.17
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### Worked example: a logarithm")

    st.write(
        r"The numerator is the derivative of the denominator, so the last standard result applies."
    )

    latex_code = r"""
    \int \frac{2x}{x^2 + 1} \, dx = \ln(x^2 + 1) + C
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### The same integrals with SymPy")

    code_snippet = """
import sympy as sp
import streamlit as st

x = sp.symbols("x")

area = sp.integrate(6 * sp.exp(3 * x), (x, 0, 1))
st.latex(sp.latex(area))

antiderivative = sp.integrate(2 * x / (x**2 + 1), x)
st.latex(sp.latex(antiderivative))
"""
    st.code(code_snippet, language="python")
    exec(code_snippet)

    st.markdown(
        "More on this in [The Indefinite Integral](https://koysor.github.io/maths-python/indefinite_integral.html) notebook."
    )

with col2:
    st.video(
        "https://www.youtube.com/watch?v=i3uX8VTZz6s&list=PLHnDkwDE03A88Tj3mrg_LRpUWqyVipHkM&index=104&pp=iAQB"
    )
