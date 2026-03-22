from django.urls import path
from .views import get_jobs, add_candidate, get_applications

urlpatterns = [
    path('jobs/', get_jobs),
    path('candidates/', add_candidate),
    path('applications/', get_applications),
]