from django.db import models

class Obat(models.Model):
    nama_obat = models.CharField(max_length=255)
    deskripsi = models.TextField()
    satuan = models.CharField(max_length=50)
    kemasan = models.CharField(max_length=50)
    isi = models.PositiveIntegerField()
    jenis = models.CharField(max_length=100)
    produksi = models.CharField(max_length=100)
    harga = models.PositiveIntegerField()

    def __str__(self):
        return self.nama_obat
# Create your models here.
