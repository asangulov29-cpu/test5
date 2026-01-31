from django.contrib import admin
from .models import Clothing

@admin.register(Clothing)
class ClothingAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'size', 'price')
    list_filter = ('category',)