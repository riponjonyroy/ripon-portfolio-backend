from django.contrib import admin
from .models import Skill, Project, Experience, Certification


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'icon_class', 'order']
    list_filter = ['category']
    search_fields = ['name']
    ordering = ['order', 'name']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'featured', 'order']
    list_filter = ['featured']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['order', 'title']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'start_date', 'end_date', 'order']
    search_fields = ['title', 'company']
    ordering = ['order', '-start_date']


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['name', 'issuer', 'issued_date']
    search_fields = ['name', 'issuer']
    ordering = ['-issued_date']
