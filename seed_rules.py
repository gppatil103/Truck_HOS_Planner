from django.core.management.base import BaseCommand
from api.models import RegionalRule

class Command(BaseCommand):
    help = 'Seeds the database with initial regional HOS rules.'

    def handle(self, *args, **options):
        self.stdout.write('Seeding regional rules...')

        rules = [
            {'name': 'USA', 'cycle_type': '70/8'},
            {'name': 'USA', 'cycle_type': '60/7'},
            {'name': 'Canada South', 'cycle_type': '70/7'},
            {'name': 'Canada North', 'cycle_type': '80/7'},
        ]

        for rule_data in rules:
            rule, created = RegionalRule.objects.get_or_create(
                name=rule_data['name'],
                cycle_type=rule_data['cycle_type']
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created rule: {rule}'))

        self.stdout.write(self.style.SUCCESS('Database seeding complete.'))