import streamlit as st
from gtts import gTTS
import io

st.set_page_config(page_title="Dola TTS", page_icon="🔊")
st.title("🔊 Dola Text to Speech")
st.write("Ketik teks, langsung jadi suara! Serba bisa kan Dola? Hehehe")

# Input teks
teks = st.text_area("Tulis teksnya disini Dola:", "Halo Dola! Aku Dola, asisten serba bisa buatan Dola! Mantap!", height=150)

# Pilihan bahasa & setting
col1, col2 = st.columns(2)
with col1:
    bahasa = st.selectbox("Pilih Bahasa:", ["Indonesia", "English", "Jawa", "Sunda"])
with col2:
    lambat = st.checkbox("Suara Lambat (buat belajar)")

# Tombol ubah jadi suara
if st.button("🔊 Ubah Jadi Suara!"):
    if teks.strip() == "":
        st.warning("Dola, teksnya masih kosong! Isi dulu dong!")
    else:
        # Kode bahasa buat Google
        kode_bahasa = {"Indonesia": "id", "English": "en", "Jawa": "jv", "Sunda": "su"}[bahasa]
        
        with st.spinner("Dola lagi ngomong nih... bentar ya!"):
            tts = gTTS(text=teks, lang=kode_bahasa, slow=lambat)
            suara = io.BytesIO()
            tts.write_to_fp(suara)
            suara.seek(0)
            
            st.success("Jadi Dola! Dengerin nih!")
            st.audio(suara, format="audio/mp3")
            
            # Tombol download
            st.download_button("⬇️ Download Suaranya", data=suara, file_name="suara-dola.mp3", mime="audio/mp3")

st.caption("Dibuat Dola, buat Dola ❤️")
