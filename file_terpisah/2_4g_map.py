import streamlit as st
import pandas as pd
import numpy as np

# Dataset diabetes TIDAK memiliki kolom lintang/bujur.
# Koordinat di bawah hanya ILUSTRASI (acak, sekitar Jakarta), bukan lokasi pasien.
st.caption('Koordinat ilustrasi, bukan data pasien pada dataset')
rng = np.random.default_rng(1)
df = pd.DataFrame(rng.standard_normal((200, 2)) / [200, 200] + [-6.2, 106.82],
                  columns=['lat', 'lon'])
st.map(df)
