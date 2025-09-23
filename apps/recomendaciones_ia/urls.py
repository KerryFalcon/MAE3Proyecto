from django.urls import path
from django.http import JsonResponse

def recommendations_list(request):
    return JsonResponse({'message': 'AI Recommendations API working'})

urlpatterns = [
    path('', recommendations_list, name='recommendations_list'),
]
