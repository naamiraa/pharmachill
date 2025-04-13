from django.urls import path
from daftarobat.views import landing_page, show_medicine

urlpatterns = [
    path('', landing_page, name='landing_page'),
    path('medicine_list/', show_medicine, name='medicine_list')
]