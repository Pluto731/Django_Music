from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('music/<int:id>/', views.music, name='music'),
    path('songSheetList/', views.songSheetList, name='songSheetList'),
    path('songSheetDetail/<int:id>/', views.songSheetDetail, name='songSheetDetail'),
    path('search/', views.search, name='search'),
    path('history/', views.history, name='history'),
]
