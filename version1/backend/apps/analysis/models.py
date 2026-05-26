import uuid
from django.db import models
from apps.users.models import User
class AnalysisResult(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    type = models.CharField(max_length=30)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='results')
    result_data = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: db_table = 'analysis_results'