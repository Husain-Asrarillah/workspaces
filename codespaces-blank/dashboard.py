import streamlit as st

st.title("Praktikum Part II: Widget Interaktif")

# 1. Text & Number Input
nama = st.text_input("Masukkan Nama Anda:")
umur = st.number_input("Masukkan Umur:", min_value=0, max_value=100)

# 2. Button
if st.button('Sapa Saya'):
    st.write(f"Halo {nama}! Umur kamu {umur} tahun.")

# 3. Checkbox
setuju = st.checkbox('Saya setuju dengan syarat dan ketentuan')
if setuju:
    st.write("Terima kasih telah setuju!")

# 4. Selectbox (Drop down)
genre = st.selectbox(
    'Pilih Genre Film Favorit:',
    ('Action', 'Comedy', 'Drama', 'Horror')
)
st.write(f"Genre pilihanmu: {genre}")

# 5. Slider
level = st.slider('Pilih Level Keahlian Python:', 0, 100, 50)
st.write(f"Level kamu: {level}%")

st.divider() # Garis pembatas
st.header("Bagian 2: Sidebar & Layout")

# Menambahkan widget ke Sidebar
with st.sidebar:
    st.title("Pengaturan User")
    tema = st.radio("Pilih Tema Aplikasi:", ["Terang", "Gelap"])
    st.info(f"Tema aktif: {tema}")

# Mengatur tata letak dengan Columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("Kolom 1")
    st.write("Ini konten di sebelah kiri.")

with col2:
    st.subheader("Kolom 2")
    if st.button("Klik di Kanan"):
        st.write("Tombol kanan ditekan!")

# Expander (Sembunyikan konten besar)
with st.expander("Klik untuk baca detail lebih lanjut"):
    st.write("""
    Ada seorang pemuda yang sangat ingin menjadi ahli memanah. Ia berlatih setiap hari, tapi sayangnya, ia punya masalah fokus: penglihatannya agak kabur jika melihat benda jauh.

    Suatu hari, ia menembakkan anak panah ke arah pohon di kejauhan. Sret! Anak panah itu melesat dan tepat mengenai titik tengah sasaran yang digambar di pohon tersebut.

    Temannya takjub dan bertanya, "Luar biasa! Bagaimana kamu bisa sangat akurat padahal matamu minus?"

    Pemuda itu menjawab sambil nyengir, "Gampang. Aku panah dulu pohonnya, baru setelah itu aku lari ke sana dan gambar lingkaran sasarannya di sekitar anak panahku."
    """)

    import time

@st.cache_data # Menandai fungsi ini agar hasilnya disimpan di memori
def ambil_data_berat():
    time.sleep(3) # Simulasi loading data 3 detik
    return {"status": "Berhasil", "data": [1, 2, 3, 4, 5]}

st.header("Bagian 3: Caching")
if st.button("Load Data Berat"):
    hasil = ambil_data_berat()
    st.write(hasil)
    st.success("Data berhasil dimuat!")