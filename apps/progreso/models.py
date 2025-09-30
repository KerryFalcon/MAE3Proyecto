from django.db import models
from django.utils import timezone
from django.db.models import JSONField


class UserProgress(models.Model):
    """Track user progress through individual lessons"""
    user = models.ForeignKey('usuarios.User', on_delete=models.CASCADE, related_name='progress')
    lesson = models.ForeignKey('rutas_aprendizaje.Lesson', on_delete=models.CASCADE, related_name='user_progress')
    
    # Progress Status
    STATUS_CHOICES = [
        ('not_started', 'No Iniciado'),
        ('in_progress', 'En Progreso'),
        ('completed', 'Completado'),
        ('skipped', 'Omitido'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    
    # Time Tracking
    time_spent = models.IntegerField(default=0)  # Minutes spent on this lesson
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    last_accessed = models.DateTimeField(auto_now=True)
    
    # Performance Metrics
    attempts = models.IntegerField(default=0)  # Number of attempts (for exercises/quizzes)
    best_score = models.FloatField(null=True, blank=True)  # Best score achieved (0-100)
    latest_score = models.FloatField(null=True, blank=True)  # Most recent score
    
    # Learning Data
    notes = models.TextField(blank=True)  # User's personal notes
    bookmarked = models.BooleanField(default=False)
    difficulty_rating = models.IntegerField(null=True, blank=True, choices=[(i, i) for i in range(1, 6)])
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_progress'
        verbose_name = 'Progreso del Usuario'
        verbose_name_plural = 'Progreso de los Usuarios'
        unique_together = ['user', 'lesson']
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.lesson.title} ({self.status})"
    
    def mark_completed(self, score=None):
        """Mark lesson as completed and update metrics"""
        if self.status != 'completed':
            self.status = 'completed'
            self.completed_at = timezone.now()
            if self.started_at is None:
                self.started_at = timezone.now()
            
            if score is not None:
                self.latest_score = score
                if self.best_score is None or score > self.best_score:
                    self.best_score = score
            
            # Award points based on lesson type and performance
            points = self._calculate_completion_points(score)
            self.user.add_points(points)
            
            # Update learning path progress
            self._update_path_progress()
            
            self.save()
    
    def _calculate_completion_points(self, score=None):
        """Calculate points earned for completing this lesson"""
        base_points = {
            'reading': 10,
            'video': 15,
            'exercise': 25,
            'quiz': 30,
            'project': 50,
        }
        
        points = base_points.get(self.lesson.lesson_type, 10)
        
        # Bonus for high scores
        if score is not None:
            if score >= 90:
                points *= 1.5  # 50% bonus for excellence
            elif score >= 80:
                points *= 1.2  # 20% bonus for good performance
        
        return int(points)
    
    def _update_path_progress(self):
        """Update the user's learning path progress"""
        from apps.rutas_aprendizaje.models import UserLearningPath
        
        try:
            user_path = UserLearningPath.objects.get(
                user=self.user,
                learning_path=self.lesson.module.learning_path
            )
            user_path.update_progress()
        except UserLearningPath.DoesNotExist:
            pass


class WeeklyGoal(models.Model):
    """Weekly learning goals and progress tracking"""
    user = models.ForeignKey('usuarios.User', on_delete=models.CASCADE, related_name='weekly_goals')
    week_start = models.DateField()  # Monday of the week
    
    # Goal Metrics
    target_hours = models.FloatField(default=10.0)
    target_lessons = models.IntegerField(default=5)
    target_modules = models.IntegerField(default=1)
    
    # Achievement Tracking
    actual_hours = models.FloatField(default=0.0)
    actual_lessons = models.IntegerField(default=0)
    actual_modules = models.IntegerField(default=0)
    
    # Status
    STATUS_CHOICES = [
        ('active', 'Activo'),
        ('completed', 'Completado'),
        ('failed', 'No Completado'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    
    # Rewards
    bonus_points_awarded = models.IntegerField(default=0)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'weekly_goals'
        verbose_name = 'Meta Semanal'
        verbose_name_plural = 'Metas Semanales'
        unique_together = ['user', 'week_start']
        ordering = ['-week_start']
    
    def __str__(self):
        return f"{self.user.username} - Semana {self.week_start}"
    
    @property
    def week_end(self):
        return self.week_start + timezone.timedelta(days=6)
    
    @property
    def progress_percentage(self):
        """Calculate overall progress percentage for the week"""
        hours_progress = min((self.actual_hours / self.target_hours) * 100, 100) if self.target_hours > 0 else 100
        lessons_progress = min((self.actual_lessons / self.target_lessons) * 100, 100) if self.target_lessons > 0 else 100
        modules_progress = min((self.actual_modules / self.target_modules) * 100, 100) if self.target_modules > 0 else 100
        
        return (hours_progress + lessons_progress + modules_progress) / 3
    
    @property
    def is_achieved(self):
        """Check if all goals are achieved"""
        return (self.actual_hours >= self.target_hours and 
                self.actual_lessons >= self.target_lessons and 
                self.actual_modules >= self.target_modules)
    
    def update_progress(self):
        """Update progress based on user activity"""
        from django.db.models import Sum, Count
        
        week_end = self.week_end
        
        # Get progress for this week
        week_progress = UserProgress.objects.filter(
            user=self.user,
            updated_at__date__gte=self.week_start,
            updated_at__date__lte=week_end
        )
        
        # Update actual values
        self.actual_hours = (week_progress.aggregate(Sum('time_spent'))['time_spent__sum'] or 0) / 60.0
        self.actual_lessons = week_progress.filter(status='completed').count()
        
        # Count unique completed modules
        completed_lessons_this_week = week_progress.filter(status='completed')
        unique_modules = completed_lessons_this_week.values('lesson__module').distinct().count()
        self.actual_modules = unique_modules
        
        # Check if goals are achieved and award bonus points
        if self.is_achieved and self.status == 'active' and self.bonus_points_awarded == 0:
            bonus = 200  # Weekly goal completion bonus
            self.user.add_points(bonus)
            self.bonus_points_awarded = bonus
            self.status = 'completed'
        elif timezone.now().date() > week_end and not self.is_achieved:
            self.status = 'failed'
        
        self.save()


class LearningSession(models.Model):
    """Track individual learning sessions"""
    user = models.ForeignKey('usuarios.User', on_delete=models.CASCADE, related_name='learning_sessions')
    
    # Session Details
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    duration = models.IntegerField(default=0)  # Minutes
    
    # Content Covered
    lessons_completed = models.ManyToManyField('rutas_aprendizaje.Lesson', blank=True)
    modules_started = models.ManyToManyField('rutas_aprendizaje.Module', blank=True)
    
    # Performance Metrics
    total_points_earned = models.IntegerField(default=0)
    exercises_attempted = models.IntegerField(default=0)
    exercises_completed = models.IntegerField(default=0)
    
    # Session Quality
    focus_score = models.FloatField(null=True, blank=True)  # 0-100, based on engagement metrics
    productivity_rating = models.IntegerField(null=True, blank=True, choices=[(i, i) for i in range(1, 6)])
    
    # Device and Environment
    device_type = models.CharField(max_length=50, blank=True)  # mobile, desktop, tablet
    browser = models.CharField(max_length=100, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'learning_sessions'
        verbose_name = 'Sesión de Aprendizaje'
        verbose_name_plural = 'Sesiones de Aprendizaje'
        ordering = ['-start_time']
    
    def __str__(self):
        return f"{self.user.username} - {self.start_time.strftime('%d/%m/%Y %H:%M')}"
    
    def end_session(self):
        """End the learning session and calculate metrics"""
        if self.end_time is None:
            self.end_time = timezone.now()
            self.duration = int((self.end_time - self.start_time).total_seconds() / 60)
            
            # Update user's total learning hours
            self.user.total_learning_hours += self.duration / 60.0
            self.user.save()
            
            # Update learning streak
            self.user.update_streak()
            
            self.save()


class Achievement(models.Model):
    """Learning achievements and badges"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    icon = models.CharField(max_length=50)  # FontAwesome icon class
    category = models.CharField(max_length=50)
    
    # Achievement Criteria
    criteria = models.JSONField()  # Flexible criteria definition
    points_reward = models.IntegerField(default=100)
    
    # Visibility
    is_active = models.BooleanField(default=True)
    is_secret = models.BooleanField(default=False)  # Hidden until unlocked
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'achievements'
        verbose_name = 'Logro'
        verbose_name_plural = 'Logros'
        ordering = ['category', 'name']
    
    def __str__(self):
        return self.name


class UserAchievement(models.Model):
    """Track user's unlocked achievements"""
    user = models.ForeignKey('usuarios.User', on_delete=models.CASCADE, related_name='achievements')
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE, related_name='user_achievements')
    
    # Achievement Details
    unlocked_at = models.DateTimeField(auto_now_add=True)
    progress_data = models.JSONField(default=dict, blank=True)  # Additional progress info
    
    # Social Features
    is_shared = models.BooleanField(default=False)  # Shared with community
    
    class Meta:
        db_table = 'user_achievements'
        verbose_name = 'Logro de Usuario'
        verbose_name_plural = 'Logros de Usuario'
        unique_together = ['user', 'achievement']
        ordering = ['-unlocked_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.achievement.name}"
