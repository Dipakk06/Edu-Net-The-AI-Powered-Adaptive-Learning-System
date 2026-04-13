from django.urls import path

from .views import weakness_heatmap

urlpatterns = [
    path('heatmap/', weakness_heatmap, name='weakness-heatmap'),
]
