from django.db import models
from django.core.exceptions import ValidationError


class Category(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название")
    slug = models.SlugField(
        max_length=180, unique=True,
        allow_unicode=True, verbose_name="URL"
    )
    parent = models.ForeignKey(
        'self', on_delete=models.PROTECT,
        related_name='children', null=True, blank=True, 
        verbose_name="Родительская категория"
    )
    description = models.TextField(blank=True, verbose_name="Описание")
    image = models.ImageField(
        upload_to='catalog/categories/', blank=True,
        verbose_name="Фотография категории"
    )
    is_active = models.BooleanField(
        default=True, verbose_name="Активная категория"
    )
    sort_order = models.PositiveIntegerField(
        default=0, verbose_name='Порядок сортировки'
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name='Дата обновления'
    )