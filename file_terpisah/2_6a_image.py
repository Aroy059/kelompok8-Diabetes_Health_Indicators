import os
import streamlit as st
from PIL import Image

# Letakkan gambar milik Anda (misalnya bimbingan.jpg) satu folder dengan file ini
if os.path.exists('bimbingan.jpg'):
    image = Image.open('bimbingan.jpg')
    st.image(image, caption='ini adalah gambar')
else:
    st.warning('File bimbingan.jpg belum ada. Letakkan gambar Anda di folder bab2.')
