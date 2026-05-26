"""URL configuration for the reports app."""
from django.urls import path
from .views import DashboardView, UserReportView

urlpatterns = [
    path('dashboard/', DashboardView.as_view()),
    path('user/', UserReportView.as_view()),
]
