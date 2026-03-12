# Register your models here.
from django.contrib import admin
from .models import Salle
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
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
    
class UserAdmin(BaseUserAdmin):
    """
    Admin personnalisé : affiche username, date d'inscription,
    statut actif — adapté à une inscription simple (username + code).
    """
    list_display  = ("username", "date_joined", "is_active", "is_staff")
    list_filter   = ("is_active", "is_staff", "date_joined")
    search_fields = ("username",)
    ordering      = ("-date_joined",)   # plus récents en premier

    # Simplifier le formulaire d'édition dans l'admin
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Statut", {"fields": ("is_active", "is_staff", "is_superuser")}),
        ("Dates", {"fields": ("last_login", "date_joined")}),
    )


# Remplacer l'admin User par défaut
admin.site.unregister(User)
admin.site.register(User, UserAdmin)