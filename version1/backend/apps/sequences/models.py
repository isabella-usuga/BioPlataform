"""Models for biological sequence projects and sequences."""
import uuid
from django.db import models
from apps.users.models import User


class Project(models.Model):
    """Represents a collection of sequences grouped by a user."""

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        """Meta options for Project."""

        db_table = 'projects'
        unique_together = ('name', 'user')

    def __str__(self):
        """Return the project name."""
        return str(self.name)


class Sequence(models.Model):
    """Represents a biological DNA or RNA sequence."""

    SEQ_TYPES = (('DNA', 'ADN'), ('RNA', 'ARN'))

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    sequence_type = models.CharField(max_length=3, choices=SEQ_TYPES)
    sequence = models.TextField()
    project = models.ForeignKey(
        Project, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='sequences',
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sequences')
    is_reference = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        """Meta options for Sequence."""

        db_table = 'sequences'

    @property
    def length(self):
        """Return the length of the sequence excluding whitespace."""
        return len(str(self.sequence).replace('\n', '').replace(' ', '')) 
