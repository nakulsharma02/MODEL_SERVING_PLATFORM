from django.db import models
from django.conf import settings
# Create your models here.
class MLModel(models.Model):
    name = models.CharField("Name of ML Model",max_length=100)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["name"],name="uniqueModelName")]
    def __str__(self):
        return self.name
class ModelVersion(models.Model):
    ml_model = models.ForeignKey(MLModel, on_delete=models.CASCADE, related_name="versions")
    version_number = models.PositiveIntegerField()
    model_file = models.FileField(upload_to="models/", max_length=100)
    input_schema = models.JSONField(default=dict)
    is_active = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["version_number","ml_model"],name="uniqueCons")]
    def __str__(self):
        return f"Model Name is {self.ml_model.name} and Version is {self.version_number}"
    