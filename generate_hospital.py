import os
from datetime import date

import streamlit as st
import pandas as pd

CSV_FILE = "hospital.csv"
COLUMNS = ["id", "pasintno", "name", "date"]


def load_hospital():
    """Load hospital records or return an empty DataFrame."""
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        return pd.read_csv(CSV_FILE)

    return pd.DataFrame(columns=COLUMNS)


st.title("Hospital Management")
st.caption("Fill in the patient details below.")

hospital_df = load_hospital()

hospital_id = st.number_input(
    "Hospital ID", min_value=100, step=1
)

pasintno = st.number_input(
    "Patient No", min_value=1, step=1
)

name = st.text_input("Patient Name")

if st.button("Add Hospital Record"):

    if name.strip():

        if int(hospital_id) in pd.to_numeric(
            hospital_df["id"], errors="coerce"
        ).values:

            st.error(
                "This hospital ID already exists. "
                "Please use a different ID."
            )

        else:
            new_row = pd.DataFrame({
                "id": [int(hospital_id)],
                "pasintno": [int(pasintno)],
                "name": [name.strip()],
                "date": [date.today().isoformat()],
            })

            hospital_df = pd.concat(
                [hospital_df, new_row],
                ignore_index=True
            )

            hospital_df.to_csv(CSV_FILE, index=False)

            st.success("Hospital record added successfully!")
            st.dataframe(hospital_df, use_container_width=True)

    else:
        st.error("Please enter the patient name.")

st.subheader("All Hospital Records")
st.dataframe(load_hospital(), use_container_width=True)
