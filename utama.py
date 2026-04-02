import streamlit as st
import pandas as pd
import os

# Konfigurasi Halaman
st.set_page_config(page_title="Katalog Anggrek", layout="wide")

# 1. Tampilkan Banner Canva
if os.path.exists("anggrekku.jpg"):
    st.image("anggrekku.jpg", use_container_width=True)

st.title("🌸 Koleksi Anggrek Berdasarkan Kategori")
st.divider()

try:
    if os.path.exists("data_anggrek2.csv"):
        df = pd.read_csv("data_anggrek2.csv")
        df = df.dropna(subset=["foto"])

        daftar_kategori = df["kategori"].unique()

        for kat in daftar_kategori:
            st.header(f"🌿 Anggrek Jenis {kat.capitalize()}")
            data_per_kat = df[df["kategori"] == kat]

            for index, row in data_per_kat.reset_index().iterrows():
                nama_foto = str(row["foto"]).strip()

                # Layout: 2 kolom → kiri gambar, kanan info
                col_img, col_info = st.columns([1, 2])

                with col_img:
                    if os.path.exists(nama_foto):
                        st.image(nama_foto, use_container_width=True)
                    else:
                        st.warning(f"Foto {nama_foto} tidak ditemukan")

                with col_info:
                    st.subheader(row["nama"])
                    st.markdown(f"### **Rp {row['harga']:,}**")
                    st.markdown(f"**Status:** {row['status']}")

                    # --- DESKRIPSI DALAM KOTAK ABU-ABU ---
                    if "deskripsi" in row and pd.notna(row["deskripsi"]):
                        st.info(row["deskripsi"])

                st.divider()
    else:
        st.error("File 'data_anggrek2.csv' tidak ditemukan!")

except Exception as e:
    st.error(f"Terjadi kesalahan: {e}")

# --- BAGIAN KONTAK & ALAMAT (FOOTER) ---
st.write("HUBUNGI :")
st.write("Arhvie : +6285930470429")
st.divider()

st.subheader("📞 Hubungi Kami")
col_info1, col_info2 = st.columns(2)

with col_info1:
    st.markdown("""
    **Alamat Galeri:**  
    Jl. Anggrek Indah No. 123,  
    Kecamatan Bunga, Kota Flora,  
    Jawa Barat.
    """)

with col_info2:
    # Ganti nomor HP di bawah ini dengan nomor Anda (gunakan format 62)
    no_hp = "6285930470429"
    pesan_wa = "Halo, saya tertarik memesan anggrek di katalog Anda. Bunga apa saja yang tersedia saat ini?"
    link_wa = f"https://wa.me/{no_hp}?text={pesan_wa.replace(' ', '%20')}"

    st.markdown("**WhatsApp:**")
    st.link_button("💬 Pesan Sekarang via WhatsApp", link_wa)

st.caption("© 2026 Toko Anggrek Digital MAN 1 Yogyakarta - Semua Hak Dilindungi")