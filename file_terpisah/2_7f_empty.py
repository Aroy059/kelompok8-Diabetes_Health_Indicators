import streamlit as st
import time

# cara pertama menggunakan with
with st.empty():
    for seconds in range(10):
        st.write(f"⏳ {seconds} detik akan selesai")
        time.sleep(1)
    st.write("✔️ 10 detik sudah selesai!")
# cara kedua menggunakan objek
klik = st.empty()
for detik in range(10):
    klik.write(f"⏳ {detik} detik kedua akan selesai")
    time.sleep(1)
klik.write("✔️ 10 detik kedua sudah selesai!")
