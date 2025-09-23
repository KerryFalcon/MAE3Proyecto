from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import CustomUserCreationForm, CustomAuthenticationForm

class HtmlLoginView(LoginView):
    form_class = CustomAuthenticationForm
    template_name = 'users/login.html'
    
    def get_success_url(self):
        return reverse_lazy('principal:dashboard')

    def form_valid(self, form):
        login(self.request, form.get_user())
        messages.success(self.request, f'¡Bienvenido de vuelta, {form.get_user().first_name or form.get_user().username}!')
        return redirect(self.get_success_url())

    def form_invalid(self, form):
        messages.error(self.request, 'Usuario o contraseña incorrectos.')
        return super().form_invalid(form)


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('usuarios:login')
    
    def dispatch(self, request, *args, **kwargs):
        messages.info(request, '¡Hasta pronto! Sesión cerrada correctamente.')
        return super().dispatch(request, *args, **kwargs)


class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('principal:dashboard')
    template_name = 'users/register.html'
    
    def form_valid(self, form):
        response = super().form_valid(form)
        username = form.cleaned_data.get('username')
        messages.success(self.request, f'¡Cuenta creada exitosamente! Bienvenido, {username}.')
        # Auto login after registration
        login(self.request, self.object)
        return response