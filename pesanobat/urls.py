from django.urls import path
from pesanobat.views import add_obat_to_cart, view_cart, get_cart_by_booking
urlpatterns = [
    path('cart/<int:obat_id>/', add_obat_to_cart, name='add_obat'),
    path('view_cart/', view_cart, name='view_cart'),
    path('get_cart/', get_cart_by_booking, name='get_cart')
]
