import streamlit as st

st.title("💼 My Projects")

projects = [
    {"name": "Sales Dashboard", "desc": "Analyzed business sales data."},
    {"name": "Student Manager", "desc": "CRUD system for students."},
    {"name": "Weather App", "desc": "Displays real-time weather."}
]

for proj in projects:
    with st.expander(proj["name"]):
        st.write(proj["desc"])

st.divider()

rating = st.slider("Rate my projects:", 1, 10, 5)

if st.button("Submit Rating"):
    st.success(f"Thanks! You rated: {rating}/10 ⭐")