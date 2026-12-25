from django.db import models
from registry.models import ModelVersion
# Create your models here.
class PredictionLog(models.Model):
    model_version = models.ForeignKey(ModelVersion,on_delete=models.CASCADE)
    input_data = models.JSONField(default=dict)
    output_data = models.JSONField(default=dict)
    latency_ms = models.FloatField(null=True,blank=True)
    status = models.CharField(max_length=10,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Model Name is {self.model_version.ml_model.name}, Status is {self.status}, Created at {self.created_at}"
    