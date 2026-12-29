import streamlit as st

st.set_page_config(page_title="Numerical Integration", page_icon="📐", layout="wide")
st.header("Numerical Integration")


col1, col2 = st.columns([4, 3])

with col1:
    st.write(
        "Some functions, such as $e^{-x^2}$, have no antiderivative made of elementary "
        "functions.  Their definite integrals are approximated by cutting the area into "
        "$n$ strips of equal width $h = (b - a) / n$, with heights $y_0, y_1, \\ldots, y_n$."
    )

    st.markdown("#### Trapezium rule")

    st.write(r"Joins the tops of each strip with a straight line.")

    latex_code = r"""
    \int_a^b y \, dx \approx \frac{h}{2} \left[ y_0 + 2 (y_1 + y_2 + \ldots + y_{n-1}) + y_n \right]
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### Simpson's rule")

    st.write(r"Fits a parabola to each pair of strips, so $n$ must be even.")

    latex_code = r"""
    \int_a^b y \, dx \approx \frac{h}{3} \left[ y_0 + 4 (y_1 + y_3 + \ldots + y_{n-1}) + 2 (y_2 + y_4 + \ldots + y_{n-2}) + y_n \right]
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### Comparing the two rules")

    n = st.slider("Number of strips (n)", min_value=2, max_value=20, value=4, step=2)

    code_snippet = """
import numpy as np
import streamlit as st
from scipy.integrate import quad, simpson

x = np.linspace(0, 1, n + 1)
y = np.exp(-(x**2))

reference, _ = quad(lambda value: np.exp(-(value**2)), 0, 1)

st.write(f"Trapezium rule: {np.trapezoid(y, x):.8f}")
st.write(f"Simpson's rule: {simpson(y, x=x):.8f}")
st.write(f"SciPy quad:     {reference:.8f}")
"""
    st.code(code_snippet, language="python")
    exec(code_snippet)

    st.markdown(
        "More on this in the [Integration](https://koysor.github.io/maths-python/integration.html) notebook."
    )

with col2:
    st.video(
        "https://www.youtube.com/watch?v=ba6j_9f_5e4&list=PLHnDkwDE03A88Tj3mrg_LRpUWqyVipHkM&index=118"
    )
