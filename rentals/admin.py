from django.contrib import admin
from django.db.models import Sum
from django.http import HttpResponse
from .models import Book, Rental
import requests
from datetime import timedelta
from django.utils import timezone

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'number_of_pages')

@admin.action(description='📊 View total fees per student')
def rental_summary(modeladmin, request, queryset):
    """Generate a simple text report of total fees per student."""
    summary = queryset.values('user__username').annotate(total_fee=Sum('total_fee'))
    lines = [f"{item['user__username']}: ${item['total_fee']}" for item in summary]
    return HttpResponse("\n".join(lines), content_type='text/plain')

@admin.register(Rental)
class RentalAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'start_date', 'end_date', 'total_fee')
    actions = [rental_summary]  # ✅ Add this line

    def save_model(self, request, obj, form, change):
        if not obj.start_date:
            obj.start_date = timezone.now().date()

        if not change:
            title = obj.book.title
            url = f"https://openlibrary.org/search.json?title={title}"
            response = requests.get(url)
            data = response.json()

            if data['docs']:
                pages = data['docs'][0].get('number_of_pages_median', 100)
                obj.book.number_of_pages = pages
                obj.book.author = data['docs'][0].get('author_name', ['Unknown'])[0]
                obj.book.save()

        one_month_after = obj.start_date + timedelta(days=30)
        if obj.end_date and obj.end_date > one_month_after:
            extra_months = (obj.end_date - one_month_after).days // 30
            obj.total_fee = (obj.book.number_of_pages / 100) * extra_months
        else:
            obj.total_fee = 0.0

        super().save_model(request, obj, form, change)
