from django.urls import path
from django.http import JsonResponse

def resources_list(request):
    return JsonResponse({'message': 'Resources API working'})

urlpatterns = [
    path('', resources_list, name='resources_list'),
]
