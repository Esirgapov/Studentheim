from django.core.management.base import BaseCommand
from services.accomodation_loader import load

class Command(BaseCommand):
    help = "Load Wihast data from scraper"

    def handle(self, *args, **options):
        load()
        self.stdout.write(self.style.SUCCESS("Wihast data loaded successfully"))
        