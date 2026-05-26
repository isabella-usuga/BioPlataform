"""URL configuration for the sequences app."""
from django.urls import path
from .views import ProjectView, SequenceView, UploadView

urlpatterns = [
    path('projects/', ProjectView.as_view()),
    path('', SequenceView.as_view()),
    path('upload/', UploadView.as_view()),
]
