# Register your models here.
from django.contrib import admin
from .models import Salle

# admin.site.register(Salle)
# class SalleAdmin(admin.ModelAdmin):
#     list_display = ('id', 'titre', 'date_creation')
#     search_fields = ('titre',)
# from django.contrib import admin
# from django.contrib.admin import ModelAdmin



from django.contrib import admin
from .models import *

admin.site.site_header = "Centre de Formation"

@admin.register(Salle)
class SalleAdmin(admin.ModelAdmin):
    list_display = ( 'nom',)
    search_fields = ('nom',)


@admin.register(Creneau)
class CreneauAdmin(admin.ModelAdmin):
    list_display = ('id', 'jour', 'heure_debut', 'heure_fin')
    list_filter = ('jour',)


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'intitule', 'salle', 'creneau')
    list_filter = ('salle', 'creneau')
    search_fields = ('intitule',)

@admin.register(Formateur)
class FormateurAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom', 'prenon', 'matricule')
    list_filter = ('nom', 'matricule')
    search_fields = ('matricule','nom')
