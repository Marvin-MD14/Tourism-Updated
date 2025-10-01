from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from Tourism import settings

from . import views

urlpatterns = [
    path ('', views.index2, name = 'index2'),
    path ('index', views.index, name = 'index'),
    path ('index2', views.index2, name = 'index2'),
    path ('index3', views.index3, name = 'index3'),
    path ('about', views.about, name = 'about'),
    path ('destination', views.destination, name = 'destination'),
    path ('destination-details', views.destinationDetails, name = 'destinationDetails'),
    path ('tour', views.tour, name = 'tour'),
    path ('tour-details', views.tourDetails, name = 'tourDetails'),
    path ('blog', views.blog, name = 'blog'),
    path ('blog-details', views.blogDetails, name = 'blogDetails'),
    path ('contact', views.contact, name = 'contact'),
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)+static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
