import streamlit as st
import pandas as pd 
import numpy as np

st.sidebar.title("Sideber")
st.sidebar.slider("Adjust slider",0,100)


st.header("Title is header")
st.title("Title is title")
st.write("This can be used in multiple occasions.")


name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}!")
