from rest_framework import serializers
from .models import Project, Sequence


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id', 'name', 'description', 'created_at')
        read_only_fields = ('user',)


class SequenceSerializer(serializers.ModelSerializer):
    length = serializers.ReadOnlyField()

    class Meta:
        model = Sequence
        fields = ('id', 'name', 'sequence_type', 'sequence', 'project',
                  'is_reference', 'length', 'created_at')
        read_only_fields = ('user', 'length', 'created_at')

    def validate_sequence(self, val):
        return val.upper().replace('\n', '').replace(' ', '')
