from django.db import models
from django.conf import settings
from realtors.models import RealtorProfile


class Review(models.Model):
    """Отзыв на риелтора"""
    RATING_CHOICES = (
        (1, '1 - Очень плохо'),
        (2, '2 - Плохо'),
        (3, '3 - Нормально'),
        (4, '4 - Хорошо'),
        (5, '5 - Отлично'),
    )
    
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews_given',
        verbose_name='Автор'
    )
    realtor = models.ForeignKey(
        RealtorProfile,
        on_delete=models.CASCADE,
        related_name='reviews_received',
        verbose_name='Риелтор'
    )
    
    rating = models.PositiveSmallIntegerField('Оценка', choices=RATING_CHOICES)
    text = models.TextField('Текст отзыва')
    
    is_approved = models.BooleanField('Одобрен', default=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
        unique_together = ['author', 'realtor']
    
    def __str__(self):
        return f"Отзыв от {self.author.get_full_name()} на {self.realtor.user.get_full_name()}"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.realtor.update_rating()
