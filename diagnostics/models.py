from django.db import models

class Symptom(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    possible_cause = models.TextField()
    danger_level = models.CharField(max_length=20, choices=[('low', 'Low'), ('medium', 'Medium'), ('high', 'High')])

    def __str__(self):
        return self.name