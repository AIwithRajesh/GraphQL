from django.shortcuts import render
import strawberry
from strawberry.types import Info
from .models import Fruit

@strawberry.type
class FruitType:
    id: int
    name: str
    color: str

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_fruit(self, name: str, color: str, Info: Info) -> FruitType:
        fruit = Fruit.objects.create(name=name, color=color)
        return FruitType(id=fruit.id, name=fruit.name, color=fruit.color)

@strawberry.type
class Query:
    @strawberry.field
    def fruit(self, info: Info):
        return [FruitType(id=f.id, name=f.name, color=f.color ) for f in Fruit.objects.all()]

