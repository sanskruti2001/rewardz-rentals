from django.shortcuts import get_object_or_404
from django.utils import timezone
from datetime import timedelta
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Rental

@api_view(['POST'])
def extend_rental(request, rental_id):
    """
    Admin can extend a rental; fee auto-calculated.
    """
    rental = get_object_or_404(Rental, id=rental_id)
    rental.end_date = timezone.now().date() + timedelta(days=30)
    rental.save()
    return Response({
        "message": "Rental extended successfully.",
        "user": rental.user.username,
        "book": rental.book.title,
        "new_end_date": rental.end_date,
        "total_fee": rental.total_fee
    })
