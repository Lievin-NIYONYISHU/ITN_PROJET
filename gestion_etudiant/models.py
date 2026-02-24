from django.db import models


class Salle(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


class Creneau(models.Model):
    jour = models.CharField(max_length=20)
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()

    def __str__(self):
        return f"{self.jour} {self.heure_debut}-{self.heure_fin}"


class Session(models.Model):
    intitule = models.CharField(max_length=150)
    salle = models.ForeignKey(Salle, on_delete=models.CASCADE)
    creneau = models.ForeignKey(Creneau, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['salle', 'creneau'],
                name='unique_session_par_salle_et_creneau'
            )
        ]

    def __str__(self):
        return self.intitule
class Formateur(models.Model):
    id=models.BigAutoField(primary_key=True)
    nom = models.CharField(max_length=100)
    prenon = models.CharField(max_length=50)
    matricule = models.CharField(max_length=20)

    def __str__(self):
        return f" {self.nom}"