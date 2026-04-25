import json
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
django.setup()

from authors.models import Author
from topics.models import Topic
from sources.models import Source
from pathlib import Path

# Load JSON data
data_file = Path(__file__).resolve().parent / 'data' / 'sources.json'
with open(data_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Clear existing data
print("Clearing existing data...")
Author.objects.all().delete()
Topic.objects.all().delete()
Source.objects.all().delete()

# Load Authors
print("Loading Authors...")
authors_map = {}
for author_data in data['authors']:
    author = Author.objects.create(
        id=author_data['id'],
        name=author_data['name'],
        nationality=author_data['nationality'],
        born=author_data.get('born'),
        died=author_data.get('died'),
        bio=author_data['bio'],
        notable_work=author_data['notable_work']
    )
    authors_map[author.id] = author
    print(f"  ✓ {author.name}")

# Load Topics
print("\nLoading Topics...")
topics_map = {}
for topic_data in data['topics']:
    topic = Topic.objects.create(
        id=topic_data['id'],
        name=topic_data['name'],
        era=topic_data['era'],
        description=topic_data['description'],
        color=topic_data['color']
    )
    topics_map[topic.id] = topic
    print(f"  ✓ {topic.name}")

# Load Sources
print("\nLoading Sources...")
for source_data in data['sources']:
    author = authors_map.get(source_data['author_id'])
    topic = topics_map.get(source_data['topic_id'])
    
    if author and topic:
        source = Source.objects.create(
            id=source_data['id'],
            title=source_data['title'],
            author=author,
            topic=topic,
            year=source_data['year'],
            type=source_data['type'],
            url=source_data['url'],
            description=source_data['description'],
            relevance=source_data['relevance']
        )
        print(f"{source.title}")
    else:
        print(f"Skipping {source_data['title']} (author or topic not found)")

print("\nData loaded successfully")
