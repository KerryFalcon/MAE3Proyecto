from django.urls import path
from . import views

app_name = 'principal'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('api/dashboard/', views.dashboard_data, name='dashboard_data'),
]
