from django.db import models
from django.utils import timezone


class Subject(models.Model):
    """Learning subjects/disciplines like Programming, Math, Music, etc."""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    icon = models.CharField(max_length=50, blank=True)  # FontAwesome icon class
    color = models.CharField(max_length=7, default='#4F46E5')  # Hex color
    is_active = models.BooleanField(default=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'subjects'
        verbose_name = 'Materia'
        verbose_name_plural = 'Materias'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class LearningPath(models.Model):
    """Main learning paths for different subjects and levels"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='learning_paths')
    
    # Level and Prerequisites
    DIFFICULTY_LEVELS = [
        ('beginner', 'Principiante'),
        ('intermediate', 'Intermedio'),
        ('advanced', 'Avanzado'),
    ]
    difficulty_level = models.CharField(max_length=20, choices=DIFFICULTY_LEVELS)
    prerequisites = models.ManyToManyField('self', blank=True, symmetrical=False)
    
    # Content Organization
    estimated_hours = models.IntegerField(help_text="Horas estimadas para completar")
    
    # Media
    thumbnail = models.ImageField(upload_to='learning_paths/thumbnails/', blank=True, null=True)
    intro_video_url = models.URLField(blank=True, null=True)
    
    # Status and Visibility
    is_published = models.BooleanField(default=False)
    is_premium = models.BooleanField(default=False)
    
    # Statistics (updated by signals)
    total_enrollments = models.IntegerField(default=0)
    average_rating = models.FloatField(default=0.0)
    completion_rate = models.FloatField(default=0.0)
    
    # Metadata
    created_by = models.ForeignKey('usuarios.User', on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'learning_paths'
        verbose_name = 'Ruta de Aprendizaje'
        verbose_name_plural = 'Rutas de Aprendizaje'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} ({self.subject.name})"
    
    @property
    def total_modules(self):
        return self.modules.count()
    
    @property
    def total_lessons(self):
        return sum(module.lessons.count() for module in self.modules.all())


class Module(models.Model):
    """Modules within a learning path"""
    learning_path = models.ForeignKey(LearningPath, on_delete=models.CASCADE, related_name='modules')
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.IntegerField()  # Order within the learning path
    
    # Content
    estimated_duration = models.IntegerField(help_text="Duración estimada en minutos")
    
    # Prerequisites within the path
    prerequisite_modules = models.ManyToManyField('self', blank=True, symmetrical=False)
    
    # Status
    is_published = models.BooleanField(default=False)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'modules'
        verbose_name = 'Módulo'
        verbose_name_plural = 'Módulos'
        ordering = ['learning_path', 'order']
        unique_together = ['learning_path', 'order']
    
    def __str__(self):
        return f"{self.learning_path.title} - {self.title}"
    
    @property
    def total_lessons(self):
        return self.lessons.count()


class Lesson(models.Model):
    """Individual lessons within modules"""
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    content = models.TextField()  # Main lesson content (HTML/Markdown)
    order = models.IntegerField()  # Order within the module
    
    # Lesson Type
    LESSON_TYPES = [
        ('reading', 'Lectura'),
        ('video', 'Video'),
        ('exercise', 'Ejercicio'),
        ('quiz', 'Evaluación'),
        ('project', 'Proyecto'),
    ]
    lesson_type = models.CharField(max_length=20, choices=LESSON_TYPES)
    
    # Duration and Difficulty
    estimated_duration = models.IntegerField(help_text="Duración estimada en minutos")
    
    # Media Resources
    video_url = models.URLField(blank=True, null=True)
    audio_url = models.URLField(blank=True, null=True)
    
    # Interactive Elements
    has_exercises = models.BooleanField(default=False)
    exercise_data = models.JSONField(default=dict, blank=True)  # Exercise questions/code challenges
    
    # Status
    is_published = models.BooleanField(default=False)
    is_preview = models.BooleanField(default=False)  # Can be viewed without enrollment
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'lessons'
        verbose_name = 'Lección'
        verbose_name_plural = 'Lecciones'
        ordering = ['module', 'order']
        unique_together = ['module', 'order']
    
    def __str__(self):
        return f"{self.module.title} - {self.title}"


class UserLearningPath(models.Model):
    """User enrollment and progress in learning paths"""
    user = models.ForeignKey('usuarios.User', on_delete=models.CASCADE, related_name='enrolled_paths')
    learning_path = models.ForeignKey(LearningPath, on_delete=models.CASCADE, related_name='enrollments')
    
    # Enrollment Status
    STATUS_CHOICES = [
        ('active', 'Activo'),
        ('completed', 'Completado'),
        ('paused', 'Pausado'),
        ('dropped', 'Abandonado'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    
    # Progress Tracking
    progress_percentage = models.FloatField(default=0.0)
    current_module = models.ForeignKey(Module, on_delete=models.SET_NULL, null=True, blank=True)
    current_lesson = models.ForeignKey(Lesson, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Time Tracking
    total_time_spent = models.IntegerField(default=0)  # Minutes
    last_accessed = models.DateTimeField(null=True, blank=True)
    
    # Dates
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Goals and Preferences
    target_completion_date = models.DateField(null=True, blank=True)
    weekly_goal_hours = models.IntegerField(default=5)
    
    class Meta:
        db_table = 'user_learning_paths'
        verbose_name = 'Inscripción a Ruta'
        verbose_name_plural = 'Inscripciones a Rutas'
        unique_together = ['user', 'learning_path']
        ordering = ['-enrolled_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.learning_path.title}"
    
    def update_progress(self):
        """Update progress percentage based on completed lessons"""
        from apps.progreso.models import UserProgress
        
        total_lessons = self.learning_path.total_lessons
        if total_lessons == 0:
            self.progress_percentage = 0.0
        else:
            completed_lessons = UserProgress.objects.filter(
                user=self.user,
                lesson__module__learning_path=self.learning_path,
                status='completed'
            ).count()
            self.progress_percentage = (completed_lessons / total_lessons) * 100
        
        # Update completion status
        if self.progress_percentage >= 100 and self.status == 'active':
            self.status = 'completed'
            self.completed_at = timezone.now()
            # Award completion points
            self.user.add_points(500)  # Path completion bonus
        
        self.save()


class PathReview(models.Model):
    """User reviews for learning paths"""
    user = models.ForeignKey('usuarios.User', on_delete=models.CASCADE, related_name='path_reviews')
    learning_path = models.ForeignKey(LearningPath, on_delete=models.CASCADE, related_name='reviews')
    
    # Review Content
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])  # 1-5 stars
    title = models.CharField(max_length=200, blank=True)
    comment = models.TextField(blank=True)
    
    # Review Status
    is_approved = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'path_reviews'
        verbose_name = 'Reseña de Ruta'
        verbose_name_plural = 'Reseñas de Rutas'
        unique_together = ['user', 'learning_path']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.learning_path.title} ({self.rating}★)"
