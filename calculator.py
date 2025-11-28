import streamlit as st
import math

st.title("Kalkulator Sederhana")

# pilih operasi
operasi = st.selectbox(
    "Pilih operasi:",
    ["Tambah", "Kurang", "Kali", "Bagi", "Tan (dalam derajat)"]
)

# input angka
angka1 = st.number_input("Angka pertama", value=0.0)
angka2 = st.number_input("Angka kedua (abaikan kalau pilih Tan)", value=0.0)

hasil = None

if st.button("Hitung"):
    if operasi == "Tambah":
        hasil = angka1 + angka2
    elif operasi == "Kurang":
        hasil = angka1 - angka2
    elif operasi == "Kali":
        hasil = angka1 * angka2
    elif operasi == "Bagi":
        if angka2 == 0:
            st.error("Tidak bisa dibagi 0")
        else:
            hasil = angka1 / angka2
    elif operasi == "Tan (dalam derajat)":
        # angka1 dianggap sebagai sudut derajat
        rad = math.radians(angka1)
        hasil = math.tan(rad)

    if hasil is not None:
        st.success(f"Hasil: {hasil}")
