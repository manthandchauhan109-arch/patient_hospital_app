import os
import streamlit as st
import pandas as pd

CSV_FILE = "pasint.csv"
COLUMNS = ["name", "address", "phone", "email"]


def load_patients():
    """Read existing patient data; return an empty table if the file is missing/empty."""
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        return pd.read_csv(CSV_FILE, dtype=str)  # dtype=str keeps phone numbers intact
    return pd.DataFrame(columns=COLUMNS)


pasint_df = load_patients()

# Display a title and description
st.title("Add new patient")
st.write("Please fill out the form below to add a new patient.")

# Create input fields for patient data
pasint_name = st.text_input("Patient name")
pasint_address = st.text_area("Patient address")
pasint_email = st.text_input("Patient email")
pasint_phone = st.text_input("Patient phone number")

# Check if the user has submitted the form
if st.button("Add patient"):
    # Check that the required fields are not empty
    if pasint_name.strip() and pasint_email.strip() and pasint_phone.strip():
        # Create a new patient row
        new_pasint = pd.DataFrame({
            "name": [pasint_name.strip()],
            "address": [pasint_address.strip()],
            "phone": [pasint_phone.strip()],
            "email": [pasint_email.strip()],
        })

        # Concatenate the new patient with the existing data
        pasint_df = pd.concat([pasint_df, new_pasint], ignore_index=True)

        # Save the updated data back to the CSV file
        pasint_df.to_csv(CSV_FILE, index=False)

        # Show success message
        st.success("Patient added successfully")

        # Show the updated patient list
        st.dataframe(pasint_df)
    else:
        st.error("Please fill in name, email and phone before submitting.")
