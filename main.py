import streamlit as st
import random

st.title("The Awesome Number Generator")

if st.button("Generate Random Number"):
    number = random.randint(1, 10)
    st.success(f"Your random number is: {number}")