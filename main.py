import streamlit as st
import pyqrcode
from io import BytesIO

st.title("📱 QR Kod Oluşturucu")

# 1️⃣ Kullanıcıdan veri al
data = st.text_input("QR verisini giriniz (örnek: https://google.com)")

# 2️⃣ Boyut seçtir
boyut = st.slider("Boyut seç", 1, 25, 8)

# 3️⃣ Butona basıldığında QR oluştur
if st.button("QR oluştur"):
    if data.strip() != "":
        # QR kod oluştur
        qr = pyqrcode.create(data)

        # Geçici bellek alanına kaydet (dosya yazmadan)
        buffer = BytesIO()
        qr.png(buffer, scale=boyut)
        buffer.seek(0)

        # QR görüntüsünü göster
        st.image(buffer, caption="Oluşturulan QR Kodu")

        # İndirilebilir dosya olarak sun
        st.download_button(
            label="QR Kodunu indir",
            data=buffer,
            file_name="qr.png",
            mime="image/png"
        )
    else:
        st.warning("Lütfen QR verisini giriniz!")
