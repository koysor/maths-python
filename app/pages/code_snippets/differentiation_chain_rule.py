import streamlit as st
from sympy import diff, sqrt, symbols

x = symbols("x")
y = sqrt(x**3 + 1)

# Compute the derivative using chain rule
dy_dx = diff(y, x)

st.write(dy_dx)
