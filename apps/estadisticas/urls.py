from django.urls import path
from django.http import JsonResponse

def analytics_list(request):
    return JsonResponse({'message': 'Analytics API working'})

urlpatterns = [
    path('', analytics_list, name='analytics_list'),
]
