from rest_framework import serializers
from .models import AnalysisResult


class AnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisResult
        fields = ['id', 'type', 'result_data', 'created_at']
