"""Admin configuration for users, features, and activity models."""
from django.contrib import admin
from .models import User, AnalysisFeature, UserActivity


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Admin view for the User model."""

    list_display = ('email', 'full_name', 'institution', 'is_active')
    list_editable = ('is_active',)
    search_fields = ('email',)


@admin.register(AnalysisFeature)
class FeatureAdmin(admin.ModelAdmin):
    """Admin view for the AnalysisFeature model."""

    list_display = ('name', 'is_active', 'icon')
    list_editable = ('is_active',)


@admin.register(UserActivity)
class ActivityAdmin(admin.ModelAdmin):
    """Admin view for the UserActivity model."""

    list_display = ('user', 'action', 'timestamp')
    readonly_fields = ('timestamp',)
