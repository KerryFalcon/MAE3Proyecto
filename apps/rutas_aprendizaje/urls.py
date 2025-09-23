from django.urls import path
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def learning_paths_list(request):
    return Response({'message': 'Learning Paths API working'})

urlpatterns = [
    path('', learning_paths_list, name='learning_paths_list'),
]
