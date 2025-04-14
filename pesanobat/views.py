import requests
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Obat, Cart, CartItem
from django.http import JsonResponse
from .models import Cart
from django.shortcuts import render

@csrf_exempt
def add_obat_to_cart(request, obat_id):

    try:
        booking = request.session.get('booking_id')
        pasien = request.session.get('pasien_id')
        dokter= request.session.get('dokter_id')
    except (TypeError, ValueError):
        return JsonResponse({
        'success': False,
        'message': 'ID pasien atau dokter tidak valid.',
        'pasien_id': request.GET.get('pasien_id'),
        'dokter_id': request.GET.get('dokter_id')
    }, status=400)

    obat = get_object_or_404(Obat, id=obat_id)
    jumlah = int(request.POST.get('jumlah', 1))

    cart, created = Cart.objects.get_or_create(
        booking_id = booking,
        dokter_id=dokter,
        pasien_id=pasien,
        is_checked_out=False
    )

    cart_item, item_created = CartItem.objects.get_or_create(
        cart=cart,
        obat=obat,
        defaults={'jumlah': jumlah}
    )

    if not item_created:
        cart_item.jumlah += jumlah
        cart_item.save()
    request.session['cart_items_count'] = CartItem.objects.filter(cart=cart).count()
    request.session.modified = True
    return JsonResponse({
        'success': True,
        'message': f'Obat \"{obat.nama_obat}\" berhasil ditambahkan ke cart.',
        'cart_id': cart.id
    })




    #     try:
    #         booking_id = request.GET.get('booking.id')
    #         jumlah = int(request.GET.get('jumlah', 1))

    #         # Ambil data booking dari MediChill
    #         booking_res = requests.get(f"http://localhost:8001/api/booking/{booking_id}/")
    #         if booking_res.status_code != 200:
    #             return JsonResponse({'success': False, 'error': 'Gagal mengambil data booking'}, status=404)

    #         booking_data = booking_res.json()
    #         dokter_id = booking_data['dokter']['id']
    #         pasien_id = booking_data['pasien']['id']
    #         dokter_nama = booking_data['dokter']['nama_lengkap']
    #         pasien_nama = booking_data['pasien']['nama_lengkap']

    #         obat = get_object_or_404(Obat, id=obat_id)

    #         cart, created = Cart.objects.get_or_create(
    #             dokter_id=dokter_id,
    #             pasien_id=pasien_id,
    #             is_checked_out=False,
    #             defaults={
    #                 'dokter_nama': dokter_nama,
    #                 'pasien_nama': pasien_nama
    #             }
    #         )

    #         cart_item, item_created = CartItem.objects.get_or_create(
    #             cart=cart,
    #             obat=obat,
    #             defaults={'jumlah': jumlah}
    #         )

    #         if not item_created:
    #             cart_item.jumlah += jumlah
    #             cart_item.save()

    #         return JsonResponse({
    #             'success': True,
    #             'message': f'Obat "{obat.nama_obat}" berhasil ditambahkan ke cart.',
    #             'cart_id': cart.id
    #         })

    #     except Exception as e:
    #         return JsonResponse({'success': False, 'error': str(e)}, status=400)

    # return JsonResponse({'success': False, 'error': 'Hanya menerima GET request.'}, status=405)

def view_cart(request):
    booking_id = request.session.get('booking_id')
    pasien_id = request.session.get('pasien_id')
    dokter_id = request.session.get('dokter_id')

    if not booking_id or not pasien_id or not dokter_id:
        return render(request, 'cart.html', {
            'error': 'Data booking, pasien, atau dokter tidak ditemukan di session.'
        })

    try:
        cart = Cart.objects.get(
            booking_id=booking_id,
            pasien_id=pasien_id,
            dokter_id=dokter_id,
            is_checked_out=False
        )
        cart_items = CartItem.objects.filter(cart=cart)
    except Cart.DoesNotExist:
        cart_items = []

    # Hitung total harga
    total = sum(item.obat.harga * item.jumlah for item in cart_items)

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })
    

def get_cart_by_booking(request):
    booking_id = request.GET.get('booking_id')  # Ambil booking_id dari query parameter

    # Simpan ke session
    request.session['booking_id'] = booking_id

    cart_items = []
    total = 0

    try:
        cart = Cart.objects.get(
            booking_id=booking_id,
            is_checked_out=False
        )
        cart_items = CartItem.objects.filter(cart=cart)
        total = sum(item.obat.harga * item.jumlah for item in cart_items)
    except Cart.DoesNotExist:
        cart = None

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


