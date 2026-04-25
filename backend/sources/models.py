from django.db import models
from authors.models import Author
from topics.models import Topic

class Source(models.Model):
    SOURCE_TYPES = [
        ('paper', 'Paper'),
        ('proposta', 'Proposta'),
        ('relatório', 'Relatório'),
    ]
    
    title = models.CharField(max_length=500)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    year = models.IntegerField()
    type = models.CharField(max_length=20, choices=SOURCE_TYPES)
    url = models.URLField()
    description = models.TextField()
    relevance = models.CharField(max_length=100)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-year']
