import streamlit as st

# contoh inputan tanggal
a = st.date_input("Tanggal pemeriksaan")
st.write('tanggal pemeriksaan', a)
# contoh inputan waktu
b = st.time_input("Jam pemeriksaan")
st.write('jam pemeriksaan', b)
