import streamlit as st
import pandas as pd
from datetime import date
import os

# --- KONFIGURASI DASAR ---
st.set_page_config(page_title="PPDB SDN Pasirbenteng", page_icon="🏫", layout="wide")

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

def save_data(data):
    file_name = 'data_pendaftar.csv'
    df = pd.DataFrame([data])
    if not os.path.isfile(file_name):
        df.to_csv(file_name, index=False)
    else:
        df.to_csv(file_name, mode='a', index=False, header=False)

# --- SIDEBAR NAVIGASI ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/5351/5351460.png", width=100)
st.sidebar.title("Menu Navigasi")
halaman = st.sidebar.radio("Pilih Halaman:", ["Formulir Pendaftaran", "Panel Admin"])

# --- HALAMAN 1: FORMULIR PENDAFTARAN (Bisa diakses siapa saja) ---
if halaman == "Formulir Pendaftaran":
    st.title("🚀 Pendaftaran Siswa Baru")
    st.subheader("SDN Pasirbenteng - Tahun Ajaran 2026/2027")
    st.info("Silakan isi formulir di bawah ini dengan data yang benar.")
    
    with st.form("form_pendaftaran", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            nama_lengkap = st.text_input("Nama Lengkap Siswa")
            nik = st.text_input("NIK (16 Digit)")
            tempat_lahir = st.text_input("Tempat Lahir")
        with col2:
            telepon = st.text_input("Nomor WA Orang Tua")
            tanggal_lahir = st.date_input("Tanggal Lahir", min_value=date(2017, 1, 1))
            jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])

        st.markdown("---")
        st.markdown("### 📂 Unggah Dokumen")
        file_kk = st.file_uploader("Upload Kartu Keluarga (Format: JPG/PNG/PDF)", type=['pdf', 'jpg', 'jpeg', 'png'])
        
        submitted = st.form_submit_button("Kirim Data Pendaftaran")

        if submitted:
            if nama_lengkap and nik and file_kk:
                # Simpan File
                nama_file_kk = f"KK_{nik}_{file_kk.name}"
                with open(os.path.join(UPLOAD_DIR, nama_file_kk), "wb") as f:
                    f.write(file_kk.getbuffer())

                # Simpan ke CSV
                data_siswa = {
                    "Waktu_Daftar": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M"),
                    "Nama": nama_lengkap,
                    "NIK": nik,
                    "WhatsApp": telepon,
                    "Status": "Menunggu Verifikasi"
                }
                save_data(data_siswa)
                st.success("✅ Data Anda berhasil dikirim! Silakan tunggu konfirmasi dari pihak sekolah.")
                st.balloons()
            else:
                st.warning("⚠️ Mohon lengkapi Nama, NIK, dan Upload KK!")

# --- HALAMAN 2: PANEL ADMIN (Diproteksi Password) ---
elif halaman == "Panel Admin":
    st.title("🔐 Panel Administrasi")
    
    # Input Password
    password = st.sidebar.text_input("Masukkan Password Admin", type="password")
    
    # Ganti 'admin123' dengan password yang kamu mau
    if password == "pasirbenteng2026": 
        st.success("Akses Diterima. Selamat datang, Admin.")
        
        if os.path.exists('data_pendaftar.csv'):
            df = pd.read_csv('data_pendaftar.csv')
            
            st.markdown("### 📊 Ringkasan Pendaftar")
            st.write(f"Total Pendaftar: **{len(df)} Siswa**")
            st.dataframe(df, use_container_width=True)
            
            # Tombol Download Data
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Excel (CSV)",
                data=csv,
                file_name='rekap_ppdb_pasirbenteng.csv',
                mime='text/csv',
            )
        else:
            st.info("Belum ada data siswa yang mendaftar.")
            
    elif password == "":
        st.warning("Silakan masukkan password di sidebar untuk melihat data.")
    else:
        st.error("❌ Password Salah! Anda tidak memiliki akses ke data ini.")