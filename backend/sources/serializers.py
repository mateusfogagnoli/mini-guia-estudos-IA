from rest_framework import serializers
from .models import Source
from authors.serializers import AuthorSerializer
from topics.serializers import TopicSerializer

class SourceSerializer(serializers.ModelSerializer):
    author_id = serializers.IntegerField(source='author.id')
    topic_id = serializers.IntegerField(source='topic.id')
    
    class Meta:
        model = Source
        fields = ['id', 'title', 'author_id', 'topic_id', 'year', 'type', 'url', 'description', 'relevance']
