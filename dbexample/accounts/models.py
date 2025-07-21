from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django_countries.fields import CountryField


class User(AbstractUser):
    phone_number = PhoneNumberField("phone number", blank=True)
    country = CountryField()
