
from django.contrib import admin
from django.urls import path, include   # ← ADD include here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]

