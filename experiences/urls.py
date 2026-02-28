"""
URL routing for the experiences app.
"""
from django.urls import path
from .views import (
    RegisterView,
    ExperienceListView,
    ExperienceDetailView,
    ExperienceCreateView,
    ExperienceUpdateView,
    ExperienceDeleteView,
)

urlpatterns = [
    # Auth URLs
    path('register/', RegisterView.as_view(), name='register'),
    
    # Experience URLs
    path('', ExperienceListView.as_view(), name='experience-list'),
    path('add/', ExperienceCreateView.as_view(), name='experience-create'),
    path('<int:pk>/', ExperienceDetailView.as_view(), name='experience-detail'),
    path('<int:pk>/edit/', ExperienceUpdateView.as_view(), name='experience-update'),
    path('<int:pk>/delete/', ExperienceDeleteView.as_view(), name='experience-delete'),
]
