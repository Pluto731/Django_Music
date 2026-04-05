from django.urls import path
from . import views

urlpatterns = [
    path('addCollect/<int:id>/', views.addCollect, name='addCollect'),
    path('cancelCollect/<int:id>/', views.cancelCollect, name='cancelCollect'),
    path('addRate/', views.addRate, name='addRate'),
    path('profile/', views.profile, name='profile'),
]
