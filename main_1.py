import streamlit as st

# Page files must be in the same folder as main_1.py
add_pasint = st.Page(
    page="add_pasints.py",
    title="Add patient",
    icon="🙍‍♂️",
    default=True,
)

generate_hospital = st.Page(
    page="generate_hospital.py",
    title="Generate hospital record",
    icon="🏥",
)

pg = st.navigation(
    {
        "Patient": [add_pasint],
        "Hospital": [generate_hospital],
    }
)
pg.run()
