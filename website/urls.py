from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('academics/', views.academics, name='academics'),
    path('facilities/', views.facilities, name='facilities'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('bitm/', views.bitm, name='bitm'),
    path('bhm/', views.bhm, name='bhm'),
    path('bsccsit/', views.bsccsit, name='bsccsit'),
    path('b-sc-csit/', views.bsccsit, name='b-sc-csit'),
    path('bbm/', views.bbm, name='bbm'),
    path('bca/', views.bca, name='bca'),
    path('dashboard/', views.dashboard, name='dashboard'),
]