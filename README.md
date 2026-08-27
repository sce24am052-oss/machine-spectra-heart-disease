# 🫀 MACHINE SPECTRA

## Heart Disease Diagnosis Tool

**Individual Student Project**

> A binary classifier to predict the presence of heart disease using clinical parameters.

### Overview

MACHINE SPECTRA demonstrates an end-to-end machine-learning workflow:

1. Clinical dataset preparation
2. Data preprocessing
3. Binary classification
4. Model evaluation
5. Model serialization
6. Interactive Streamlit interface
7. GitHub-based deployment

### Technology

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- GitHub

### Repository structure

```text
MACHINE_SPECTRA/
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── data/
│   └── README.md
└── model/
    └── README.md
```

### Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Train the model

Place your correctly formatted dataset at:

```text
data/heart_disease.csv
```

Then run:

```bash
python train_model.py
```

The trained model will be written to:

```text
model/heart_disease_model.pkl
```

### GitHub + Streamlit

Push this folder to a GitHub repository. On Streamlit Community Cloud, select the repository, branch, and `app.py` as the entrypoint.

### Important

This is an educational machine-learning project. Predictions are not medical diagnoses and should not be used to make clinical decisions.
