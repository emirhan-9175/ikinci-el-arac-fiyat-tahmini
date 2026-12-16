from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Passat Fiyat Tahmini")
st.title("Volkswagen Passat Fiyat Tahmini")
st.caption("Tahmini ilan fiyatı · Aralık 2025 ilan verisiyle eğitildi")

model_yolu = Path(__file__).parent / "models" / "passat_fiyat_modeli.joblib"
kayit = joblib.load(model_yolu)

with st.form("arac_bilgileri"):
    yil = st.number_input("Model yılı", min_value=1988, max_value=2025, value=2017)
    km = st.number_input("Kilometre", min_value=0, value=150_000, step=1_000)
    paket = st.selectbox("Motor ve paket", kayit["motor_paket_secenekleri"])
    hesapla = st.form_submit_button("Fiyat tahmin et")

if hesapla:
    arac = pd.DataFrame([{"year": yil, "km": km, "variant": paket}])
    fiyat = np.exp(kayit["model"].predict(arac)[0])
    fiyat_metni = f"{fiyat:,.0f}".replace(",", ".")
    st.metric("Tahmini ilan fiyatı", f"{fiyat_metni} TL")
