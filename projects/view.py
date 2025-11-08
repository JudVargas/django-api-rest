from .models import Project
from rest_framework import viewsets, filters
from .serializers import ProjectSerializer
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend


class ProjectViewset(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

    # Permite filtrar, buscar y ordenar
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    
    # campos para filtrar
    filterset_fields = ['technology', 'created_at']
    
    # campos para buscar
    
    search_fields = ['title', 'description']
    
    # campos para ordenar
    ordering_fields = ['created_at', 'technology']

    # solo usuarios autenticados pueden acceder
    # permission_classes = [IsAuthenticated]
