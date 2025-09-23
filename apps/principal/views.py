from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from inertia import render as inertia_render

def home(request):
    if request.user.is_authenticated:
        return redirect('principal:dashboard')
    return redirect('usuarios:login')

@login_required(login_url='/auth/login/')
def dashboard(request):
    initial_props = {
        'user': {
            'id': request.user.id,
            'username': request.user.username,
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
            'email': request.user.email,
        }
    }
    # Render the Vue page component 'Dashboard.vue'
    return inertia_render(request, 'Dashboard', props=initial_props)

@login_required(login_url='/auth/login/')
def dashboard_data(request):
    # Sample data - in a real app, this would come from the database
    user_data = {
        'id': request.user.id,
        'username': request.user.username,
        'first_name': request.user.first_name,
        'last_name': request.user.last_name,
        'email': request.user.email,
    }
    
    stats = [
        {
            'id': 1,
            'title': 'Cursos Completados',
            'value': '12',
            'icon': 'fas fa-graduation-cap',
            'change': 15.3
        },
        {
            'id': 2,
            'title': 'Horas de Estudio',
            'value': '127',
            'icon': 'fas fa-clock',
            'change': 8.7
        },
        {
            'id': 3,
            'title': 'Streak Actual',
            'value': '23',
            'icon': 'fas fa-fire',
            'change': -2.1
        },
        {
            'id': 4,
            'title': 'Ranking',
            'value': '#42',
            'icon': 'fas fa-trophy',
            'change': 5.2
        }
    ]
    
    learning_paths = [
        {
            'id': 1,
            'title': 'Python para Principiantes',
            'description': 'Domina los fundamentos de Python desde cero hasta nivel intermedio',
            'icon': 'fab fa-python',
            'progress': 65,
            'difficulty': 'Principiante',
            'lessons': 24,
            'duration': '8 semanas',
            'students': '1,247'
        },
        {
            'id': 2,
            'title': 'Diseño UX/UI Moderno',
            'description': 'Crea interfaces impresionantes y experiencias de usuario excepcionales',
            'icon': 'fas fa-paint-brush',
            'progress': 32,
            'difficulty': 'Intermedio',
            'lessons': 18,
            'duration': '6 semanas',
            'students': '892'
        },
        {
            'id': 3,
            'title': 'Matemáticas Avanzadas',
            'description': 'Álgebra lineal, cálculo y estadística para ciencias de datos',
            'icon': 'fas fa-calculator',
            'progress': 78,
            'difficulty': 'Avanzado',
            'lessons': 32,
            'duration': '12 semanas',
            'students': '534'
        }
    ]
    
    weekly_goals = [
        {
            'id': 1,
            'title': 'Lecciones Completadas',
            'description': 'Completa al menos 5 lecciones esta semana',
            'icon': 'fas fa-book-open',
            'current': 3,
            'target': 5,
            'unit': 'lecciones',
            'deadline': '2025-09-28'
        },
        {
            'id': 2,
            'title': 'Tiempo de Estudio',
            'description': 'Dedica 10 horas al estudio esta semana',
            'icon': 'fas fa-clock',
            'current': 6.5,
            'target': 10,
            'unit': 'horas',
            'deadline': '2025-09-28'
        }
    ]
    
    return JsonResponse({
        'user': user_data,
        'stats': stats,
        'learningPaths': learning_paths,
        'weeklyGoals': weekly_goals
    })