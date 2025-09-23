from django.shortcuts import redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_protect
from django.urls import reverse
from inertia import render as inertia_render
from .forms import CustomUserCreationForm


@require_http_methods(["GET", "POST"])
@csrf_protect
def login_view(request):
    """Renderiza Login con Inertia (GET) y procesa autenticación (POST)."""
    if request.method == "GET":
        return inertia_render(request, 'Login', props={
            'errors': {},
            'flash': {
                'success': '',
                'error': '',
            }
        })

    # POST
    username = request.POST.get('username', '').strip()
    password = request.POST.get('password', '')
    user = authenticate(request, username=username, password=password)

    if user is not None:
        login(request, user)
        messages.success(request, f'¡Bienvenido de vuelta, {user.first_name or user.username}!')
        return redirect('principal:dashboard')

    errors = {}
    if not username:
        errors['username'] = 'El usuario es obligatorio.'
    if not password:
        errors['password'] = 'La contraseña es obligatoria.'
    if username and password and not user:
        errors['username'] = 'Usuario o contraseña incorrectos.'

    response = inertia_render(request, 'Login', props={
        'errors': errors,
        'flash': {
            'success': '',
            'error': 'Usuario o contraseña incorrectos.'
        }
    })
    response.status_code = 422
    return response


@require_http_methods(["GET", "POST"])
@csrf_protect
def logout_view(request):
    """Cierra sesión y redirige a login."""
    logout(request)
    messages.info(request, '¡Hasta pronto! Sesión cerrada correctamente.')
    return redirect('usuarios:login')


@require_http_methods(["GET", "POST"])
@csrf_protect
def register_view(request):
    """Renderiza Register con Inertia (GET) y procesa creación de usuario (POST)."""
    if request.method == 'GET':
        return inertia_render(request, 'Register', props={
            'errors': {},
            'flash': {
                'success': '',
                'error': '',
            }
        })

    # POST
    form = CustomUserCreationForm(request.POST)
    if form.is_valid():
        user = form.save()
        raw_password = form.cleaned_data.get('password1')
        user = authenticate(username=user.username, password=raw_password)
        if user:
            login(request, user)
        messages.success(request, f'¡Bienvenido a MAES3, {user.first_name or user.username}!')
        return redirect('principal:dashboard')

    # Extraer errores simples para mostrarlos en Vue
    errors = {k: ", ".join([e for e in v]) for k, v in form.errors.items()}
    response = inertia_render(request, 'Register', props={
        'errors': errors,
        'flash': {
            'success': '',
            'error': 'Por favor corrige los errores en el formulario.'
        }
    })
    response.status_code = 422
    return response