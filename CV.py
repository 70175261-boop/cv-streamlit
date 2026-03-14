import streamlit as st

st.title("My CV")

st.header("Personal Information")
st.write("Name: Muhammad Ahmad")
st.write("Email: 70175261@student.uol.edu.pk")
st.write("Phone: +92-323-4633780")
st.write("Location: Pakistan")

st.header("Career Objective")
st.write("I am a Information Technology student interested in Python and Artificial Intelligence.")

st.header("Education")
education = ["BS Embedded Systems - Continue", "Intermediate - ICS - Completed"]
for edu in education:
    st.write("•", edu)

st.header("Skills")
skills = ["Technology", "Fast Learner", "Good Teamwork"]
for skill in skills:
    st.write("•", skill)

st.header("Projects")
projects = ["Website Deployment", "AI Parking System"]
for project in projects:
    st.write("•", project)

st.header("Languages")
languages = ["English", "Urdu"]
for language in languages:
    st.write("•", language)

st.header("Contact")
st.write("Email: 70175261@student.uol.edu.pk")