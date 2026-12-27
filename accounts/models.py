from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Кастомная модель пользователя с ролями"""
    ROLE_CHOICES = (
        ('client', 'Клиент (арендатор)'),
        ('owner', 'Владелец квартиры'),
        ('realtor', 'Риелтор'),
    )
    
    role = models.CharField('Роль', max_length=20, choices=ROLE_CHOICES, default='client')
    phone = models.CharField('Телефон', max_length=20, blank=True)
    avatar = models.ImageField('Аватар', upload_to='avatars/', blank=True, null=True)
    city = models.CharField('Город', max_length=100, blank=True)
    bio = models.TextField('О себе', blank=True)
    created_at = models.DateTimeField('Дата регистрации', auto_now_add=True)
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
    
    @property
    def is_client(self):
        return self.role == 'client'
    
    @property
    def is_owner(self):
        return self.role == 'owner'
    
    @property
    def is_realtor(self):
        return self.role == 'realtor'
