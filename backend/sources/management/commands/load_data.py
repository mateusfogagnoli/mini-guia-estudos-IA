import json
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from authors.models import Author
from topics.models import Topic
from sources.models import Source


class Command(BaseCommand):
    help = 'Load data from sources.json into the database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Clear existing data before loading',
        )

    def handle(self, *args, **options):
        data_file = Path(__file__).resolve().parent.parent.parent.parent / 'data' / 'sources.json'
        
        if not data_file.exists():
            raise CommandError(f'Data file not found: {data_file}')

        try:
            with open(data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except json.JSONDecodeError as e:
            raise CommandError(f'Invalid JSON file: {e}')

        # Clear existing data if requested
        if options['clear']:
            self.stdout.write(self.style.WARNING('Clearing existing data...'))
            Author.objects.all().delete()
            Topic.objects.all().delete()
            Source.objects.all().delete()

        # Load Authors
        self.stdout.write('Loading Authors...')
        authors_map = {}
        for author_data in data.get('authors', []):
            author, created = Author.objects.get_or_create(
                id=author_data['id'],
                defaults={
                    'name': author_data['name'],
                    'nationality': author_data['nationality'],
                    'born': author_data.get('born'),
                    'died': author_data.get('died'),
                    'bio': author_data['bio'],
                    'notable_work': author_data['notable_work']
                }
            )
            authors_map[author.id] = author
            status = '(created)' if created else '(exists)'
            self.stdout.write(f'  ✓ {author.name} {status}')

        # Load Topics
        self.stdout.write('\nLoading Topics...')
        topics_map = {}
        for topic_data in data.get('topics', []):
            topic, created = Topic.objects.get_or_create(
                id=topic_data['id'],
                defaults={
                    'name': topic_data['name'],
                    'era': topic_data['era'],
                    'description': topic_data['description'],
                    'color': topic_data['color']
                }
            )
            topics_map[topic.id] = topic
            status = '(created)' if created else '(exists)'
            self.stdout.write(f'  ✓ {topic.name} {status}')

        # Load Sources
        self.stdout.write('\nLoading Sources...')
        created_count = 0
        skipped_count = 0
        for source_data in data.get('sources', []):
            author = authors_map.get(source_data['author_id'])
            topic = topics_map.get(source_data['topic_id'])
            
            if not author or not topic:
                self.stdout.write(
                    self.style.WARNING(
                        f'  ✗ Skipping "{source_data["title"]}" (author or topic not found)'
                    )
                )
                skipped_count += 1
                continue

            source, created = Source.objects.get_or_create(
                id=source_data['id'],
                defaults={
                    'title': source_data['title'],
                    'author': author,
                    'topic': topic,
                    'year': source_data['year'],
                    'type': source_data['type'],
                    'url': source_data['url'],
                    'description': source_data['description'],
                    'relevance': source_data['relevance']
                }
            )
            if created:
                created_count += 1
            self.stdout.write(f'  ✓ {source.title}')

        # Summary
        self.stdout.write(self.style.SUCCESS(f'\n✅ Data loading complete!'))
        self.stdout.write(f'  Sources created: {created_count}')
        if skipped_count > 0:
            self.stdout.write(self.style.WARNING(f'  Sources skipped: {skipped_count}'))
