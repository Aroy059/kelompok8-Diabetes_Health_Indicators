import streamlit as st

st.title("Aplikasi Streamlit")
# Menghentikan eksekusi aplikasi dan menampilkan pesan
if st.button("Stop Aplikasi"):
    st.warning("Aplikasi dihentikan!")
    st.stop()
# Kode di bawah ini tidak akan dieksekusi jika st.stop() dijalankan
st.write("Baris ini tidak akan dieksekusi jika aplikasi dihentikan.")
