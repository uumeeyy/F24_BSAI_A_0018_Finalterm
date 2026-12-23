from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        # Fixes plural spelling in Django Admin ("Categorys" -> "Categories")
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class Ticket(models.Model):
    # Choices stored as (database_value, display_label)
    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='Medium',
    )
    # Automatically saves the date and time when the ticket is first created
    created_at = models.DateTimeField(auto_now_add=True)

    # PROTECT prevents deleting a category if tickets still belong to it
    category = models.ForeignKey(Category, on_delete=models.PROTECT)

    # CASCADE deletes a user's tickets if that user account is deleted
    reporter = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} ({self.priority})"

    def get_absolute_url(self):
        # Returns the detail page URL for this ticket (used by views and templates)
        return reverse('ticket_detail', kwargs={'pk': self.pk})