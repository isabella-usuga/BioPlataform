from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, AnalysisFeature


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])

    class Meta:
        model = User
        fields = ('email', 'full_name', 'institution', 'password')

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'full_name', 'institution', 'is_active', 'last_analysis')


class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisFeature
        fields = '__all__'
