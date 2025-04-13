import pandas as pd
from daftarobat.models import Obat 

# Path ke file CSV
csv_file_path = r'C:\Users\user\Downloads\Copy of [SHARED] DATASET OBAT + Image - Sheet1.csv'

# Baca file CSV
df = pd.read_csv(csv_file_path)

# Iterasi dan buat instance Obat
for index, row in df.iterrows():
    Obat.objects.create(
        nama_obat=row['Nama Obat'],
        deskripsi=row['Deskripsi Obat'],
        satuan=row['Satuan Obat'],
        kemasan=row['Kemasan Obat'],
        isi=int(row['Isi Obat']),
        jenis=row['Jenis Obat'],
        produksi=row['Produksi Obat'],
        harga=int(row['Harga']),
    )

print("✅ Data Obat dari CSV berhasil dimasukkan ke database.")
