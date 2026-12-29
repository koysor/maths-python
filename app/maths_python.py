import streamlit as st

st.set_page_config(page_title="Maths Python", page_icon="📐", layout="wide")
st.header("Snippets of Python and LaTeX Code for Maths Operations")

st.sidebar.title("📐 Maths Python")
st.sidebar.info(
    "Interactive Python code snippets for mathematics and statistics, "
    "covering calculus, integration, linear algebra, probability, and algebra "
    "with worked examples and visualisations."
)


st.write(
    "Source code for this application can be found at https://github.com/koysor/maths-python ."
)


st.image("app/assets/images/maths_python", caption="Maths Python App", width=450)
