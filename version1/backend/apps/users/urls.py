from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView
from .views import RegisterView, FeatureListView, AdminToggleView, AdminUserListView # pylint: disable=no-member

urlpatterns = [
    path('register/', RegisterView.as_view()), path('login/', TokenObtainPairView.as_view()),
    path('features/', FeatureListView.as_view()), path('admin/users/', AdminUserListView.as_view()),
    path('admin/features/<int:pk>/toggle/', AdminToggleView.as_view()),
]