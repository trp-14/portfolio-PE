from django.contrib import admin
from .models import Project, Experience, Skill, ContactMessage


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['order', 'name', 'type_display', 'type_key']
    list_editable = ['order']
    list_display_links = ['name']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['order', 'role', 'company', 'year_range']
    list_editable = ['order']
    list_display_links = ['role']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['order', 'category', 'icon']
    list_editable = ['order']
    list_display_links = ['category']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at', 'is_read']
    list_filter = ['is_read']
    readonly_fields = ['name', 'email', 'message', 'created_at']

    def has_add_permission(self, request):
        return False
