from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name  = models.CharField(max_length=100)
    slug  = models.SlugField(unique=True, blank=True)
    icon  = models.CharField(max_length=10, default='🏷️')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = 'categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(models.Model):
    category      = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    name          = models.CharField(max_length=200)
    slug          = models.SlugField(unique=True, blank=True)
    description   = models.TextField(blank=True)
    price         = models.DecimalField(max_digits=12, decimal_places=2)
    live_price    = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, help_text='Harga saat live — kosongkan jika tidak sedang live')
    stock         = models.PositiveIntegerField(default=0)
    emoji         = models.CharField(max_length=10, default='🛍️')
    gradient_from = models.CharField(max_length=20, default='#b8d8f5')
    gradient_to   = models.CharField(max_length=20, default='#6FB3FF')
    is_active     = models.BooleanField(default=True)
    is_featured   = models.BooleanField(default=False)
    order         = models.PositiveIntegerField(default=0)
    created_at    = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def current_price(self):
        return self.live_price if self.live_price else self.price

    @property
    def is_in_stock(self):
        return self.stock > 0

    @property
    def discount_percent(self):
        if self.live_price and self.live_price < self.price:
            return int((1 - self.live_price / self.price) * 100)
        return 0

    def __str__(self):
        return self.name


class LiveEvent(models.Model):
    title        = models.CharField(max_length=200)
    description  = models.TextField(blank=True)
    products     = models.ManyToManyField(Product, related_name='live_events', blank=True)
    starts_at    = models.DateTimeField()
    ends_at      = models.DateTimeField(null=True, blank=True)
    is_active    = models.BooleanField(default=False)
    viewer_count = models.PositiveIntegerField(default=0)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-starts_at']

    def __str__(self):
        return self.title


class Cart(models.Model):
    session_key = models.CharField(max_length=40, unique=True, db_index=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    @property
    def total(self):
        return sum(item.subtotal for item in self.items.all())

    @property
    def item_count(self):
        return sum(item.quantity for item in self.items.all())

    def __str__(self):
        return f'Cart({self.session_key[:8]}…)'


class CartItem(models.Model):
    cart       = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product    = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity   = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    added_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['cart', 'product']

    @property
    def subtotal(self):
        return self.unit_price * self.quantity

    def __str__(self):
        return f'{self.quantity}× {self.product.name}'
