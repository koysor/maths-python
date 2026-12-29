import streamlit as st

st.set_page_config(page_title="Parametric Integration", page_icon="📐", layout="wide")
st.header("Parametric Integration")
st.write(
    "Parametric integration finds the area under a curve whose coordinates are both "
    "given in terms of a third variable, the parameter $t$."
)

col1, col2 = st.columns([4, 3])

with col1:
    st.write(
        r"Replace $dx$ with $\frac{dx}{dt} \, dt$, and change the limits from values of $x$ to the matching values of $t$:"
    )

    latex_code = r"""
    \int_{x_1}^{x_2} y \, dx = \int_{t_1}^{t_2} y(t) \frac{dx}{dt} \, dt
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### Worked example")

    st.write(r"Find the area under the curve below for $0 \leq t \leq 2$.")

    latex_code = r"""
    x = t^2, \quad y = t^3
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.write(r"Differentiate $x$ to get $\frac{dx}{dt} = 2t$, then integrate:")

    latex_code = r"""
    \int_0^2 t^3 \times 2t \, dt = \int_0^2 2t^4 \, dt = \left[ \frac{2t^5}{5} \right]_0^2 = \frac{64}{5}
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### The same area with SymPy")

    code_snippet = """
import sympy as sp
import streamlit as st

t = sp.symbols("t")
x = t**2
y = t**3

area = sp.integrate(y * x.diff(t), (t, 0, 2))

st.latex(sp.latex(area))
"""
    st.code(code_snippet, language="python")
    exec(code_snippet)

with col2:
    st.video(
        "https://www.youtube.com/watch?v=p6YBlqon8TE&list=PLHnDkwDE03A88Tj3mrg_LRpUWqyVipHkM&index=102&pp=iAQB"
    )
