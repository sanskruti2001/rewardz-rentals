from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta, date
from .services import fetch_book_details_from_openlibrary


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255, blank=True, null=True)
    number_of_pages = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.number_of_pages:
            data = fetch_book_details_from_openlibrary(self.title)
            if data:
                self.author = data.get('author', self.author)
                self.number_of_pages = data.get('number_of_pages', 100)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Rental(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rentals')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='rentals')
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(blank=True, null=True)
    total_fee = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)

    def calculate_fee(self):
        """Calculate rental fee based on duration."""
        if not self.end_date:
            return 0

        days_rented = (self.end_date - self.start_date).days
        if days_rented <= 30:
            return 0
        else:
            extra_months = (days_rented - 30) / 30
            fee = (self.book.number_of_pages / 100) * extra_months
            return round(fee, 2)

    def save(self, *args, **kwargs):
        self.total_fee = self.calculate_fee()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} rented {self.book.title}"
