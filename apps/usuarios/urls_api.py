from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from . import views_api

app_name = 'usuarios_api'

urlpatterns = [
    # Autenticación JWT
    path('auth/login/', views_api.CustomTokenObtainPairView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/logout/', views_api.LogoutView.as_view(), name='logout'),
    path('auth/register/', views_api.RegisterView.as_view(), name='register'),
    
    # Gestión de contraseñas
    path('auth/change-password/', views_api.ChangePasswordView.as_view(), name='change_password'),
    path('auth/password-reset/', views_api.PasswordResetRequestView.as_view(), name='password_reset_request'),
    path('auth/password-reset/confirm/', views_api.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    
    # Perfil de usuario
    path('profile/', views_api.UserProfileView.as_view(), name='profile'),
    path('stats/', views_api.user_stats, name='user_stats'),
    
    # Endpoints legacy (mantener compatibilidad)
    path('me/', views_api.me, name='me'),
    path('password-reset/', views_api.password_reset_request, name='password_reset_request_legacy'),
    path('password-reset/confirm/', views_api.password_reset_confirm, name='password_reset_confirm_legacy'),
    
    # Salud de la API
    path('health/', views_api.health_check, name='health_check'),
]