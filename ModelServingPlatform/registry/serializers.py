from rest_framework import serializers
from .models import MLModel, ModelVersion
class MLModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = MLModel
        fields = ["id","name","description","owner","created_at"]
        read_only_fields = ["owner","created_at"]

class ModelVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModelVersion
        fields = ["id","ml_model","version_number","model_file","input_schema","is_active","uploaded_at"]
        read_only_fields = ["ml_model","version_number","is_active","uploaded_at"]
        