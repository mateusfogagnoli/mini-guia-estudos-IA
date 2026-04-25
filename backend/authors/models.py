from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    nationality = models.CharField(max_length=255)
    born = models.IntegerField(null=True, blank=True)
    died = models.IntegerField(null=True, blank=True)
    bio = models.TextField()
    notable_work = models.CharField(max_length=500)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['id']
