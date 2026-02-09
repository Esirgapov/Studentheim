from project.models import Company, Filial, Facility, RoomType
from scraper.wihast import crawl
from decimal import Decimal
from django.db import transaction

@transaction.atomic
def load():
    first_branch = crawl()
    
    company, _ = Company.objects.get_or_create(name="Wihast")

    for basic_data in first_branch:
        # Filial data
        filial, _ = Filial.objects.update_or_create(
            company=company,
            url=basic_data["url"],
            defaults={
                "title": basic_data["title"],
                "location": basic_data["location"],
                "description": basic_data["description"],
                "photos": basic_data["photos"],
                "phone": basic_data["phone"],
                "email": basic_data["email"]
            }
        )
    
        # Facility data
        for fac in basic_data["facilities"]:
            Facility.objects.get_or_create(filial=filial, name=fac)

        # RoomType data
        
        for name, price in basic_data['pricing'].items():
            RoomType.objects.update_or_create(
                filial=filial, 
                name=name, 
                defaults={"pricing": Decimal(price)}
            )