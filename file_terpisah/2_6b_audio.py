import os
import streamlit as st

# Siapkan folder "audio" berisi file milik Anda: baby.mp3 dan baby.mp4
if os.path.exists("audio/baby.mp3"):
    st.audio("audio/baby.mp3")
else:
    st.warning('File audio/baby.mp3 belum ada.')
if os.path.exists("audio/baby.mp4"):
    st.video("audio/baby.mp4")
else:
    st.warning('File audio/baby.mp4 belum ada.')
