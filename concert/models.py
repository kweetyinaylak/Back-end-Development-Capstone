from datetime import datetime
from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _


# Create your models here.

class Concert(models.Model):
    concert_name = models.CharField(max_length=255)
    duration = models.IntegerField()
    city = models.CharField(max_length=255)
    date = models.DateField(default=datetime.now)


class Photo(models.Model):
    id = models.IntegerField(primary_key=True)
    pic_url = models.CharField(max_length=1000)
    event_country = models.CharField(max_length=255)
    event_state = models.CharField(max_length=255)
    event_city = models.CharField(max_length=255)
    event_date = models.DateField(default=datetime.now)


class Song(models.Model):
    id = models.IntegerField(primary_key=True)
    title = models.CharField(max_length=255)
    lyrics = models.TextField()


class ConcertAttending(models.Model):
    class Attending(models.TextChoices):
        NOTHING = "-", _("-")
        NO = "No", _("No")
        YES = "Yes", _("Yes")

    concert = models.ForeignKey(
        Concert, null=True, on_delete=models.CASCADE
    )
    user = models.ForeignKey(
        User, null=True, on_delete=models.CASCADE
    )
    attending = models.CharField(
        max_length=100,
        choices=Attending.choices,
        default=Attending.NOTHING,
    )

    class Meta:
        unique_together = ["concert", "user"]