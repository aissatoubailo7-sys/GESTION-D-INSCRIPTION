from django.contrib import admin
from .models import Inscription

@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'telephone', 'statut', 'created_at')
    search_fields = ('nom', 'email', 'telephone')
    list_filter = ('statut', 'created_at')
