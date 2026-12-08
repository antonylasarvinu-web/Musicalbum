
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_album, name='add_album'),
    path('list/', views.album_list, name='album_list'),
    path('edit/<int:id>/', views.edit_album, name='edit_album'),
    path('delete/<int:id>/', views.delete_album, name='delete_album'),
]
