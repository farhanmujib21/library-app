from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Book(models.Model):
    title       = models.CharField(max_length=200)
    author      = models.CharField(max_length=150)
    category    = models.ForeignKey(Category, on_delete=models.SET_NULL,
                                    null=True, blank=True, related_name='books')
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    description = models.TextField(blank=True)
    published_year = models.PositiveIntegerField(null=True, blank=True)
    stock       = models.PositiveIntegerField(default=1)
    is_available = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Member(models.Model):
    name        = models.CharField(max_length=150)
    email       = models.EmailField(unique=True)
    phone       = models.CharField(max_length=20, blank=True)
    address     = models.TextField(blank=True)
    joined_date = models.DateField(auto_now_add=True)
    is_active   = models.BooleanField(default=True)

    def __str__(self):
        return self.name