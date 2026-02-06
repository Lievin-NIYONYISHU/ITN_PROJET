from django.shortcuts import render, redirect
from .models import Salle, Creneau, Session

def index(request):
    sessions = Session.objects.all()
    return render(request, 'home.html', {'sessions': sessions})

def ajouter_session(request):
    salles = Salle.objects.all()
    creneaux = Creneau.objects.all()

    if request.method == "POST":
        intitule = request.POST['intitule']
        salle_id = request.POST['salle']
        creneau_id = request.POST['creneau']

        Session.objects.create(
            intitule=intitule,
            salle_id=salle_id,
            creneau_id=creneau_id
        )
        return redirect('index')

    return render(request, 'ajouter_session.html', {
        'salles': salles,
        'creneaux': creneaux
    })
