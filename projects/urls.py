from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .view import ProjectViewset

router = DefaultRouter()

router.register(r'projects', ProjectViewset)

urlpatterns = router.urls

