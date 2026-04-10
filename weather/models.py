from django.db import models

class WeatherRecord(models.Model):
    city = models.CharField(max_length=100)
    temperature = models.FloatField()
    humidity = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)  # ← aquí agregamos el timestamp

    def __str__(self):
        return f"{self.city} - {self.temperature}°C"
