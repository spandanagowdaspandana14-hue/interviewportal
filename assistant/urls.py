"""
URL routing for the assistant app.
"""
from django.urls import path
from .views import AssistantView, ChatHistoryView

urlpatterns = [
    path('', AssistantView.as_view(), name='assistant'),
    path('history/', ChatHistoryView.as_view(), name='chat-history'),
]
