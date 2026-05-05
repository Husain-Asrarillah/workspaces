import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Konfigurasi Halaman
st.set_page_config(page_title="Southwind Dashboard", page_icon="📊", layout="wide")

# 2. Fungsi untuk Memuat dan Membersihkan Data (dengan Caching)
@st.cache_data
def load_data():
    # Membaca file Excel
    file_path = 'Southwind.xlsx'
    df_orders = pd.read_excel(file_path, sheet_name='Orders')
    df_returns = pd.read_excel(file_path, sheet_name='Returns')
    
    # Membersihkan spasi di nama kolom
    df_orders.columns = df_orders.columns.str.strip()
    df_returns.columns = df_returns.columns.str.strip()

    # Konversi kolom tanggal menjadi format Datetime
    if 'tanggal_pemesanan' in df_orders.columns:
        df_orders['tanggal_pemesanan'] = pd.to_datetime(df_orders['tanggal_pemesanan'])
        df_orders['Year'] = df_orders['tanggal_pemesanan'].dt.year
        df_orders['Month'] = df_orders['tanggal_pemesanan'].dt.to_period('M').astype(str)
    
    # Menggabungkan data Orders (Indonesian) dengan Returns (English)
    # id_pemesanan di Orders == Order ID di Returns
    df_merged = pd.merge(
        df_orders, 
        df_returns, 
        left_on='id_pemesanan', 
        right_on='Order ID', 
        how='left'
    )
    
    # Mengisi data retur yang kosong dengan 'No'
    df_merged['Returned'] = df_merged['Returned'].fillna('No')
    
    return df_merged

# Eksekusi pemuatan data
try:
    df = load_data()
except Exception as e:
    st.error(f"Gagal memuat data: {e}")
    st.stop()

# 3. Desain Tampilan Utama
st.title("📊 Southwind Retail Dashboard")
st.caption("Dibuat oleh: Husain Asrarillah | NIM: 09020624035")
st.divider()
st.markdown("Analisis performa penjualan berdasarkan data **Southwind.xlsx** yang telah disesuaikan.")

# 4. Sidebar untuk Filter Data
st.sidebar.header("🔍 Filter Data")

# Filter Tahun
tahun_unik = sorted(df['Year'].dropna().unique())
tahun_terpilih = st.sidebar.multiselect("Pilih Tahun:", tahun_unik, default=tahun_unik)

# Filter Wilayah (Kolom 'wilayah')
wilayah_unik = sorted(df['wilayah'].dropna().unique())
wilayah_terpilih = st.sidebar.multiselect("Pilih Wilayah:", wilayah_unik, default=wilayah_unik)

# Menerapkan filter ke dataframe
df_filtered = df[(df['Year'].isin(tahun_terpilih)) & (df['wilayah'].isin(wilayah_terpilih))]

# 5. Membuat KPI (Key Performance Indicators)
st.subheader("💡 Ringkasan Performa")
col1, col2, col3, col4 = st.columns(4)

total_sales = df_filtered['Penjualan'].sum()
total_profit = df_filtered['keuntungan'].sum()
total_orders = df_filtered['id_pemesanan'].nunique()
return_rate = (len(df_filtered[df_filtered['Returned'] == 'Yes']) / len(df_filtered)) * 100 if len(df_filtered) > 0 else 0

col1.metric("Total Penjualan", f"Rp {total_sales:,.0f}")
col2.metric("Total Keuntungan", f"Rp {total_profit:,.0f}")
col3.metric("Total Pesanan", f"{total_orders:,}")
col4.metric("Tingkat Retur", f"{return_rate:.1f}%")

st.divider()

# 6. Visualisasi Data (Interactive Charts)
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Tren Penjualan Bulanan")
    trend_sales = df_filtered.groupby('Month')['Penjualan'].sum().reset_index()
    fig_trend = px.line(trend_sales, x='Month', y='Penjualan', markers=True, 
                        title="Pertumbuhan Penjualan Per Bulan",
                        labels={'Penjualan': 'Total Penjualan'},
                        line_shape='spline')
    st.plotly_chart(fig_trend, use_container_width=True)

with col_chart2:
    st.subheader("Penjualan Per Kategori")
    cat_sales = df_filtered.groupby('Kategori_produk')['Penjualan'].sum().reset_index()
    fig_cat = px.bar(cat_sales, x='Kategori_produk', y='Penjualan', color='Kategori_produk',
                     title="Kontribusi Penjualan Tiap Kategori",
                     labels={'Penjualan': 'Total Penjualan', 'Kategori_produk': 'Kategori'})
    st.plotly_chart(fig_cat, use_container_width=True)

# Baris Grafik Kedua
col_chart3, col_chart4 = st.columns(2)

with col_chart3:
    st.subheader("Distribusi Keuntungan Per Wilayah")
    region_profit = df_filtered.groupby('wilayah')['keuntungan'].sum().reset_index()
    fig_region = px.pie(region_profit, names='wilayah', values='keuntungan', hole=0.4,
                        title="Proporsi Profit per Wilayah")
    st.plotly_chart(fig_region, use_container_width=True)

with col_chart4:
    st.subheader("Sub-Kategori Sering Diretur")
    df_returns_only = df_filtered[df_filtered['Returned'] == 'Yes']
    top_returns = df_returns_only.groupby('sub_kategori_produk')['id_pemesanan'].count().reset_index().sort_values(by='id_pemesanan', ascending=False).head(5)
    fig_returns = px.bar(top_returns, x='id_pemesanan', y='sub_kategori_produk', orientation='h',
                         title="Top 5 Produk Paling Banyak Retur",
                         labels={'id_pemesanan': 'Jumlah Retur', 'sub_kategori_produk': 'Sub-Kategori'})
    st.plotly_chart(fig_returns, use_container_width=True)

# 7. Menampilkan Raw Data (Dibatasi 100 baris agar ringan)
with st.expander("Tampilkan Data Mentah (Top 100 Rows)"):
    # Kita hanya ambil 100 baris teratas (.head(100))
    st.dataframe(df_filtered.head(100).style.background_gradient(cmap='Greens', subset=['Penjualan', 'keuntungan']))