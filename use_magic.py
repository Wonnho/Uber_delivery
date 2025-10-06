import streamlit as st
import pandas as pd
df=pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40] })

df
print('=========================')
st.write("Here's our first attempt at using data to create a table:")
st.write(df)

print('=========================random number ranging 10 to 20 =========================')
import numpy as np

dataframe = np.random.randn(10,20)  # Same as st.write(df)
st.dataframe(dataframe)
