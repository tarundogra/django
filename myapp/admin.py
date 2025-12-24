# admin.py
from django.contrib import admin
from .models import Student  # Import the model

class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'age', 'roll_number', 'classroom']

admin.site.register(Student, StudentAdmin)
