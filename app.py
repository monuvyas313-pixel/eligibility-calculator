import streamlit as st

st.title("Eligibility Calculator")

name = st.text_input("Enter Your Name")
year = st.number_input("Enter Your Birth Year", min_value=1900, max_value=2026, step=1)

if st.button("Check"):
    age = 2026 - year

    if year > 2008:
        st.error("Not Eligible")
    else:
        st.success("Eligible")
        st.write("Name:", name.strip().capitalize())
        st.write("Birth Year:", year)
        st.write("Age:", age)
