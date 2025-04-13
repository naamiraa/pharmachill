from django.db import models
import uuid
from daftarobat.models import Obat

class Cart(models.Model):
    nomor_pesanan = models.CharField(max_length=50, unique=True, editable=False)
    booking_id = models.IntegerField(null=True, blank=True)
    dokter_id = models.IntegerField(null=True, blank=True)
    pasien_id = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_checked_out = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.nomor_pesanan:
            self.nomor_pesanan = f"CART-{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Cart {self.nomor_pesanan} - {self.pasien_nama}"

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    obat = models.ForeignKey(Obat, on_delete=models.CASCADE)
    jumlah = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.obat.nama_obat} x{self.jumlah}"
