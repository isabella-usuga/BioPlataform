from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.users.urls')),
    path('api/seq/', include('apps.sequences.urls')),
    path('api/analysis/', include('apps.analysis.urls')),
    path('api/reports/', include('apps.reports.urls')),
]