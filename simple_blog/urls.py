from django.contrib import admin
from django.urls import path
from webapp.views import cat_start_view, cat_stats_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', cat_start_view),
    path('cat_stats/', cat_stats_view),
]