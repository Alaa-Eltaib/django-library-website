from django.core.management.base import BaseCommand
from catalog.models import Category, Book


class Command(BaseCommand):
    help = 'Populate the database with sample categories and books for testing/demo purposes.'

    def handle(self, *args, **options):
        categories = ['Fiction', 'Science', 'History', 'Children']
        cat_objs = {}
        for name in categories:
            cat, _ = Category.objects.get_or_create(name=name)
            cat_objs[name] = cat

        sample_books = [
            ('The Silent Orchard', 'Amina Fahmy', 'Fiction', 2021, True),
            ('Stars Beyond Reach', 'Karim Aziz', 'Science', 2019, True),
            ('Echoes of the Nile', 'Layla Hassan', 'History', 2020, True),
            ('The Curious Fox', 'Nora Adel', 'Children', 2022, True),
            ('Quantum Whispers', 'Omar Said', 'Science', 2023, False),
            ('The Last Caravan', 'Youssef Nabil', 'History', 2018, False),
        ]
        for title, author, cat_name, year, featured in sample_books:
            Book.objects.get_or_create(
                title=title,
                defaults=dict(
                    author=author,
                    category=cat_objs[cat_name],
                    published_year=year,
                    is_featured=featured,
                    description=f'A wonderful book titled "{title}" by {author}.',
                    copies_available=3,
                )
            )

        self.stdout.write(self.style.SUCCESS('Sample data created successfully.'))
