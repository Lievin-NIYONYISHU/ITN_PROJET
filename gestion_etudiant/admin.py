# Register your models here.
from django.contrib import admin
from .models import Salle

admin.site.register(Salle)
class SalleAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'date_creation')
    search_fields = ('titre',)
