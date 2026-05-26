from django.contrib import admin
from .models import AnalysisResult
@admin.register(AnalysisResult)
class RAdmin(admin.ModelAdmin): list_display=('id','type','user','created_at'); readonly_fields=('result_data',)