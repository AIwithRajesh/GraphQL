import strawberry
import strawberry_django
from strawberry_django.optimizer import DjangoOptimizerExtension
from strawberry_django import mutations

from .models import Employee as EmployeeModel, Fruit as FruitModel

# ===========================
# GraphQL Types
# ===========================

@strawberry_django.type(EmployeeModel)
class Employee:
    id: strawberry.auto
    name: strawberry.auto
    address: strawberry.auto
    phone_number: strawberry.auto
    employee_id: strawberry.auto

@strawberry_django.type(FruitModel)
class Fruit:
    id: strawberry.auto
    name: strawberry.auto

# ===========================
# Inputs & Filters
# ===========================

@strawberry_django.input(EmployeeModel)
class EmployeeInput:
    name: strawberry.auto
    address: strawberry.auto
    phone_number: strawberry.auto
    employee_id: strawberry.auto

# For partial update (PATCH-like)
@strawberry_django.partial(EmployeeModel)
class EmployeeInputPartial:
    name: strawberry.auto
    address: strawberry.auto
    phone_number: strawberry.auto

@strawberry_django.filter(EmployeeModel)
class EmployeeFilter:
    id: strawberry.auto
    name: strawberry.auto
    phone_number: strawberry.auto

# ===========================
# Query Type
# ===========================

@strawberry.type
class Query:
    fruits: list[Fruit] = strawberry_django.field()
    employees: list[Employee] = strawberry_django.field()

# ===========================
# Mutation Type
# ===========================

@strawberry.type
class Mutation:
    create_employee: Employee = mutations.create(EmployeeInput)
    update_employee: Employee = mutations.update(EmployeeInputPartial, filters=EmployeeFilter)
    delete_employee: Employee = mutations.delete(filters=EmployeeFilter)

# ===========================
# Schema
# ===========================

schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
    extensions=[DjangoOptimizerExtension],
)
