"""
Views for the assistant app.
"""
from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from .models import ChatMessage
from .forms import ChatMessageForm
from .ai_logic import AIAssistant


class AssistantView(LoginRequiredMixin, View):
    """AI Assistant chat interface."""
    login_url = 'login'
    
    def get(self, request):
        chat_history = ChatMessage.objects.filter(user=request.user).order_by('created_at')
        form = ChatMessageForm()
        context = {
            'form': form,
            'chat_history': chat_history,
        }
        return render(request, 'assistant/assistant.html', context)
    
    def post(self, request):
        form = ChatMessageForm(request.POST)
        if form.is_valid():
            user_message = form.cleaned_data['message']
            
            # Get AI response using our intelligent AI logic
            ai_response = AIAssistant.get_response(user_message)
            
            # Save to database
            ChatMessage.objects.create(
                user=request.user,
                message=user_message,
                response=ai_response
            )
            # Redirect to same page to show new message
            return redirect('assistant')
        
        # If form invalid, return page with errors
        chat_history = ChatMessage.objects.filter(user=request.user).order_by('created_at')
        context = {
            'form': form,
            'chat_history': chat_history,
        }
        return render(request, 'assistant/assistant.html', context)


class ChatHistoryView(LoginRequiredMixin, ListView):
    """View chat history."""
    model = ChatMessage
    template_name = 'assistant/chat_history.html'
    context_object_name = 'chat_messages'
    paginate_by = 20
    login_url = 'login'
    
    def get_queryset(self):
        return ChatMessage.objects.filter(user=self.request.user).order_by('-created_at')
