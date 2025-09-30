from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.conf import settings
from django.urls import reverse
import logging

from .serializers import (
    UserSerializer, UserRegistrationSerializer, LoginSerializer,
    ChangePasswordSerializer, PasswordResetRequestSerializer,
    PasswordResetConfirmSerializer, UserProfileUpdateSerializer
)
from .models import User

logger = logging.getLogger(__name__)

User = get_user_model()


class CustomTokenObtainPairView(TokenObtainPairView):
    """Vista personalizada para obtener tokens JWT"""
    
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            # Obtener el usuario para incluir información adicional
            serializer = LoginSerializer(data=request.data)
            if serializer.is_valid():
                user = serializer.validated_data['user']
                user_data = UserSerializer(user).data
                
                response.data['user'] = user_data
                response.data['message'] = f'¡Bienvenido de vuelta, {user.first_name}!'
                
                logger.info(f'Usuario {user.username} ha iniciado sesión exitosamente')
        
        return response


class RegisterView(APIView):
    """Vista para registro de nuevos usuarios"""
    
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                user = serializer.save()
                
                # Generar tokens JWT para el nuevo usuario
                refresh = RefreshToken.for_user(user)
                access_token = refresh.access_token
                
                user_data = UserSerializer(user).data
                
                logger.info(f'Nuevo usuario registrado: {user.username}')
                
                return Response({
                    'message': f'¡Bienvenido a MAES3, {user.first_name}! Tu cuenta ha sido creada exitosamente.',
                    'user': user_data,
                    'tokens': {
                        'refresh': str(refresh),
                        'access': str(access_token),
                    }
                }, status=status.HTTP_201_CREATED)
                
            except Exception as e:
                logger.error(f'Error al registrar usuario: {str(e)}')
                return Response({
                    'error': 'Error interno del servidor'
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        return Response({
            'errors': serializer.errors,
            'message': 'Por favor corrige los errores en el formulario.'
        }, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(APIView):
    """Vista para obtener y actualizar perfil de usuario"""
    
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        """Obtener perfil del usuario actual"""
        serializer = UserSerializer(request.user)
        return Response({
            'user': serializer.data
        })
    
    def put(self, request):
        """Actualizar perfil del usuario"""
        serializer = UserProfileUpdateSerializer(
            request.user, 
            data=request.data, 
            partial=True
        )
        
        if serializer.is_valid():
            user = serializer.save()
            user_data = UserSerializer(user).data
            
            logger.info(f'Usuario {user.username} actualizó su perfil')
            
            return Response({
                'message': 'Perfil actualizado exitosamente',
                'user': user_data
            })
        
        return Response({
            'errors': serializer.errors,
            'message': 'Error al actualizar el perfil'
        }, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    """Vista para cambiar contraseña"""
    
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = ChangePasswordSerializer(
            data=request.data, 
            context={'request': request}
        )
        
        if serializer.is_valid():
            user = request.user
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            logger.info(f'Usuario {user.username} cambió su contraseña')
            
            return Response({
                'message': 'Contraseña cambiada exitosamente'
            })
        
        return Response({
            'errors': serializer.errors,
            'message': 'Error al cambiar la contraseña'
        }, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetRequestView(APIView):
    """Vista para solicitar restablecimiento de contraseña"""
    
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        
        if serializer.is_valid():
            email = serializer.validated_data['email']
            
            try:
                user = User.objects.get(email=email)
                
                # Generar token de restablecimiento
                token = default_token_generator.make_token(user)
                uid = urlsafe_base64_encode(force_bytes(user.pk))
                
                # Crear URL de restablecimiento
                frontend_url = getattr(settings, 'FRONTEND_URL', 'http://localhost:3000')
                reset_url = f"{frontend_url}/auth/password-reset/{uid}/{token}/"
                
                # Preparar email
                subject = 'Restablecimiento de contraseña - MAES3'
                
                plain_message = f"""
                Hola {user.first_name},

                Has solicitado restablecer tu contraseña en MAES3.

                Haz clic en el siguiente enlace para crear una nueva contraseña:
                {reset_url}

                Este enlace expirará en 1 hora.

                Si no solicitaste este cambio, puedes ignorar este email.

                Saludos,
                El equipo de MAES3
                """
                
                # Enviar email
                try:
                    send_mail(
                        subject=subject,
                        message=plain_message,
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[email],
                        fail_silently=False,
                    )
                    logger.info(f'Email de restablecimiento enviado a {email}')
                except Exception as e:
                    logger.error(f'Error al enviar email: {str(e)}')
                
                # En modo DEBUG, devolver información adicional para pruebas
                response_data = {
                    'message': 'Se ha enviado un email con instrucciones para restablecer tu contraseña.'
                }
                
                if settings.DEBUG:
                    response_data.update({
                        'debug_info': {
                            'uid': uid,
                            'token': token,
                            'reset_url': reset_url
                        }
                    })
                
                return Response(response_data)
                
            except User.DoesNotExist:
                # No revelar si el email existe o no por seguridad
                pass
            except Exception as e:
                logger.error(f'Error al procesar solicitud de restablecimiento: {str(e)}')
        
        return Response({
            'message': 'Se ha enviado un email con instrucciones para restablecer tu contraseña.'
        })


class PasswordResetConfirmView(APIView):
    """Vista para confirmar restablecimiento de contraseña"""
    
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                token = serializer.validated_data['token']
                uid = serializer.validated_data['uid']
                new_password = serializer.validated_data['new_password']
                
                # Decodificar el uid
                user_id = force_str(urlsafe_base64_decode(uid))
                user = User.objects.get(pk=user_id)
                
                # Validar token
                if default_token_generator.check_token(user, token):
                    # Cambiar contraseña
                    user.set_password(new_password)
                    user.save()
                    
                    logger.info(f'Usuario {user.username} restableció su contraseña')
                    
                    return Response({
                        'message': 'Contraseña restablecida exitosamente'
                    })
                else:
                    return Response({
                        'error': 'Token inválido o expirado'
                    }, status=status.HTTP_400_BAD_REQUEST)
                    
            except (ValueError, User.DoesNotExist):
                return Response({
                    'error': 'Token inválido'
                }, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                logger.error(f'Error al restablecer contraseña: {str(e)}')
                return Response({
                    'error': 'Error interno del servidor'
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        return Response({
            'errors': serializer.errors,
            'message': 'Error en los datos proporcionados'
        }, status=status.HTTP_400_BAD_REQUEST)


class LogoutView(APIView):
    """Vista para cerrar sesión (invalidar token)"""
    
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        try:
            refresh_token = request.data.get("refresh")
            
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
                
            logger.info(f'Usuario {request.user.username} cerró sesión')
            
            return Response({
                'message': '¡Hasta pronto! Sesión cerrada correctamente.'
            })
            
        except Exception as e:
            logger.error(f'Error al cerrar sesión: {str(e)}')
            return Response({
                'error': 'Error al cerrar sesión'
            }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def user_stats(request):
    """Obtener estadísticas del usuario"""
    user = request.user
    
    stats = {
        'total_learning_hours': user.total_learning_hours,
        'current_streak': user.current_streak,
        'longest_streak': user.longest_streak,
        'points': user.points,
        'level': user.level,
        'badges': user.badges.split(',') if user.badges else [],
        'weekly_goal_progress': 0,  # Calcular según actividad de la semana
        'completion_rate': 0,  # Calcular según cursos completados
    }
    
    return Response({
        'stats': stats
    })


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def health_check(request):
    """Endpoint de verificación de salud de la API"""
    return Response({
        'status': 'healthy',
        'message': 'MAES3 API is running',
        'version': '1.0.0'
    })


# Funciones legacy mantenidas para compatibilidad
@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def me(request):
    """Endpoint legacy - usar UserProfileView en su lugar"""
    user = request.user
    return Response({
        'id': user.id,
        'username': user.username,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'email': user.email,
    })


@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def password_reset_request(request):
    """Endpoint legacy - usar PasswordResetRequestView en su lugar"""
    return PasswordResetRequestView.as_view()(request)


@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def password_reset_confirm(request):
    """Endpoint legacy - usar PasswordResetConfirmView en su lugar"""
    return PasswordResetConfirmView.as_view()(request)
