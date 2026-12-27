from django.db import models
from django.conf import settings


class Apartment(models.Model):
    """Модель квартиры для аренды"""
    ROOM_CHOICES = (
        ('studio', 'Студия'),
        ('1', '1-комнатная'),
        ('2', '2-комнатная'),
        ('3', '3-комнатная'),
        ('4+', '4+ комнат'),
    )
    
    STATUS_CHOICES = (
        ('active', 'Активна'),
        ('rented', 'Сдана'),
        ('inactive', 'Скрыта'),
    )
    
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='apartments',
        verbose_name='Владелец'
    )
    realtor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_apartments',
        verbose_name='Риелтор'
    )
    
    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    address = models.CharField('Адрес', max_length=300)
    city = models.CharField('Город', max_length=100)
    district = models.CharField('Район', max_length=100, blank=True)
    
    rooms = models.CharField('Комнаты', max_length=10, choices=ROOM_CHOICES)
    floor = models.PositiveIntegerField('Этаж')
    total_floors = models.PositiveIntegerField('Всего этажей')
    area = models.PositiveIntegerField('Площадь (м²)')
    
    price = models.PositiveIntegerField('Цена (руб/мес)')
    deposit = models.PositiveIntegerField('Залог (руб)', blank=True, null=True)
    
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='active')
    
    has_furniture = models.BooleanField('Мебель', default=False)
    has_appliances = models.BooleanField('Бытовая техника', default=False)
    has_wifi = models.BooleanField('Wi-Fi', default=False)
    has_parking = models.BooleanField('Парковка', default=False)
    pets_allowed = models.BooleanField('Можно с животными', default=False)
    
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)
    
    class Meta:
        verbose_name = 'Квартира'
        verbose_name_plural = 'Квартиры'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.address}"
    
    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return sum(r.rating for r in reviews) / reviews.count()
        return 0


class ApartmentImage(models.Model):
    """Фотографии квартиры"""
    apartment = models.ForeignKey(
        Apartment,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField('Фото', upload_to='apartments/')
    is_main = models.BooleanField('Главное фото', default=False)
    order = models.PositiveIntegerField('Порядок', default=0)
    
    class Meta:
        verbose_name = 'Фото квартиры'
        verbose_name_plural = 'Фото квартир'
        ordering = ['order']
    
    def __str__(self):
        return f"Фото для {self.apartment.title}"
