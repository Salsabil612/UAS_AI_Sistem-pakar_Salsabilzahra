# app.py
import streamlit as st
from pakar import diagnosa_penyakit

st.set_page_config(page_title="Sistem Pakar Diagnosa Penyakit", page_icon="🩺")

st.title("🩺 Sistem Pakar Diagnosa Penyakit")
st.write("Masukkan gejala yang Anda rasakan, lalu sistem akan memberikan kemungkinan penyakit.")

# Input gejala
gejala_input = st.text_input(
    "Masukkan gejala (pisahkan dengan koma, contoh: demam, batuk, mual):"
)

# Jalankan diagnosa
if st.button("🔍 Jalankan Diagnosa"):
    if gejala_input.strip():
        gejala_list = [g.strip().lower() for g in gejala_input.split(",")]
        hasil = diagnosa_penyakit(gejala_list)

        st.subheader("📋 Hasil Diagnosa:")
        for h in hasil:
            st.write(f"**{h['penyakit']}** - Keyakinan: {h['cf']*100:.0f}%")
    else:
        st.warning("Silakan masukkan minimal satu gejala.")

st.markdown("---")
st.caption("Dibuat dengan ❤️ menggunakan Python & Streamlit")
