from django.db import models

class Inscription(models.Model):
    STATUT_CHOICES = [
        ('en attente', 'En attente'),
        ('confirmé', 'Confirmé'),
        ('annulé', 'Annulé'),
    ]

    nom = models.CharField(max_length=50)
    prenom = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    telephone = models.CharField(max_length=20)
    adresse = models.CharField(max_length=50)
    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en attente'
    )
    created_at = models.DateTimeField(auto_now_add=True)  # créé automatiquement
    updated_at = models.DateTimeField(auto_now=True)      # mis à jour automatiquement

    def __str__(self):
        return f"{self.nom} - {self.email} ({self.statut})"
