
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

products_path = DATA_DIR / "products.csv"
txn_path = DATA_DIR / "sample_transactions.csv"

st.title("Supermarket App — Clean Streamlit Version")

st.subheader("Checking CSV files")

if products_path.exists():
    st.success(f"Loaded: {products_path}")
    st.dataframe(pd.read_csv(products_path))
else:
    st.error("products.csv NOT FOUND")

if txn_path.exists():
    st.success(f"Loaded: {txn_path}")
    st.dataframe(pd.read_csv(txn_path))
else:
    st.error("sample_transactions.csv NOT FOUND")

