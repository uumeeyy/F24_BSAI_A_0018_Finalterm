from django.contrib import admin
from .models import Category, Ticket


class TicketAdmin(admin.ModelAdmin):
    # Columns displayed in the Ticket list table inside Django Admin
    list_display = ('title', 'priority', 'category', 'reporter', 'created_at')
    list_filter = ('priority', 'category')
    search_fields = ('title', 'description')


admin.site.register(Category)
admin.site.register(Ticket, TicketAdmin)