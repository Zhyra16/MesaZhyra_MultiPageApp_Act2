import streamlit as st

st.title("👩 About Me")

st.write("""
My name is Zhyra. I am passionate, creative, and hardworking.
I love learning new things especially in technology and design.
""")

age = st.slider("My Age", 10, 30, 17)
st.write("Age selected:", age)
