from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin panel
    path('admin/', admin.site.urls),

    # Built-in Django authentication views (login, logout, password views)
    path('accounts/', include('django.contrib.auth.urls')),

    # Include all CampusFix ticket URLs at the site root
    path('', include('tickets.urls')),
]