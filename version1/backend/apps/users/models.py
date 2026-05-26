"""Models for user authentication, features, and activity tracking."""
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager


class UserManager(BaseUserManager):
    """Custom manager that uses email as the unique identifier."""

    def create_user(self, email, password=None, **extra):
        """Create and return a regular user with the given email and password."""
        if not email:
            raise ValueError("Email obligatorio")
        user = self.model(email=self.normalize_email(email), **extra)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password=None, **extra):
        """Create and return a superuser with staff and superuser privileges."""
        extra.setdefault('is_staff', True)
        extra.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra)


class User(AbstractUser):
    """Custom user model that uses email instead of username."""

    username = None
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150, blank=True)
    institution = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    last_analysis = models.DateTimeField(null=True, blank=True)
    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']

    class Meta:
        """Meta options for User."""

        db_table = 'users'


class AnalysisFeature(models.Model):
    """Represents a toggleable analysis feature available to users."""

    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    icon = models.CharField(max_length=10, default='🧬')

    class Meta:
        """Meta options for AnalysisFeature."""

        db_table = 'features'

    def __str__(self):
        """Return the feature name."""
        return str(self.name)


class UserActivity(models.Model):
    """Records actions performed by a user for audit purposes."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    action = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        """Meta options for UserActivity."""

        db_table = 'user_activities'
