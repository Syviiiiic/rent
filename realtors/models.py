from django.db import models
from django.conf import settings


class RealtorProfile(models.Model):
    """Профиль риелтора"""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='realtor_profile',
        verbose_name='Пользователь'
    )
    
    company = models.CharField('Компания', max_length=200, blank=True)
    license_number = models.CharField('Номер лицензии', max_length=100, blank=True)
    experience_years = models.PositiveIntegerField('Опыт работы (лет)', default=0)
    specialization = models.CharField('Специализация', max_length=300, blank=True)
    service_areas = models.CharField('Районы работы', max_length=500, blank=True)
    
    commission_rate = models.DecimalField(
        'Комиссия (%)', max_digits=5, decimal_places=2, default=0
    )
    
    is_verified = models.BooleanField('Верифицирован', default=False)
    is_active = models.BooleanField('Активен', default=True)
    
    rating = models.DecimalField(
        'Рейтинг', max_digits=3, decimal_places=2, default=0
    )
    total_reviews = models.PositiveIntegerField('Всего отзывов', default=0)
    
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)
    
    class Meta:
        verbose_name = 'Профиль риелтора'
        verbose_name_plural = 'Профили риелторов'
        ordering = ['-rating', '-total_reviews']
    
    def __str__(self):
        return f"Риелтор: {self.user.get_full_name()}"
    
    def update_rating(self):
        """Обновить средний рейтинг на основе отзывов"""
        reviews = self.reviews_received.all()
        if reviews.exists():
            avg = sum(r.rating for r in reviews) / reviews.count()
            self.rating = round(avg, 2)
            self.total_reviews = reviews.count()
            self.save()
