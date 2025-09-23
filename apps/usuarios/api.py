from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import authenticate
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.template.loader import render_to_string
from django.contrib.sites.shortcuts import get_current_site
from .models import User
from .serializers import UserRegistrationSerializer, UserProfileSerializer
import json


class CustomTokenObtainPairView(TokenObtainPairView):
    """Vista personalizada para obtener tokens JWT"""
    
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            # Agregar información adicional del usuario
            username = request.data.get('username')
            user = User.objects.get(username=username)
            
            response.data.update({
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'experience_level': user.experience_level,
                    'points': user.points,
                    'level': user.level,
                }
            })
        
        return response


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """Registrar nuevo usuario"""
    serializer = UserRegistrationSerializer(data=request.data)
    
    if serializer.is_valid():
        user = serializer.save()
        
        # Generar tokens JWT
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'message': 'Usuario registrado exitosamente',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
            },
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    """Obtener perfil del usuario autenticado"""
    serializer = UserProfileSerializer(request.user)
    return Response(serializer.data)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    """Actualizar perfil del usuario"""
    serializer = UserProfileSerializer(request.user, data=request.data, partial=True)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def password_reset_request(request):
    """Solicitar recuperación de contraseña"""
    email = request.data.get('email')
    
    if not email:
        return Response({'error': 'Email es requerido'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        user = User.objects.get(email=email)
        
        # Generar token de recuperación
        token = default_token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        
        # Construir URL de recuperación
        current_site = get_current_site(request)
        reset_url = f"http://{current_site.domain}/auth/password-reset-confirm/{uid}/{token}/"
        
        # Preparar contexto del email
        context = {
            'user': user,
            'reset_url': reset_url,
            'site_name': current_site.name,
        }
        
        # Renderizar template del email
        subject = f"Recuperación de contraseña - {current_site.name}"
        message = render_to_string('emails/password_reset.html', context)
        
        # Enviar email (en producción configurar SMTP)
        try:
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [email],
                html_message=message,
                fail_silently=False,
            )
            
            return Response({
                'message': 'Se ha enviado un email con instrucciones para recuperar tu contraseña'
            })
            
        except Exception as e:
            # En desarrollo, retornamos el link directamente
            return Response({
                'message': 'Email de recuperación preparado (modo desarrollo)',
                'reset_url': reset_url,
                'token': token,
                'uid': uid,
            })
    
    except User.DoesNotExist:
        # Por seguridad, no revelamos si el email existe o no
        return Response({
            'message': 'Si el email existe en nuestro sistema, recibirás instrucciones de recuperación'
        })


@api_view(['POST'])
@permission_classes([AllowAny])
def password_reset_confirm(request):
    """Confirmar nueva contraseña"""
    uid = request.data.get('uid')
    token = request.data.get('token')
    new_password = request.data.get('new_password')
    
    if not all([uid, token, new_password]):
        return Response({'error': 'Todos los campos son requeridos'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # Decodificar UID
        user_id = force_str(urlsafe_base64_decode(uid))
        user = User.objects.get(pk=user_id)
        
        # Verificar token
        if default_token_generator.check_token(user, token):
            # Cambiar contraseña
            user.set_password(new_password)
            user.save()
            
            return Response({'message': 'Contraseña actualizada exitosamente'})
        else:
            return Response({'error': 'Token inválido o expirado'}, status=status.HTTP_400_BAD_REQUEST)
    
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        return Response({'error': 'Token inválido'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    """Cambiar contraseña del usuario autenticado"""
    current_password = request.data.get('current_password')
    new_password = request.data.get('new_password')
    
    if not all([current_password, new_password]):
        return Response({'error': 'Contraseña actual y nueva son requeridas'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Verificar contraseña actual
    if not request.user.check_password(current_password):
        return Response({'error': 'Contraseña actual incorrecta'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Cambiar contraseña
    request.user.set_password(new_password)
    request.user.save()
    
    return Response({'message': 'Contraseña actualizada exitosamente'})