from django.db import models

# Create your models here.
class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50, unique=True)

    class Meta:
        ordering = ['brand', 'model']

    def __str__(self):
        return f"{self.brand} {self.model} ({self.registration_number})"


class Car(Vehicle):
    number_of_doors = models.IntegerField()

    def __str__(self):
        return f"Car: {super().__str__()}"


class Motorcycle(Vehicle):
    engine = models.CharField(max_length=100)

    def __str__(self):
        return f"Motorcycle: {super().__str__()}"