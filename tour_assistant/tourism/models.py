from django.db import models

class TouristPlace(models.Model):
    name = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    history = models.TextField()
    timings = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    famous_for = models.CharField(max_length=200)
    image = models.ImageField(upload_to='media/places/')

    def __str__(self):
        return self.name
