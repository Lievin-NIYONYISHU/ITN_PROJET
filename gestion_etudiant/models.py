# Create your models here.

from django.db import models

class Salle(models.Model):
    id_salle = models.CompositePrimaryKey()
    nom = models.CharField(max_length=100)
    capacite = models.PositiveIntegerField()

    def __str__(self):
        return self.nom


class Creneau(models.Model):
    id_creneau = models.CompositePrimaryKey()
    date = models.DateField()
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()

    def __str__(self):
        return f"{self.date} {self.heure_debut}-{self.heure_fin}"


class Session(models.Model):
    id_session = models.CompositePrimaryKey()
    intitule = models.CharField(max_length=150)
    id_salle = models.ForeignKey(Salle, on_delete=models.CASCADE)
    id_creneau = models.ForeignKey(Creneau, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['salle', 'creneau'],
                name='unique_session_par_salle_et_creneau'
            )
        ]

    def __str__(self):
        return self.intitule
