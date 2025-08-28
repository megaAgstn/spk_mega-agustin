import streamlit as st

st.title("📌 Aplikasi Multi Fitur dengan Streamlit")

tab1, tab2, tab3 = st.tabs(["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

# ================= Fitur 1: Kalkulator =================
with tab1:
    st.header("Kalkulator Sederhana")
    a = st.number_input("Masukkan angka pertama", value=0.0)
    b = st.number_input("Masukkan angka kedua", value=0.0)
    operasi = st.selectbox("Pilih operator", ["+", "-", "×", "÷"])

    if st.button("Hitung"):
        if operasi == "+":
            hasil = a + b
        elif operasi == "-":
            hasil = a - b
        elif operasi == "×":
            hasil = a * b
        elif operasi == "÷":
            hasil = "Error (bagi 0)" if b == 0 else a / b
        st.success(f"Hasil: {hasil}")

# ================= Fitur 2: Konversi Suhu =================
with tab2:
    st.header("Konversi Suhu")
    suhu = st.number_input("Masukkan suhu", value=0.0)
    satuan = st.selectbox("Satuan asal", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi"):
        if satuan == "Celcius":
            reamur = (4/5) * suhu
            fahrenheit = (9/5) * suhu + 32
            st.success(f"{suhu}°C = {reamur}°R | {fahrenheit}°F")
        elif satuan == "Reamur":
            celcius = (5/4) * suhu
            fahrenheit = (9/4) * suhu + 32
            st.success(f"{suhu}°R = {celcius}°C | {fahrenheit}°F")
        elif satuan == "Fahrenheit":
            celcius = (5/9) * (suhu - 32)
            reamur = (4/9) * (suhu - 32)
            st.success(f"{suhu}°F = {celcius}°C | {reamur}°R")

# ================= Fitur 3: Deret Fibonacci =================
with tab3:
    st.header("Deret Fibonacci")

    n = st.number_input("Masukkan jumlah elemen (n)", min_value=1, step=1)

    def fibonacci(n):
        seq = [0, 1]
        for i in range(2, n):
            seq.append(seq[-1] + seq[-2])
        return seq[:n]

    if st.button("Generate"):
        hasil = fibonacci(int(n))
        st.success(f"Deret Fibonacci {n} elemen: {hasil}")
