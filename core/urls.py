from django.contrib import admin
from django.urls import include, path

from courses.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('users.urls')),
    path('', dashboard, name='dashboard'),
    path('courses/', include('courses.urls')),
    path('analytics/', include('analytics_app.urls')),
]
