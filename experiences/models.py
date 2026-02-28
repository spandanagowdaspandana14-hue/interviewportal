"""
Models for the experiences app.
"""
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class InterviewExperience(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]
    
    RESULT_CHOICES = [
        ('Selected', 'Selected'),
        ('Rejected', 'Rejected'),
        ('Pending', 'Pending'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='experiences')
    company_name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    interview_date = models.DateField()
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)
    rounds = models.IntegerField(default=1)
    questions = models.TextField(help_text="Interview questions asked")
    tips = models.TextField(help_text="Tips and suggestions")
    result = models.CharField(max_length=15, choices=RESULT_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Interview Experiences"
    
    def __str__(self):
        return f"{self.company_name} - {self.role}"
    
    def get_absolute_url(self):
        return reverse('experience-detail', kwargs={'pk': self.pk})
