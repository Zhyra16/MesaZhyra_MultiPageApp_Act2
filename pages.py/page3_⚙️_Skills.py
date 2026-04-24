import streamlit as st

st.title("💡 Skills")

skills = ["Communication", "Creativity", "Teamwork", "Coding", "Design"]

for skill in skills:
    st.progress(80)
    st.write(skill)
