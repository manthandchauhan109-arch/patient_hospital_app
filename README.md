# Patient & Hospital Management App

A multi-page **Patient & Hospital Record Management** web app built with Python, [Streamlit](https://streamlit.io/), and [Pandas](https://pandas.pydata.org/). It uses `st.navigation` and `st.Page` in `main_1.py` to switch between registering patients and generating hospital records backed by local CSV files.

## Features

- **Multi-Page Navigation (`main_1.py`)**:
  - **Add patient (`add_pasints.py`)**: Register new patients with name, address, email, and phone number (`pasint.csv`), preserving phone numbers as text (`dtype=str`).
  - **Generate hospital record (`generate_hospital.py`)**: Record hospital entries with a unique Hospital ID (minimum `100`), Patient No, Patient Name, and automatic today's date (`date.today().isoformat()`) in `hospital.csv`.
- **Safe CSV Handling**: Automatically returns an empty DataFrame if `pasint.csv` or `hospital.csv` is missing or empty, and creates each file on first submission.
- **Validation & Live Table Preview**: Validates required fields, prevents duplicate Hospital IDs using `pd.to_numeric(..., errors="coerce")`, and displays saved records with `st.dataframe`.

## Project Structure

```text
patient_hospital_app/
├── main_1.py                # Multi-page Streamlit navigation entrypoint
├── add_pasints.py           # Add patient page (writes pasint.csv)
├── generate_hospital.py     # Generate hospital record page (writes hospital.csv)
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
└── README.md                # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/patient_hospital_app.git
   cd patient_hospital_app
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run main_1.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.
