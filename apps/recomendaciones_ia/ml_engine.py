import os
import numpy as np
import pandas as pd
import tensorflow as tf
from django.conf import settings
from django.utils import timezone
from typing import List, Dict, Any, Tuple
import json
import logging

logger = logging.getLogger(__name__)


class LearningPathRecommender:
    """TensorFlow-based learning path recommendation system"""
    
    def __init__(self):
        self.model = None
        self.user_features = None
        self.path_features = None
        self.model_path = os.path.join(settings.ML_MODEL_PATH, 'path_recommender.h5')
        
    def load_model(self):
        """Load the trained recommendation model"""
        try:
            if os.path.exists(self.model_path):
                self.model = tf.keras.models.load_model(self.model_path)
                logger.info("Recommendation model loaded successfully")
            else:
                logger.warning("No trained model found, using fallback recommendations")
                self.model = None
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            self.model = None
    
    def prepare_user_features(self, user) -> np.ndarray:
        """Extract and prepare user features for the model"""
        from apps.progress.models import UserProgress
        from apps.learning_paths.models import UserLearningPath
        
        # Basic user features
        features = []
        
        # Experience level encoding
        experience_mapping = {'beginner': 0, 'intermediate': 1, 'advanced': 2}
        features.append(experience_mapping.get(user.experience_level, 0))
        
        # Learning statistics
        features.extend([
            user.total_learning_hours,
            user.current_streak,
            user.points,
            user.level,
            len(user.learning_areas) if user.learning_areas else 0
        ])
        
        # Progress statistics
        completed_paths = UserLearningPath.objects.filter(
            user=user, status='completed'
        ).count()
        active_paths = UserLearningPath.objects.filter(
            user=user, status='active'
        ).count()
        
        features.extend([completed_paths, active_paths])
        
        # Recent activity (last 30 days)
        recent_progress = UserProgress.objects.filter(
            user=user,
            updated_at__gte=timezone.now() - timezone.timedelta(days=30)
        )
        
        recent_lessons = recent_progress.filter(status='completed').count()
        recent_hours = sum(progress.time_spent for progress in recent_progress) / 60.0
        
        features.extend([recent_lessons, recent_hours])
        
        # Learning preferences
        features.append(user.weekly_goal_hours)
        
        return np.array(features, dtype=np.float32)
    
    def prepare_path_features(self, learning_path) -> np.ndarray:
        """Extract and prepare learning path features"""
        features = []
        
        # Difficulty level encoding
        difficulty_mapping = {'beginner': 0, 'intermediate': 1, 'advanced': 2}
        features.append(difficulty_mapping.get(learning_path.difficulty_level, 0))
        
        # Path statistics
        features.extend([
            learning_path.estimated_hours,
            learning_path.total_modules,
            learning_path.total_lessons,
            learning_path.total_enrollments,
            learning_path.average_rating or 0.0,
            learning_path.completion_rate or 0.0
        ])
        
        # Subject encoding (one-hot for major subjects)
        major_subjects = ['programming', 'mathematics', 'music', 'design', 'science']
        subject_encoding = [1 if learning_path.subject.slug == subject else 0 
                          for subject in major_subjects]
        features.extend(subject_encoding)
        
        # Premium status
        features.append(1 if learning_path.is_premium else 0)
        
        return np.array(features, dtype=np.float32)
    
    def get_recommendations(self, user, num_recommendations: int = 5) -> List[Dict]:
        """Get personalized learning path recommendations for a user"""
        try:
            if self.model is None:
                return self._get_fallback_recommendations(user, num_recommendations)
            
            from apps.learning_paths.models import LearningPath, UserLearningPath
            
            # Get user features
            user_features = self.prepare_user_features(user)
            
            # Get available learning paths (not enrolled)
            enrolled_paths = UserLearningPath.objects.filter(user=user).values_list(
                'learning_path_id', flat=True
            )
            available_paths = LearningPath.objects.filter(
                is_published=True
            ).exclude(id__in=enrolled_paths)
            
            recommendations = []
            
            for path in available_paths:
                path_features = self.prepare_path_features(path)
                
                # Combine user and path features
                combined_features = np.concatenate([user_features, path_features])
                combined_features = combined_features.reshape(1, -1)
                
                # Predict compatibility score
                try:
                    score = self.model.predict(combined_features)[0][0]
                except Exception as e:
                    logger.error(f"Prediction error for path {path.id}: {e}")
                    score = 0.5  # Default score
                
                recommendations.append({
                    'learning_path': path,
                    'score': float(score),
                    'confidence': self._calculate_confidence(score),
                    'reasons': self._generate_recommendation_reasons(user, path, score)
                })
            
            # Sort by score and return top recommendations
            recommendations.sort(key=lambda x: x['score'], reverse=True)
            return recommendations[:num_recommendations]
            
        except Exception as e:
            logger.error(f"Error generating recommendations: {e}")
            return self._get_fallback_recommendations(user, num_recommendations)
    
    def _get_fallback_recommendations(self, user, num_recommendations: int) -> List[Dict]:
        """Fallback recommendation logic when ML model is unavailable"""
        from apps.learning_paths.models import LearningPath, UserLearningPath
        
        # Get paths based on user's experience level and interests
        enrolled_paths = UserLearningPath.objects.filter(user=user).values_list(
            'learning_path_id', flat=True
        )
        
        available_paths = LearningPath.objects.filter(
            is_published=True,
            difficulty_level=user.experience_level
        ).exclude(id__in=enrolled_paths)
        
        # Filter by user's learning areas if specified
        if user.learning_areas:
            available_paths = available_paths.filter(
                subject__slug__in=user.learning_areas
            )
        
        # Order by popularity and rating
        available_paths = available_paths.order_by(
            '-average_rating', '-total_enrollments'
        )[:num_recommendations]
        
        recommendations = []
        for i, path in enumerate(available_paths):
            score = 0.8 - (i * 0.1)  # Decreasing score based on ranking
            recommendations.append({
                'learning_path': path,
                'score': max(score, 0.3),
                'confidence': 'medium',
                'reasons': [f'Matches your {user.experience_level} level',
                          'Popular among learners']
            })
        
        return recommendations
    
    def _calculate_confidence(self, score: float) -> str:
        """Calculate confidence level based on prediction score"""
        if score >= 0.8:
            return 'high'
        elif score >= 0.6:
            return 'medium'
        else:
            return 'low'
    
    def _generate_recommendation_reasons(self, user, path, score: float) -> List[str]:
        """Generate human-readable reasons for the recommendation"""
        reasons = []
        
        # Experience level match
        if user.experience_level == path.difficulty_level:
            reasons.append(f"Matches your {user.experience_level} level")
        
        # Subject interest
        if user.learning_areas and path.subject.slug in user.learning_areas:
            reasons.append(f"Aligns with your interest in {path.subject.name}")
        
        # High rating
        if path.average_rating >= 4.5:
            reasons.append("Highly rated by other learners")
        
        # Estimated time match
        if path.estimated_hours <= user.weekly_goal_hours * 4:  # Monthly goal
            reasons.append("Fits well with your time commitment")
        
        # High completion rate
        if path.completion_rate >= 80:
            reasons.append("High completion rate among learners")
        
        return reasons[:3]  # Limit to top 3 reasons


class PersonalizedFeedbackGenerator:
    """Generate personalized feedback using AI/ML techniques"""
    
    def __init__(self):
        self.sentiment_model = None
        self.feedback_templates = self._load_feedback_templates()
    
    def _load_feedback_templates(self) -> Dict[str, List[str]]:
        """Load feedback templates for different scenarios"""
        return {
            'excellent': [
                "¡Excelente trabajo! Tu dedicación está dando frutos.",
                "¡Impresionante progreso! Continúa con este ritmo.",
                "¡Fantástico! Estás dominando estos conceptos rápidamente."
            ],
            'good': [
                "Buen progreso esta semana. Mantén el impulso.",
                "Vas por buen camino. Sigue así.",
                "Trabajo sólido. Estás construyendo una base fuerte."
            ],
            'needs_improvement': [
                "Considera aumentar tu tiempo de estudio esta semana.",
                "Podrías beneficiarte de revisar los conceptos anteriores.",
                "Intenta establecer horarios de estudio más regulares."
            ],
            'motivational': [
                "Cada paso cuenta en tu viaje de aprendizaje.",
                "El progreso constante es más valioso que la perfección.",
                "Recuerda: cada experto fue una vez un principiante."
            ]
        }
    
    def generate_weekly_feedback(self, user) -> Dict[str, Any]:
        """Generate comprehensive weekly feedback for a user"""
        from apps.progress.models import WeeklyGoal, UserProgress
        from django.db.models import Avg, Sum
        
        # Get current week's goal and progress
        today = timezone.now().date()
        week_start = today - timezone.timedelta(days=today.weekday())
        
        try:
            weekly_goal = WeeklyGoal.objects.get(user=user, week_start=week_start)
        except WeeklyGoal.DoesNotExist:
            # Create weekly goal if doesn't exist
            weekly_goal = WeeklyGoal.objects.create(
                user=user,
                week_start=week_start,
                target_hours=user.weekly_goal_hours
            )
        
        # Update progress
        weekly_goal.update_progress()
        
        # Analyze performance
        feedback = {
            'overall_performance': self._assess_performance(weekly_goal),
            'progress_summary': self._create_progress_summary(weekly_goal),
            'achievements': self._identify_achievements(user, week_start),
            'recommendations': self._generate_improvement_suggestions(user, weekly_goal),
            'motivation_message': self._select_motivation_message(weekly_goal),
            'next_week_suggestions': self._suggest_next_week_goals(user, weekly_goal)
        }
        
        return feedback
    
    def _assess_performance(self, weekly_goal) -> str:
        """Assess overall weekly performance"""
        progress = weekly_goal.progress_percentage
        
        if progress >= 90:
            return 'excellent'
        elif progress >= 70:
            return 'good'
        elif progress >= 50:
            return 'fair'
        else:
            return 'needs_improvement'
    
    def _create_progress_summary(self, weekly_goal) -> Dict[str, Any]:
        """Create detailed progress summary"""
        return {
            'hours_completed': weekly_goal.actual_hours,
            'hours_target': weekly_goal.target_hours,
            'hours_percentage': (weekly_goal.actual_hours / weekly_goal.target_hours * 100) if weekly_goal.target_hours > 0 else 0,
            'lessons_completed': weekly_goal.actual_lessons,
            'lessons_target': weekly_goal.target_lessons,
            'modules_completed': weekly_goal.actual_modules,
            'modules_target': weekly_goal.target_modules,
            'overall_percentage': weekly_goal.progress_percentage
        }
    
    def _identify_achievements(self, user, week_start) -> List[str]:
        """Identify user achievements for the week"""
        achievements = []
        week_end = week_start + timezone.timedelta(days=6)
        
        from apps.progress.models import UserProgress
        
        # Check for streaks
        if user.current_streak >= 7:
            achievements.append("¡Mantuviste una racha de 7 días!")
        elif user.current_streak >= 3:
            achievements.append(f"¡Racha de {user.current_streak} días!")
        
        # Check for lesson completions
        weekly_progress = UserProgress.objects.filter(
            user=user,
            completed_at__date__gte=week_start,
            completed_at__date__lte=week_end,
            status='completed'
        )
        
        lessons_count = weekly_progress.count()
        if lessons_count >= 10:
            achievements.append(f"¡Completaste {lessons_count} lecciones!")
        
        # Check for high scores
        high_scores = weekly_progress.filter(best_score__gte=90).count()
        if high_scores >= 5:
            achievements.append("¡Obtuviste calificaciones excelentes!")
        
        return achievements
    
    def _generate_improvement_suggestions(self, user, weekly_goal) -> List[str]:
        """Generate personalized improvement suggestions"""
        suggestions = []
        
        # Time management suggestions
        if weekly_goal.actual_hours < weekly_goal.target_hours * 0.7:
            suggestions.append("Intenta dividir tu tiempo de estudio en sesiones más cortas pero regulares")
        
        # Consistency suggestions
        if user.current_streak < 3:
            suggestions.append("Establece un horario de estudio diario para mantener la consistencia")
        
        # Learning efficiency
        from apps.progress.models import UserProgress
        recent_progress = UserProgress.objects.filter(
            user=user,
            updated_at__gte=timezone.now() - timezone.timedelta(days=7)
        )
        
        avg_score = recent_progress.aggregate(Avg('latest_score'))['latest_score__avg']
        if avg_score and avg_score < 75:
            suggestions.append("Considera revisar el material antes de avanzar a nuevos temas")
        
        return suggestions
    
    def _select_motivation_message(self, weekly_goal) -> str:
        """Select appropriate motivational message"""
        import random
        
        performance = self._assess_performance(weekly_goal)
        
        if performance == 'excellent':
            messages = self.feedback_templates['excellent']
        elif performance == 'good':
            messages = self.feedback_templates['good']
        elif performance == 'needs_improvement':
            messages = self.feedback_templates['needs_improvement']
        else:
            messages = self.feedback_templates['motivational']
        
        return random.choice(messages)
    
    def _suggest_next_week_goals(self, user, current_goal) -> Dict[str, Any]:
        """Suggest goals for next week based on performance"""
        current_performance = current_goal.progress_percentage
        
        # Adjust next week's goals based on current performance
        if current_performance >= 90:
            # Increase challenge slightly
            suggested_hours = min(current_goal.target_hours * 1.1, user.weekly_goal_hours * 1.5)
            suggested_lessons = current_goal.target_lessons + 1
        elif current_performance >= 70:
            # Maintain current level
            suggested_hours = current_goal.target_hours
            suggested_lessons = current_goal.target_lessons
        else:
            # Reduce challenge slightly
            suggested_hours = max(current_goal.target_hours * 0.8, 3.0)
            suggested_lessons = max(current_goal.target_lessons - 1, 3)
        
        return {
            'suggested_hours': round(suggested_hours, 1),
            'suggested_lessons': int(suggested_lessons),
            'suggested_modules': 1,
            'reasoning': self._explain_goal_adjustment(current_performance)
        }
    
    def _explain_goal_adjustment(self, performance: float) -> str:
        """Explain why goals are adjusted"""
        if performance >= 90:
            return "Basado en tu excelente desempeño, puedes asumir un desafío mayor"
        elif performance >= 70:
            return "Mantén este ritmo que está funcionando bien para ti"
        else:
            return "Empecemos con metas más alcanzables para construir impulso"


# Initialize global instances
path_recommender = LearningPathRecommender()
feedback_generator = PersonalizedFeedbackGenerator()
