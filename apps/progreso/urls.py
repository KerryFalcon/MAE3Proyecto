from django.urls import path
from django.http import JsonResponse

def progress_list(request):
    return JsonResponse({'message': 'Progress API working'})

urlpatterns = [
    path('', progress_list, name='progress_list'),
]
