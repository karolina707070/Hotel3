from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Администратор'),
        ('manager', 'Менеджер'),
        ('client', 'Клиент'),
        ('guest', 'Гость'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='guest')

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='hotel_user_set',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='hotel_user_set',
    )

# Create your models here.
class Document(models.Model):
    series = models.IntegerField()
    number = models.IntegerField()
    date = models.DateField()
    code = models.CharField(max_length=100)

class Category(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)


class Object(models.Model):
    name = models.CharField(max_length=100)


class Service(models.Model):
    name = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=255)


class Guest(models.Model):
    fio = models.TextField()
    telephone = models.IntegerField()
    date = models.DateTimeField()
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    discount = models.IntegerField()


class Room(models.Model):
    floor = models.IntegerField()
    numberOfRooms = models.IntegerField()
    numberOfBeds = models.IntegerField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)


class Equipment(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    object = models.ForeignKey(Object, on_delete=models.CASCADE)


class Booking(models.Model):
    client = models.ForeignKey(Guest, on_delete=models.CASCADE)
    number = models.ForeignKey(Room, on_delete=models.CASCADE)
    checkInDate = models.DateTimeField()
    departureDate = models.DateTimeField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    paidFact = models.BooleanField()


class ProvisionOfServices(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    date = models.DateTimeField()