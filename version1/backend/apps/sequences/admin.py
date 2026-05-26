"""Admin configuration for the sequences app."""
from django.contrib import admin
from .models import Project, Sequence


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin view for the Project model."""

    list_display = ('name', 'user', 'created_at')


@admin.register(Sequence)
class SequenceAdmin(admin.ModelAdmin):
    """Admin view for the Sequence model."""

    list_display = ('name', 'sequence_type', 'user', 'is_reference')
    list_filter = ('sequence_type',)
