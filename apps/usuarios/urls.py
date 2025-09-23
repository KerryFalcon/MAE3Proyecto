from django.urls import path
from django.http import JsonResponse
from . import views_html as views

app_name = 'usuarios'

def users_api(request):
    return JsonResponse({'message': 'Users API working'})

urlpatterns = [
    # Autenticación clásica (templates HTML)
    path('login/', views.HtmlLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('register/', views.RegisterView.as_view(), name='register'),
    
    # API simple
    path('api/users/', users_api, name='users_api'),
]
