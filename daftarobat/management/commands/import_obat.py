from django.core.management.base import BaseCommand
import pandas as pd
from daftarobat.models import Obat
import os

class Command(BaseCommand):
    help = 'Import data obat dari CSV'

    def handle(self, *args, **options):
        # Cari file CSV di beberapa lokasi mungkin
        possible_paths = [
            'data/obat.csv',
            'obat.csv',
            os.path.join(os.path.dirname(__file__), '../../data/obat.csv')
        ]
        
        csv_path = None
        for path in possible_paths:
            if os.path.exists(path):
                csv_path = path
                break
                
        if not csv_path:
            self.stdout.write(self.style.ERROR('File CSV tidak ditemukan'))
            return

        try:
            df = pd.read_csv(csv_path)
            for index, row in df.iterrows():
                Obat.objects.get_or_create(
                    nama_obat=row['Nama Obat'],
                    defaults={
                        'deskripsi': row['Deskripsi Obat'],
                        'satuan': row['Satuan Obat'],
                        'kemasan': row['Kemasan Obat'],
                        'isi': int(row['Isi Obat']),
                        'jenis': row['Jenis Obat'],
                        'produksi': row['Produksi Obat'],
                        'harga': int(row['Harga'])
                    }
                )
            self.stdout.write(self.style.SUCCESS('✅ Data obat berhasil diimport'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Error: {str(e)}'))