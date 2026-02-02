from django.db import models

class SensorData(models.Model):
    heart_rate = models.IntegerField()
    temperature = models.FloatField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    sos = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)

