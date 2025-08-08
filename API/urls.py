from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .schema import schema
from strawberry.django.views import AsyncGraphQLView
from django.urls import path

@method_decorator(csrf_exempt, name="dispatch")
class MyGraphQLView(AsyncGraphQLView):
    pass

urlpatterns = [
    path('graphql/', MyGraphQLView.as_view(schema=schema)),
]
