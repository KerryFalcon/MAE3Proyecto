from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class User(AbstractUser):
    """Custom User model with additional fields for personalized learning"""
    
    # Personal Information
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    
    # Learning Preferences
    EXPERIENCE_LEVELS = [
        ('beginner', 'Principiante'),
        ('intermediate', 'Intermedio'),
        ('advanced', 'Avanzado'),
    ]
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVELS, default='beginner')
    
    # Learning Areas of Interest
    learning_areas = models.TextField(blank=True, help_text="Comma-separated areas of interest")
    
    # Goals and Preferences
    weekly_goal_hours = models.IntegerField(default=10)  # Hours per week
    preferred_learning_style = models.CharField(max_length=50, blank=True)
    timezone = models.CharField(max_length=50, default='America/Mexico_City')
    
    # Progress Tracking
    total_learning_hours = models.FloatField(default=0.0)
    current_streak = models.IntegerField(default=0)
    longest_streak = models.IntegerField(default=0)
    
    # Gamification
    points = models.IntegerField(default=0)
    level = models.IntegerField(default=1)
    badges = models.TextField(blank=True, help_text="Comma-separated badges")
    
    # Timestamps
    last_activity = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
    
    def __str__(self):
        return f"{self.username} - {self.get_full_name()}"
    
    @property
    def completion_rate(self):
        """Calculate overall completion rate across all learning paths"""
        # This will be calculated based on progress data
        from apps.progress.models import UserProgress
        user_progress = UserProgress.objects.filter(user=self)
        if not user_progress.exists():
            return 0.0
        
        total_modules = user_progress.count()
        completed_modules = user_progress.filter(status='completed').count()
        return (completed_modules / total_modules) * 100 if total_modules > 0 else 0.0
    
    @property
    def current_learning_paths(self):
        """Get currently active learning paths for the user"""
        from apps.learning_paths.models import UserLearningPath
        return UserLearningPath.objects.filter(
            user=self, 
            status__in=['active', 'in_progress']
        ).select_related('learning_path')
    
    def add_points(self, points):
        """Add points and potentially level up the user"""
        self.points += points
        new_level = (self.points // 1000) + 1  # Level up every 1000 points
        if new_level > self.level:
            self.level = new_level
            # Add level up badge
            if 'level_up' not in self.badges:
                self.badges.append(f'level_{new_level}')
        self.save()
    
    def update_streak(self):
        """Update learning streak based on activity"""
        today = timezone.now().date()
        last_activity_date = self.last_activity.date() if self.last_activity else None
        
        if last_activity_date == today:
            return  # Already updated today
        
        if last_activity_date == today - timezone.timedelta(days=1):
            # Consecutive day
            self.current_streak += 1
            if self.current_streak > self.longest_streak:
                self.longest_streak = self.current_streak
        else:
            # Streak broken
            self.current_streak = 1
        
        self.last_activity = timezone.now()
        self.save()


class UserPreferences(models.Model):
    """User preferences for notifications, UI, etc."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='preferences')
    
    # Notification Preferences
    email_notifications = models.BooleanField(default=True)
    push_notifications = models.BooleanField(default=True)
    weekly_progress_report = models.BooleanField(default=True)
    learning_reminders = models.BooleanField(default=True)
    
    # UI Preferences
    dark_mode = models.BooleanField(default=False)
    language = models.CharField(max_length=10, default='es')
    
    # Learning Preferences
    auto_advance = models.BooleanField(default=False)  # Auto-advance to next module
    show_progress_animations = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_preferences'
        verbose_name = 'Preferencia de Usuario'
        verbose_name_plural = 'Preferencias de Usuario'
    
    def __str__(self):
        return f"Preferencias de {self.user.username}"


class UserGoal(models.Model):
    """User-defined learning goals"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='goals')
    
    # Goal Details
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    # Goal Type
    GOAL_TYPES = [
        ('weekly_hours', 'Horas Semanales'),
        ('complete_path', 'Completar Ruta'),
        ('skill_mastery', 'Dominar Habilidad'),
        ('streak', 'Racha de Días'),
        ('custom', 'Personalizado'),
    ]
    goal_type = models.CharField(max_length=20, choices=GOAL_TYPES)
    
    # Target and Progress
    target_value = models.FloatField()  # Hours, modules, days, etc.
    current_value = models.FloatField(default=0.0)
    
    # Timeline
    start_date = models.DateField(auto_now_add=True)
    target_date = models.DateField()
    
    # Status
    STATUS_CHOICES = [
        ('active', 'Activo'),
        ('completed', 'Completado'),
        ('paused', 'Pausado'),
        ('cancelled', 'Cancelado'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    
    # Metadata
    is_public = models.BooleanField(default=False)  # Share with community
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_goals'
        verbose_name = 'Meta de Usuario'
        verbose_name_plural = 'Metas de Usuario'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"
    
    @property
    def progress_percentage(self):
        """Calculate progress percentage towards goal"""
        if self.target_value == 0:
            return 0.0
        return min((self.current_value / self.target_value) * 100, 100.0)
    
    @property
    def is_overdue(self):
        """Check if goal is overdue"""
        return timezone.now().date() > self.target_date and self.status == 'active'
    
    def update_progress(self, new_value):
        """Update goal progress and check for completion"""
        self.current_value = new_value
        
        if self.current_value >= self.target_value and self.status == 'active':
            self.status = 'completed'
            # Award points to user
            self.user.add_points(100)  # Completion bonus
            
        self.save()
