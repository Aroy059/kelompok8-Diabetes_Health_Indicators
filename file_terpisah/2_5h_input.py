import streamlit as st

# ini adalah inputan text
na = st.text_input('Nama Pasien :')
st.write('nama yang diinputkan ', na)
# ini adalah inputan nomor
nomor = st.number_input('Masukkan kadar Glucose : ', min_value=0, max_value=200)
st.write('angka yang dipilih ', nomor)
# ini adalah inputan textarea
txt = st.text_area('Masukkan Catatan Pemeriksaan')
st.write('Inputan Textarea:', txt)
