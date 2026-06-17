# Verifiable Behavioral Analytics System (VBAS)

Production-grade insider threat detection using CMU CERT r4.2.

## Setup
1. Download CERT r4.2 CSVs to `dataset/` [web:1][web:19]
2. `pip install -r requirements.txt`
3. Backend: `uvicorn app.main:app --reload`
4. Dashboard: `streamlit run frontend/dashboard.py`

## Usage
- Train via /train or dashboard
- Infer risks for users
- View attested dashboard

Security: TEE-sim, encrypted storage, no raw logs printed.
ML: SMOTE+PCA+AdaBoost+IsolationForest proxy for autoencoder.[web:11][web:15]
