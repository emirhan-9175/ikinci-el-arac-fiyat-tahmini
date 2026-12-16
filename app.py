from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Passat Fiyat Tahmini")
st.title("Volkswagen Passat Fiyat Tahmini")
st.caption("Tahmini ilan fiyatı · Aralık 2025 ilan verisiyle eğitildi")

proje = Path(__file__).parent
kayit = joblib.load(proje / "models" / "passat_fiyat_modeli.joblib")
paketler = kayit["motor_paket_secenekleri"]


PARCA_SATIRLARI = [
    [("sol_on_camurluk", "Sol ön çamurluk"), ("kaput", "Kaput"),
     ("sag_on_camurluk", "Sağ ön çamurluk")],
    [("sol_on_kapi", "Sol ön kapı"), ("tavan", "Tavan"),
     ("sag_on_kapi", "Sağ ön kapı")],
    [("sol_arka_kapi", "Sol arka kapı"), None,
     ("sag_arka_kapi", "Sağ arka kapı")],
    [("sol_arka_camurluk", "Sol arka çamurluk"), ("bagaj_kapagi", "Bagaj kapağı"),
     ("sag_arka_camurluk", "Sağ arka çamurluk")],
]

PARCA_DURUMLARI = {
    "bilinmiyor": ("Bilinmiyor", "#e5e7eb"),
    "orijinal": ("Orijinal", "#bbf7d0"),
    "lokal_boyali": ("Lokal boyalı", "#fef08a"),
    "boyali": ("Boyalı", "#fed7aa"),
    "degismis": ("Değişmiş", "#fecaca"),
}



ilan_no = st.text_input("Kayıtlı ilan numarası")

if st.button("İlanı getir"):
    st.session_state.pop("getirilen_ilan_fiyati", None)
    ilanlar = pd.read_csv(
        proje / "data" / "ornek_ilanlar.csv",
        dtype={"ilan_id": "string"},
    )
    eslesen = ilanlar[ilanlar["ilan_id"].str.strip() == ilan_no.strip()]

    if eslesen.empty:
        st.warning("Bu ilan numarası örnek veri dosyamızda bulunamadı.")
    else:
        ilan = eslesen.iloc[0]
        ilan_aciklamasi = ilan.get("aciklama")
        st.session_state["arac_aciklamasi"] = (
            "" if pd.isna(ilan_aciklamasi) else str(ilan_aciklamasi)
        )

        tramer = ilan.get("tramer_tutari_tl")
        st.session_state["tramer_girdisi"] = (
            "" if pd.isna(tramer) else str(int(tramer))
        )

        st.session_state["getirilen_ilan_fiyati"] = float(ilan["fiyat"])

        st.session_state["arac_yili"] = int(ilan["model_yili"])
        st.session_state["arac_km"] = int(ilan["km"])

        aciklama = str(ilan["aciklama"]).strip().casefold()
        eslesen_paket = next(
            (
                paket for paket in paketler
                if paket.casefold() == aciklama.split(". ", 1)[0].rstrip(".")
            ),
            None,
        )
        st.session_state["arac_paketi"] = eslesen_paket


        for satir in PARCA_SATIRLARI:
            for parca in satir:
                if parca is not None:
                    alan, _ = parca
                    durum = str(ilan.get(alan, "")).strip().lower()
                    st.session_state[f"kaporta_{alan}"] = (
                        durum if durum in PARCA_DURUMLARI else "bilinmiyor"
                    )
        st.success("İlan bilgileri forma aktarıldı.")
        if eslesen_paket is None:
            st.info("Motor ve paketi listeden seçebilirsin.")

with st.form("arac_bilgileri"):
    yil = st.number_input(
        "Model yılı", min_value=1988, max_value=2025,
        value=st.session_state.get("arac_yili", 2017),
    )
    km = st.number_input(
        "Kilometre", min_value=0, step=1000,
        value=st.session_state.get("arac_km", 150_000),
    )

    kayitli_paket = st.session_state.get("arac_paketi")
    paket = st.selectbox(
        "Motor ve paket",
        paketler,
        index=paketler.index(kayitli_paket) if kayitli_paket in paketler else None,
        placeholder="Motor ve paket seç",
    )

    hesapla = st.form_submit_button("Fiyat tahmin et")

if hesapla:
    if paket is None:
        st.warning("Tahmin almak için motor ve paket seç.")
    else:
        arac = pd.DataFrame([{"year": yil, "km": km, "variant": paket}])
        fiyat = np.exp(kayit["model"].predict(arac)[0])
        st.metric("Tahmini ilan fiyatı", f"{fiyat:,.0f}".replace(",", ".") + " TL")


        ilan_fiyati = st.session_state.get("getirilen_ilan_fiyati")
        if ilan_fiyati is not None:
            ilan_metni = f"{ilan_fiyati:,.0f}".replace(",", ".")
            st.metric("Satıcının istediği ilan fiyatı", f"{ilan_metni} TL")

            if (
                yil == st.session_state.get("arac_yili")
                and km == st.session_state.get("arac_km")
                and paket == st.session_state.get("arac_paketi")
            ):
                fark_metni = f"{abs(fiyat - ilan_fiyati):,.0f}".replace(",", ".")
                if round(fiyat) == round(ilan_fiyati):
                    st.caption("Tahmin ve ilan fiyatı aynı.")
                else:
                    yon = "altında" if fiyat < ilan_fiyati else "üstünde"
                    st.caption(f"Model tahmini ilan fiyatının {fark_metni} TL {yon}.")
            else:
                st.caption("Tahmin, formdaki güncel araç bilgileriyle hesaplandı.")

        egitim_verisi = kayit["emsal_verisi"]
        ayni_yil_paket = egitim_verisi[
            (egitim_verisi["year"] == yil)
            & (egitim_verisi["variant"] == paket)
        ]
        yakin_emsal_sayisi = int(
            ayni_yil_paket["km"].between(km - 20_000, km + 20_000).sum()
        )

        st.caption(
            f"Eğitim verisinde aynı yıl ve pakette {len(ayni_yil_paket)} ilan var. "
            f"Seçilen kilometrenin ±20.000 km çevresinde {yakin_emsal_sayisi} ilan var."
        )

        if yakin_emsal_sayisi == 0:
            st.info("Eğitim verisinde yakın emsal bulunamadı.")





st.text_area(
    "İlan açıklaması",
    key="arac_aciklamasi",
    placeholder="İlan açıklamasını buraya yapıştırabilirsin.",
    height=140,
)

st.text_input(
    "Tramer tutarı (TL)",
    key="tramer_girdisi",
    placeholder="Örn. 6670",
    help="Tutar bilinmiyorsa boş bırak. Kayıt yoksa 0 gir.",
)
st.caption("Tramer tutarı araç bilgisi olarak gösterilir. Tahmin modeli yıl, kilometre ve motor/paket bilgilerini kullanır.")

st.subheader("Kaporta durumu")
st.caption("Şemanın üst tarafı aracın önünü gösterir.")

for satir in PARCA_SATIRLARI:
    for sutun, parca in zip(st.columns(3), satir):
        if parca is not None:
            alan, etiket = parca
            anahtar = f"kaporta_{alan}"
            st.session_state.setdefault(anahtar, "bilinmiyor")

            with sutun:
                durum = st.selectbox(
                    etiket,
                    list(PARCA_DURUMLARI),
                    format_func=lambda deger: PARCA_DURUMLARI[deger][0],
                    key=anahtar,
                )
                durum_adi, renk = PARCA_DURUMLARI[durum]
                st.markdown(
                    f'<div style="background:{renk};color:#111827;'
                    f'padding:8px;border-radius:6px;text-align:center;'
                    f'margin-bottom:12px">{durum_adi}</div>',
                    unsafe_allow_html=True,
                )
