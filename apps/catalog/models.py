from django.db import models
from django.core.exceptions import ValidationError
from decimal import Decimal
from django.core.validators import MinValueValidator
from django.db.models import Q, F 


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

    class Meta:
        verbose_name_plural = 'Категории'
        verbose_name = 'категория'
        ordering = ['sort_order', 'name']

    def __str__(self):
        return self.name

    def clean(self):
        super().clean()

        current_parent = self.parent
        visited = set()

        while current_parent is not None:
            if (current_parent.pk == self.pk or current_parent.pk in visited):
                raise ValidationError({
                    'parent':'Обнаружена циклическая вложенность категории'
                })
            visited.add(current_parent.pk)
            current_parent = current_parent.parent


class Brand(models.Model):
    name = models.CharField(
        max_length=100, unique=True, 
        verbose_name="Название"
    )
    slug = models.SlugField(
        max_length=120, unique=True,
        allow_unicode=True, 
        verbose_name="URL"
    )
    logo = models.ImageField(
        upload_to='catalog/brands/', blank=True, null=True, 
        verbose_name="Логотип"
    )
    description = models.TextField(blank=True, verbose_name="Описание")
    website = models.URLField(blank=True, verbose_name="Официальный сайт")
    is_active = models.BooleanField(default=True, verbose_name="Активный бренд")

    class Meta:
        verbose_name = 'бренд'
        verbose_name_plural = 'Бренды'
        ordering = ['name']

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(
        max_length=100, unique=True, 
        verbose_name="Название"
    )
    slug = models.SlugField(
        max_length=120, unique=True,
        allow_unicode=True, 
        verbose_name="URL"
    )

    class Meta:
        verbose_name = 'тег'
        verbose_name_plural = 'Теги'
        ordering = ['name']

    def __str__(self):
        return self.name


class Product(models.Model):

    class Status(models.TextChoices):
        ACTIVE = 'active', 'Опубликован'
        DRAFT = 'draft', 'Черновик'
        PAUSED = 'paused', "Приостановлен"
        ARCHIVED = 'archived', "В архиве"

    name = models.CharField(max_length=155, verbose_name="Название")
    slug = models.SlugField(
        max_length=180, unique=True, 
        allow_unicode=True, verbose_name="URL"
    )
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT,
        related_name='products', verbose_name="Категория"
    )
    brand = models.ForeignKey(
        Brand, on_delete=models.PROTECT,
        related_name='products',verbose_name="Бренд",
        null=True, blank=True
    )
    tags = models.ManyToManyField(
        Tag, related_name='products', blank=True, verbose_name="Теги"
    )
    short_description = models.CharField(
        max_length=500, blank=True, verbose_name="Краткое описание"
    )
    description = models.TextField(blank=True, verbose_name="Описание")
    warranty_months = models.PositiveSmallIntegerField(
        default=0, verbose_name="Гарантия (месяцев)"
    )
    status = models.CharField(
        max_length=20, choices=Status.choices,
        default=Status.ACTIVE,
        db_index=True, verbose_name="Статус товара"
    )
    is_featured = models.BooleanField(
        default=False, verbose_name="Рекомендуемые товары"
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Дата создания"
    )
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name="Дата обновления"
    )

    class Meta:
        verbose_name = 'товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name 

    @property
    def is_in_stock(self):
        return self.variants.filter(
            is_active=True, stock__gt=0
        ).exists()

    @property
    def is_available(self):
        return (
            self.status == self.Status.ACTIVE and self.is_in_stock
        )


class ProductVariant(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        related_name='variants', verbose_name="Товар"
    )
    name = models.CharField(
        max_length=150, default='Стандартный',
        verbose_name="Название варианта"
    )
    sku = models.CharField(
        max_length=100, unique=True, verbose_name="Артикул"
    )
    price = models.DecimalField(
        max_digits=12, decimal_places=2, 
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Цена"
    )
    old_price = models.DecimalField(
        max_digits=12, decimal_places=2,
        null=True, blank=True,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Старая цена"
    )
    stock = models.PositiveIntegerField(
        default=0, verbose_name="Количество на складе"
    )
    is_active = models.BooleanField(default=True, verbose_name="Активный")
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Дата создания"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    class Meta:
        verbose_name = "вариант товара"
        verbose_name_plural = "Варианты товаров"
        ordering = ['price']
        constraints = [
            models.CheckConstraint(
                condition=Q(price__gt=0),
                name='variant_price_positive'
            ),
            models.CheckConstraint(
                condition=(
                    Q(old_price__isnull=True)
                    | Q(old_price__gt=F('price'))
                ),
                name='variant_valid_old_price'
            ),
        ]
        
    def __str__(self):
        return f"{self.product.name} - {self.name}"

    @property
    def is_available(self):
        return (
            self.is_active
            and self.stock > 0
            and self.product.status == Product.Status.ACTIVE
        )

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return round(
                (self.old_price - self.price) / self.old_price * 100
            )
        return 0


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE,
        related_name='images', verbose_name="Товар"
    )
    image = models.ImageField(
        upload_to='catalog/products/%Y/%m/',
        verbose_name="Фото"
    )
    alt_text = models.CharField(
        blank=True, max_length=255, verbose_name="Описание фото"
    )
    sort_order = models.PositiveSmallIntegerField(
        default=0, verbose_name="Порядок сортировки"
    )

    class Meta:
        verbose_name = 'фото товара'
        verbose_name_plural = 'Фотки товаров'
        ordering = ['sort_order', 'id']

    def __str__(self):
        return f"{self.product.name} {self.id}"