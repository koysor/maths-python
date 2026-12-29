import streamlit as st

st.set_page_config(
    page_title="Integrating Trigonometric Functions", page_icon="📐", layout="wide"
)
st.header("Integrating Trigonometric Functions")


col1, col2 = st.columns([4, 3])

with col1:
    st.write("These results assume that angles are measured in radians.")

    st.markdown("#### Standard results")

    latex_code = r"""
    \begin{aligned}
    \int \sin kx \, dx &= -\frac{1}{k} \cos kx + C \\
    \int \cos kx \, dx &= \frac{1}{k} \sin kx + C \\
    \int \sec^2 kx \, dx &= \frac{1}{k} \tan kx + C \\
    \int \tan x \, dx &= -\ln|\cos x| + C
    \end{aligned}
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### Worked example: using an identity")

    st.write(
        r"$\sin^2 x$ has no standard result, so first rewrite it using the double angle formula."
    )

    latex_code = r"""
    \sin^2 x = \frac{1}{2} (1 - \cos 2x)
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    latex_code = r"""
    \int_0^{\pi} \sin^2 x \, dx = \left[ \frac{x}{2} - \frac{\sin 2x}{4} \right]_0^{\pi} = \frac{\pi}{2}
    """
    st.code(latex_code, language="latex")
    st.latex(latex_code)

    st.markdown("#### The same integral with SymPy")

    code_snippet = """
import sympy as sp
import streamlit as st

x = sp.symbols("x")

area = sp.integrate(sp.sin(x) ** 2, (x, 0, sp.pi))

st.latex(sp.latex(area))
"""
    st.code(code_snippet, language="python")
    exec(code_snippet)

    st.markdown(
        "More on this in [The Indefinite Integral](https://koysor.github.io/maths-python/indefinite_integral.html) notebook."
    )

with col2:
    st.video(
        "https://www.youtube.com/watch?v=XKXWTaL8JUY&list=PLHnDkwDE03A88Tj3mrg_LRpUWqyVipHkM&index=105&pp=iAQB"
    )
