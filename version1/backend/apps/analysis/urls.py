from django.urls import path
from .views import ExecuteView, HistoryView
urlpatterns = [path('execute/', ExecuteView.as_view()), path('history/', HistoryView.as_view())]