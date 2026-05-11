from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('data/', views.view_data, name='view_data'),
    path('predict/', views.predict, name='predict'),
]