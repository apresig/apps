import streamlit as st
import pandas as pd

st.title("Streamlit OK")

df = pd.DataFrame(
    {"a": [1, 2, 3], "b": [10, 20, 30]}
)

st.dataframe(df)
