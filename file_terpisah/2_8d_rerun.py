import streamlit as st

st.title("Aplikasi Dasar Streamlit")
# Mengambil input dari pengguna
nama = st.text_input("Nama")
umur = st.number_input("Umur", min_value=0, max_value=100, step=1)

# Menambahkan tombol rerun
rerun_button = st.button("Rerun")

# Mengeksekusi ulang aplikasi jika tombol rerun ditekan
if rerun_button:
    st.rerun()

# Menampilkan hasil input
st.write("Nama:", nama)
st.write("Umur:", umur)
