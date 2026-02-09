from django.db import models
# from django.contrib.auth.models import User


class Company(models.Model):
    name = models.CharField(max_length=255, unique=True)


class Filial(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='filials')
    url = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')
    location = models.CharField(max_length=255)
    phone = models.CharField(max_length=255, default='')
    email = models.CharField(max_length=255, default='')
    photos = models.JSONField(blank=True, default=list)

    class Meta:
        unique_together = ("company", "url")
    def __str__(self):
        return self.title


class Facility(models.Model):
    filial = models.ForeignKey(Filial, on_delete=models.CASCADE, related_name="facilities")
    name = models.TextField()


class RoomType(models.Model):
    filial = models.ForeignKey(Filial, on_delete=models.CASCADE, related_name="rooms")
    name = models.CharField(max_length=255)
    pricing = models.DecimalField(max_digits=7, decimal_places=2)

    class Meta:
        unique_together = ("filial", "name")