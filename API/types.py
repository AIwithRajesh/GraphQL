import strawberry_django
from strawberry import auto

from . import models

@strawberry_django.type(models.Fruit)
class Fruit:
    id: auto
    name: auto
    category: auto
    color: "Color"

@strawberry_django.type(models.Color)
class Color:
    id: auto
    name: auto
    fruits: list[Fruit]

@strawberry_django.type(models.Employee)
class Employee:
    id: auto
    name: auto
    employee_id: auto
    phone_number: auto
    employee_id: auto