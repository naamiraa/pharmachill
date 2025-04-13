from django.shortcuts import render
from .models import Obat

def landing_page(request):
    booking = request.GET.get('booking_id')
    pasien = request.GET.get('pasien_id')
    dokter = request.GET.get('dokter_id')

    request.session['booking_id'] = booking
    request.session['pasien_id'] = pasien
    request.session['dokter_id'] = dokter
    print(booking)
    return render(request, 'landing_page.html', {'booking' : booking, 'pasien' : pasien, 'dokter': dokter})
# Create your views here.

def show_medicine(request):
    daftar_obat = Obat.objects.all()
    return render(request, 'show_obat.html', {
        'medicines': daftar_obat,
    })


