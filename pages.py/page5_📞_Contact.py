import streamlit as st

st.title("📞 Contact Me")

with st.form("contact_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Email")
    message = st.text_area("Message")

    submitted = st.form_submit_button("Send")

    if submitted:
        if name and email and message:
            st.success("Message sent successfully! ✅")
        else:
            st.error("Please fill in all fields.")