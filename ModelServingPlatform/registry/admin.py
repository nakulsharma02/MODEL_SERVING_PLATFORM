from django.contrib import admin
from .models import MLModel,ModelVersion
# Register your models here.
admin.site.register(MLModel)
admin.site.register(ModelVersion)