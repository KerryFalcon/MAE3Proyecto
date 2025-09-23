from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView
from inertia import render as inertia_render
from .forms import CustomUserCreationForm, CustomAuthenticationForm

class CustomLoginView(LoginView):
    form_class = CustomAuthenticationForm
    
    def get(self, request, *args, **kwargs):
        return inertia_render(request, 'Login_Inline', {
            'errors': {},
            'flash': {
                'success': request.session.pop('success_message', None),
                'error': request.session.pop('error_message', None)
            }
        })
    
    def get_success_url(self):
        return reverse_lazy('principal:dashboard')

    def form_valid(self, form):
        login(self.request, form.get_user())
        messages.success(self.request, f'¡Bienvenido de vuelta, {form.get_user().first_name}!')
        return redirect(self.get_success_url())

    def form_invalid(self, form):
        return inertia_render(self.request, 'Login_Inline', {
            'errors': form.errors,
            'flash': {
                'error': 'Usuario o contraseña incorrectos.'
            }
        })


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('usuarios:login')
    
    def dispatch(self, request, *args, **kwargs):
        messages.info(request, '¡Hasta pronto! Sesión cerrada correctamente.')
        return super().dispatch(request, *args, **kwargs)


class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('principal:dashboard')

    def get(self, request, *args, **kwargs):
        return inertia_render(request, 'Register', {
            'errors': {},
            'flash': {
                'success': request.session.pop('success_message', None),
                'error': request.session.pop('error_message', None)
            }
        })

    def form_valid(self, form):
        user = form.save()
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password1')
        user = authenticate(username=username, password=password)
        login(self.request, user)
        messages.success(self.request, f'¡Bienvenido a MAES3, {user.first_name}! Tu cuenta ha sido creada exitosamente.')
        return redirect(self.success_url)

    def form_invalid(self, form):
        return inertia_render(self.request, 'Register', {
            'errors': form.errors,
            'flash': {
                'error': 'Por favor corrige los errores en el formulario.'
            }
        })