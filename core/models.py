import json
from django.db import models


class Project(models.Model):
    name = models.CharField(max_length=200)
    type_display = models.CharField(max_length=100)
    type_key = models.CharField(max_length=50)
    description = models.TextField()
    emoji = models.CharField(max_length=10, default='🚀')
    gradient_from = models.CharField(max_length=20, default='#b8d8f5')
    gradient_to = models.CharField(max_length=20, default='#6FB3FF')
    tags = models.TextField(default='[]')
    link = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    @property
    def tags_list(self):
        try:
            return json.loads(self.tags)
        except (json.JSONDecodeError, TypeError):
            return []

    def __str__(self):
        return self.name


class Experience(models.Model):
    role = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    year_range = models.CharField(max_length=50)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.role} @ {self.company}'


class Skill(models.Model):
    category = models.CharField(max_length=100)
    icon = models.CharField(max_length=10, default='💡')
    items = models.TextField(default='[]')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    @property
    def items_list(self):
        try:
            return json.loads(self.items)
        except (json.JSONDecodeError, TypeError):
            return []

    def __str__(self):
        return self.category


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} <{self.email}>'
