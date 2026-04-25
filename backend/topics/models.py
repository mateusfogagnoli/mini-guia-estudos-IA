from django.db import models

class Topic(models.Model):
    name = models.CharField(max_length=255)
    era = models.CharField(max_length=100)
    description = models.TextField()
    color = models.CharField(max_length=7)  # Hex color like #6366f1

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['id']
