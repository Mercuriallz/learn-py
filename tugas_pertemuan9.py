# import pandas as pd
# import matplotlib.pyplot as plt


# data = {
 
#   "Order_ID": ["ORD1001", "ORD1002", "ORD1003", "ORD1004", "ORD1005", "ORD1006", "ORD1007", "ORD1008", "ORD1009", "ORD1010", "ORD1011", "ORD1012", "ORD1013", "ORD1014", "ORD1015", "ORD1016", "ORD1017", "ORD1018", "ORD1019", "ORD1020", "ORD1021"],
  
#   "Tanggal": ["2025-01-10", "2025-01-10", "2025-01-30", "2025-02-05", "2025-02-08", "2025-02-15", "2025-03-01", "2025-03-10", "2025-04-02", "2025-04-18", "2025-05-05", "2025-05-23", "2025-06-10", "2025-06-15", "2025-07-05", "2025-07-18", "2025-08-01", "2025-08-27", "2025-09-05", "2025-09-16", "2025-10-05"],
  
#   "Produk": ["Laptop ASUS", "Mouse Logitech", "Mouse Logitech", "Keyboard Rexus", "Headset JBL", "Monitor Samsung", "Flashdisk Sandisk", "Printer Canon", "Webcam Logitech", "Laptop Lenovo", "Keyboard Logitech", "Headset Rexus", "Mouse Fantech", "Monitor LG", "Laptop HP", "Printer Epson", "Flashdisk Kingston", "Webcam Xiaomi", "Headset Sony", "Mouse Razer", "Monitor AOC"],
  
#   "Kategori": ["Komputer", "Aksesoris", "Aksesoris", "Aksesoris", "Elektronik", "Elektronik", "Aksesoris", "Elektronik", "Aksesoris", "Komputer", "Aksesoris", "Elektronik", "Aksesoris", "Elektronik", "Komputer", "Elektronik", "Aksesoris", "Aksesoris", "Elektronik", "Aksesoris", "Elektronik"],
  
#   "Harga": [8500000, 350000, 350000, 750000, 2100000, 9000, 1800000, 6000000, 9500000, 4000000, 700000, 1800000, 2500000, 2500000, 8800000, 3000000, 100000, 500000, 9000000, 2500000, 8200000],
  
#   "Jumlah": [1, 2, 3, 1, 1, 4, 1, 2, 1, 1, 2, 3, 1, 1, 1, 1, 5, 1, 1, 2, 1],
  
#   "Kota": ["Jakarta", "Bandung", "Surabaya", "Jakarta", "Medan", "Yogyakarta", "Jakarta", "Surabaya", "Bandung", "Jakarta", "Medan", "Yogyakarta", "Jakarta", "Surabaya", "Bandung", "Jakarta", "Medan", "Surabaya", "Yogyakarta", "Jakarta", "Bandung"],
  
#   "Total": [8500000, 700000, 1050000, 750000, 2100000, 36000, 1800000, 12000000, 9500000, 4000000, 1400000, 5400000, 2500000, 2500000, 8800000, 3000000, 500000, 500000, 9000000, 5000000, 8200000]

# }

# plt.style.use('ggplot')
# df = pd.DataFrame(data)


# df['Tanggal'] = pd.to_datetime(df['Tanggal'])
# df.head()

# print("Jumlah Data:", len(df))
# print("Tipe Data:")
# print(df.dtypes)

# print("5 Data Teratas:")
# print(df.head())

# df[['Harga', 'Jumlah', 'Total']].describe()

# print("Total Penjualan:", df['Total'].sum())

# penjualan_produk = df.groupby('Produk')['Total'].sum().sort_values(ascending=False)
# print("Penjualan Produk:" + str(penjualan_produk))

# penjualan_kategori = df.groupby('Kategori')['Total'].sum().sort_values(ascending=False)
# print("Penjualan Kategori:" + str(penjualan_kategori))

# penjualan_kota = df.groupby('Kota')['Total'].sum().sort_values(ascending=False)
# print("Penjualan Kota:" + str(penjualan_kota))

# df['Bulan'] = df['Tanggal'].dt.to_period('M')

# tren_bulanan = df.groupby('Bulan')['Total'].sum()

# plt.figure(figsize=(10,5))
# plt.plot(tren_bulanan.index.astype(str), tren_bulanan.values, marker='o')
# plt.title("Tren Penjualan Bulanan")
# plt.xlabel("Bulan")
# plt.ylabel("Total Penjualan (Rp)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()

# jumlah_produk = df.groupby('Produk')['Jumlah'].sum().sort_values(ascending=False)
# plt.figure(figsize=(10,6))
# jumlah_produk.plot(kind='barh')
# plt.title("Produk Paling Laris (Jumlah Terjual)")
# plt.xlabel("Jumlah Terjual")
# plt.ylabel("Produk")
# plt.tight_layout()
# plt.show()


# plt.figure(figsize=(10,6))
# penjualan_produk.plot(kind='bar')
# plt.title("Total Penjualan per Produk")
# plt.xlabel("Produk")
# plt.ylabel("Total (Rp)")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()


# plt.figure(figsize=(8,6))
# penjualan_kota.plot(kind='barh') 
# plt.title("Total Penjualan per Kota")
# plt.xlabel("Total (Rp)")
# plt.ylabel("Kota")
# plt.tight_layout()
# plt.show()




import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Order_ID": ["ORD1001", "ORD1002", "ORD1003", "ORD1004", "ORD1005", "ORD1006", "ORD1007", "ORD1008", "ORD1009", "ORD1010", "ORD1011", "ORD1012", "ORD1013", "ORD1014", "ORD1015", "ORD1016", "ORD1017", "ORD1018", "ORD1019", "ORD1020", "ORD1021"],
    "Tanggal": ["2025-01-10", "2025-01-10", "2025-01-30", "2025-02-05", "2025-02-08", "2025-02-15", "2025-03-01", "2025-03-10", "2025-04-02", "2025-04-18", "2025-05-05", "2025-05-23", "2025-06-10", "2025-06-15", "2025-07-05", "2025-07-18", "2025-08-01", "2025-08-27", "2025-09-05", "2025-09-16", "2025-10-05"],
    "Produk": ["Laptop ASUS", "Mouse Logitech", "Mouse Logitech", "Keyboard Rexus", "Headset JBL", "Monitor Samsung", "Flashdisk Sandisk", "Printer Canon", "Webcam Logitech", "Laptop Lenovo", "Keyboard Logitech", "Headset Rexus", "Mouse Fantech", "Monitor LG", "Laptop HP", "Printer Epson", "Flashdisk Kingston", "Webcam Xiaomi", "Headset Sony", "Mouse Razer", "Monitor AOC"],
    "Kategori": ["Komputer", "Aksesoris", "Aksesoris", "Aksesoris", "Elektronik", "Elektronik", "Aksesoris", "Elektronik", "Aksesoris", "Komputer", "Aksesoris", "Elektronik", "Aksesoris", "Elektronik", "Komputer", "Elektronik", "Aksesoris", "Aksesoris", "Elektronik", "Aksesoris", "Elektronik"],
    "Harga": [8500000, 350000, 350000, 750000, 2100000, 9000, 1800000, 6000000, 9500000, 4000000, 700000, 1800000, 2500000, 2500000, 8800000, 3000000, 100000, 500000, 9000000, 2500000, 8200000],
    "Jumlah": [1, 2, 3, 1, 1, 4, 1, 2, 1, 1, 2, 3, 1, 1, 1, 1, 5, 1, 1, 2, 1],
    "Kota": ["Jakarta", "Bandung", "Surabaya", "Jakarta", "Medan", "Yogyakarta", "Jakarta", "Surabaya", "Bandung", "Jakarta", "Medan", "Yogyakarta", "Jakarta", "Surabaya", "Bandung", "Jakarta", "Medan", "Surabaya", "Yogyakarta", "Jakarta", "Bandung"],
    "Total": [8500000, 700000, 1050000, 750000, 2100000, 36000, 1800000, 12000000, 9500000, 4000000, 1400000, 5400000, 2500000, 2500000, 8800000, 3000000, 500000, 500000, 9000000, 5000000, 8200000]
}

plt.style.use('ggplot')
df = pd.DataFrame(data)
df['Tanggal'] = pd.to_datetime(df['Tanggal'])

print("="*60)
print("1. Informasi Dasar")
print("="*60)
print("Jumlah Data:", len(df))
print("\nTipe Data:")
print(df.dtypes)
print("\n")

print("="*60)
print("2. Lima Data Teratas")
print("="*60)
print(df.head(10))
print("\n")

print("="*60)
print("3. Statistik Deskriptif")
print("="*60)
stats = df[['Harga', 'Jumlah', 'Total']].describe()
print(stats.to_string())
print("\n")

print("="*60)
print("4. Total Penjualan Keseluruhan")
print("="*60)
print(f"Total Penjualan: Rp {df['Total'].sum():,.0f}")
print("\n")

print("="*60)
print("5. Total Penjualan per produk")
print("="*60)
penjualan_produk = df.groupby('Produk')['Total'].sum().sort_values(ascending=False)
print(penjualan_produk)
print("\n")

print("="*60)
print("6. Total Penjualan Per Kota")
print("="*60)
penjualan_kota = df.groupby('Kota')['Total'].sum().sort_values(ascending=False)
print(penjualan_kota)
print("\n")

print("="*60)
print("7. Total Penjualan Per Kategori")
print("="*60)
penjualan_kategori = df.groupby('Kategori')['Total'].sum().sort_values(ascending=False)
print(penjualan_kategori)
print("\n")

print("="*60)
print("8. ANALISIS TREN BULANAN")
print("="*60)
df['Bulan'] = df['Tanggal'].dt.to_period('M')
tren_bulanan = df.groupby('Bulan')['Total'].sum()
print(tren_bulanan)
print("\n")

print("="*60)
print("MEMBUAT VISUALISASI...")
print("="*60)
print("\n")

plt.figure(figsize=(10,5))
plt.plot(tren_bulanan.index.astype(str), tren_bulanan.values, marker='o', linewidth=2, markersize=8,)
plt.title("Tren Penjualan Bulanan", fontsize=14, fontweight='bold')
plt.xlabel("Bulan", fontsize=12)
plt.ylabel("Total Penjualan (Rp)", fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# plt.figure(figsize=(10,5))
# df['Bulan'] = df['Tanggal'].dt.to_period('M')
# tren_bulanans = df.groupby('Bulan')['Total'].sum()
# tren_bulanans.plot(kind="barh", color="skyBlue", edgecolor="black") 
# plt.plot(tren_bulanan.index.astype(str), tren_bulanan.values, marker='o', linewidth=2, markersize=8,)
# plt.title("Tren Penjualan Bulanan", fontsize=14, fontweight='bold')
# plt.xlabel("Bulan", fontsize=12)
# plt.ylabel("Total Penjualan (Rp)", fontsize=12)
# plt.xticks(rotation=45)
# plt.grid(True, alpha=0.3)
# plt.tight_layout()
# plt.show()

jumlah_produk = df.groupby('Produk')['Jumlah'].sum().sort_values(ascending=False)
plt.figure(figsize=(10,6))
jumlah_produk.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title("Produk Paling Laris (Jumlah Terjual)", fontsize=14, fontweight='bold')
plt.xlabel("Jumlah Terjual", fontsize=12)
plt.ylabel("Produk", fontsize=12)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
penjualan_produk.plot(kind='bar', color='coral', edgecolor='black')
plt.title("Total Penjualan per Produk", fontsize=14, fontweight='bold')
plt.xlabel("Total (Rp)", fontsize=12)
plt.ylabel("Produk", fontsize=12)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,6))
penjualan_kota.plot(kind='bar', color='lightgreen', edgecolor='black')
plt.title("Total Penjualan per Kota", fontsize=14, fontweight='bold')
plt.xlabel("Total (Rp)", fontsize=12)
plt.ylabel("Kota", fontsize=12)
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.show()

print("="*60)
print("ANALISIS SELESAI!")
print("="*60)