"""Views for user authentication, registration, and admin management."""
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, AnalysisFeature, UserActivity
from .serializers import RegisterSerializer, UserSerializer, FeatureSerializer


class RegisterView(generics.CreateAPIView):
    """Handles user registration and returns JWT tokens."""

    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        """Register a new user and return JWT tokens."""
        ser = self.get_serializer(data=request.data)
        ser.is_valid(raise_exception=True)
        user = ser.save()
        refresh = RefreshToken.for_user(user)
        UserActivity.objects.create(user=user, action="Registro", description="Cuenta creada") # pylint: disable=no-member
        return Response({
            'user': UserSerializer(user).data,
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }, status=201)


class FeatureListView(generics.ListAPIView):
    """Returns the list of active analysis features."""

    serializer_class = FeatureSerializer
    permission_classes = [permissions.AllowAny]
    queryset = AnalysisFeature.objects.filter(is_active=True) # pylint: disable=no-member


class AdminToggleView(generics.UpdateAPIView):
    """Allows admins to toggle a feature's active status."""

    serializer_class = FeatureSerializer
    permission_classes = [permissions.IsAdminUser]

    def patch(self, request, *_args, **kwargs):
        """Toggle the active status of a feature."""
        pk = kwargs.get('pk')
        feature = AnalysisFeature.objects.get(pk=pk) # pylint: disable=no-member
        feature.is_active = not feature.is_active
        feature.save()
        return Response(FeatureSerializer(feature).data)


class AdminUserListView(generics.ListAPIView):
    """Allows admins to list and toggle user active status."""

    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser]

    def patch(self, request, *_args, **kwargs):
        """Toggle the active status of a user."""
        pk = kwargs.get('pk')
        user = User.objects.get(pk=pk)
        user.is_active = request.data.get('is_active', user.is_active)
        user.save()
        estado = 'activado' if user.is_active else 'desactivado'
        UserActivity.objects.create( # pylint: disable=no-member
            user=request.user,
            action="Toggle Usuario",
            description=f"Usuario {user.email} {estado}",
        )
        return Response(UserSerializer(user).data)
