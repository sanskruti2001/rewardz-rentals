from django.urls import path
from .views import extend_rental

urlpatterns = [
    path('extend/<int:rental_id>/', extend_rental, name='extend_rental'),
]
