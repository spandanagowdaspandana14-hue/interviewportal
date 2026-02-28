"""
Views for the experiences app.
"""
from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse_lazy
from django.db.models import Q
from .models import InterviewExperience
from .forms import InterviewExperienceForm, UserRegistrationForm


class DashboardView(LoginRequiredMixin, View):
    """Dashboard showing overall summary and feed of all experiences."""
    login_url = 'login'
    
    def get(self, request):
        # fetch all experiences ordered newest first
        experiences = InterviewExperience.objects.select_related('user').all().order_by('-created_at')
        total_experiences = InterviewExperience.objects.count()
        
        # Calculate statistics across all users
        selected_count = InterviewExperience.objects.filter(result='Selected').count()
        rejected_count = InterviewExperience.objects.filter(result='Rejected').count()
        pending_count = InterviewExperience.objects.filter(result='Pending').count()
        
        context = {
            'experiences': experiences,
            'total_experiences': total_experiences,
            'selected_count': selected_count,
            'rejected_count': rejected_count,
            'pending_count': pending_count,
        }
        return render(request, 'dashboard.html', context)


class ProfileView(LoginRequiredMixin, View):
    """User profile page."""
    login_url = 'login'
    
    def get(self, request):
        user = request.user
        context = {
            'user': user,
        }
        return render(request, 'profile.html', context)


class RegisterView(View):
    """User registration view."""
    
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        form = UserRegistrationForm()
        return render(request, 'registration/register.html', {'form': form})
    
    def post(self, request):
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Log the user in after registration
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('dashboard')
        return render(request, 'registration/register.html', {'form': form})


class ExperienceListView(LoginRequiredMixin, ListView):
    """List all interview experiences in a public feed (like LinkedIn)."""
    model = InterviewExperience
    template_name = 'experiences/list.html'
    context_object_name = 'experiences'
    paginate_by = 10
    login_url = 'login'
    
    def get_queryset(self):
        # return all experiences, select_related to avoid extra user queries
        queryset = InterviewExperience.objects.select_related('user').all().order_by('-created_at')
        
        # Search and filter (global)
        search_query = self.request.GET.get('search', '')
        difficulty_filter = self.request.GET.get('difficulty', '')
        result_filter = self.request.GET.get('result', '')
        
        if search_query:
            queryset = queryset.filter(
                Q(company_name__icontains=search_query) |
                Q(role__icontains=search_query) |
                Q(questions__icontains=search_query)
            )
        
        if difficulty_filter:
            queryset = queryset.filter(difficulty=difficulty_filter)
        
        if result_filter:
            queryset = queryset.filter(result=result_filter)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        context['difficulty_filter'] = self.request.GET.get('difficulty', '')
        context['result_filter'] = self.request.GET.get('result', '')
        return context


class ExperienceDetailView(LoginRequiredMixin, DetailView):
    """Display a single experience detail. Any logged-in user may view.
    Ownership is enforced in the template for edit/delete buttons.
    """
    model = InterviewExperience
    template_name = 'experiences/detail.html'
    context_object_name = 'experience'
    login_url = 'login'
    
    def get_queryset(self):
        # allow retrieving any experience
        return InterviewExperience.objects.all()


class ExperienceCreateView(LoginRequiredMixin, CreateView):
    """Create a new experience."""
    model = InterviewExperience
    form_class = InterviewExperienceForm
    template_name = 'experiences/add.html'
    login_url = 'login'
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('experience-list')


class ExperienceUpdateView(LoginRequiredMixin, UpdateView):
    """Update an existing experience."""
    model = InterviewExperience
    form_class = InterviewExperienceForm
    template_name = 'experiences/add.html'
    login_url = 'login'
    
    def get_queryset(self):
        return InterviewExperience.objects.filter(user=self.request.user)
    
    def get_success_url(self):
        return reverse_lazy('experience-detail', kwargs={'pk': self.object.pk})


class ExperienceDeleteView(LoginRequiredMixin, DeleteView):
    """Delete an experience."""
    model = InterviewExperience
    template_name = 'experiences/confirm_delete.html'
    login_url = 'login'
    success_url = reverse_lazy('experience-list')
    
    def get_queryset(self):
        return InterviewExperience.objects.filter(user=self.request.user)


class LogoutView(View):
    """Custom logout view that displays a logout confirmation page."""
    
    def post(self, request):
        """Handle POST request to logout."""
        logout(request)
        return render(request, 'registration/logged_out.html')
    
    def get(self, request):
        """Handle GET request by showing logout confirmation."""
        if not request.user.is_authenticated:
            return render(request, 'registration/logged_out.html')
        # Show logout page for authenticated users
        return render(request, 'registration/logout_confirm.html')
