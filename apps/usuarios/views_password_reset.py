from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from django.urls import reverse
from django.http import JsonResponse
import requests
from django.conf import settings


class PasswordResetRequestView(View):
    """Vista para mostrar formulario de solicitud de recuperación"""
    
    def get(self, request):
        return render(request, 'auth/password_reset_request.html')
    
    def post(self, request):
        email = request.POST.get('email')
        
        if not email:
            messages.error(request, 'Por favor ingresa tu email.')
            return render(request, 'auth/password_reset_request.html')
        
        try:
            # Llamar a nuestra API
            api_url = f"http://localhost:8000/auth/api/auth/password-reset/"
            response = requests.post(api_url, json={'email': email})
            
            if response.status_code == 200:
                messages.success(request, 
                    'Se ha enviado un email con instrucciones para restablecer tu contraseña. '
                    'Revisa tu bandeja de entrada y sigue las instrucciones.')
                return redirect('usuarios:password_reset_done')
            else:
                messages.error(request, 'Hubo un error al procesar tu solicitud. Inténtalo de nuevo.')
        
        except Exception as e:
            messages.error(request, 'Error de conexión. Inténtalo más tarde.')
        
        return render(request, 'auth/password_reset_request.html')


class PasswordResetDoneView(View):
    """Vista para mostrar confirmación de email enviado"""
    
    def get(self, request):
        return render(request, 'auth/password_reset_done.html')


class PasswordResetConfirmView(View):
    """Vista para confirmar nueva contraseña con token"""
    
    def get(self, request, uid=None, token=None):
        # Si vienen por URL con parámetros
        if uid and token:
            request.session['reset_uid'] = uid
            request.session['reset_token'] = token
        
        context = {
            'uid': request.session.get('reset_uid'),
            'token': request.session.get('reset_token'),
            'valid_link': bool(request.session.get('reset_uid') and request.session.get('reset_token'))
        }
        
        return render(request, 'auth/password_reset_confirm.html', context)
    
    def post(self, request, uid=None, token=None):
        # Obtener datos del formulario
        new_password = request.POST.get('new_password')
        new_password_confirm = request.POST.get('new_password_confirm')
        
        # Obtener uid y token de la sesión o parámetros
        reset_uid = request.session.get('reset_uid') or uid
        reset_token = request.session.get('reset_token') or token
        
        if not all([new_password, new_password_confirm, reset_uid, reset_token]):
            messages.error(request, 'Por favor completa todos los campos.')
            return self.get(request, uid, token)
        
        if new_password != new_password_confirm:
            messages.error(request, 'Las contraseñas no coinciden.')
            return self.get(request, uid, token)
        
        try:
            # Llamar a nuestra API
            api_url = f"http://localhost:8000/auth/api/auth/password-reset/confirm/"
            data = {
                'uid': reset_uid,
                'token': reset_token,
                'new_password': new_password,
                'new_password_confirm': new_password_confirm
            }
            
            response = requests.post(api_url, json=data)
            
            if response.status_code == 200:
                # Limpiar sesión
                request.session.pop('reset_uid', None)
                request.session.pop('reset_token', None)
                
                messages.success(request, '¡Tu contraseña ha sido restablecida exitosamente! Ya puedes iniciar sesión.')
                return redirect('usuarios:login')
            else:
                error_data = response.json()
                if 'error' in error_data:
                    messages.error(request, error_data['error'])
                else:
                    messages.error(request, 'Token inválido o expirado. Solicita un nuevo enlace de recuperación.')
        
        except Exception as e:
            messages.error(request, 'Error de conexión. Inténtalo más tarde.')
        
        return self.get(request, uid, token)


class PasswordResetCompleteView(View):
    """Vista para mostrar confirmación de contraseña cambiada"""
    
    def get(self, request):
        return render(request, 'auth/password_reset_complete.html')