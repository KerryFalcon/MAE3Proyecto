from django.urls import path, include
from django.http import JsonResponse
from . import views_html as views
from . import views_password_reset as password_views

app_name = 'usuarios'

def users_api(request):
    return JsonResponse({'message': 'Users API working'})

urlpatterns = [
    # Autenticación clásica (templates HTML)
    path('login/', views.HtmlLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('register/', views.RegisterView.as_view(), name='register'),
    
    # Recuperación de contraseña (páginas web)
    path('password-reset/', password_views.PasswordResetRequestView.as_view(), name='password_reset_request'),
    path('password-reset/done/', password_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('password-reset/confirm/<str:uid>/<str:token>/', password_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password-reset/complete/', password_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    
    # API REST completa
    path('api/', include('apps.usuarios.urls_api')),
    
    # API simple de diagnóstico (legacy)
    path('api/users/', users_api, name='users_api'),
]
