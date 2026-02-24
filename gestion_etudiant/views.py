

from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import *
from .serializers import *
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.auth.models import User
from rest_framework.permissions import IsAdminUser,IsAuthenticatedOrReadOnly
from rest_framework_simplejwt.views import TokenObtainPairView

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminUser]

class SalleViewSet(viewsets.ModelViewSet):
    queryset = Salle.objects.all()
    serializer_class = SalleSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['non', ]
    permission_classes = [IsAuthenticatedOrReadOnly]

class CreneauViewSet(viewsets.ModelViewSet):
    queryset = Creneau.objects.all()
    serializer_class = CreneauSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['jour',]
    permission_classes = [IsAuthenticatedOrReadOnly]

class SessionViewSet(viewsets.ModelViewSet):  # Note: Capital S for Session
    queryset = Session.objects.all()
    serializer_class = SessionSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['intitule', 'Salle','creneau']
    permission_classes = [IsAuthenticatedOrReadOnly]

class FormateurViewSet(viewsets.ModelViewSet):
    queryset = Formateur.objects.all()
    serializer_class = FormateurSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['nom', 'prenon','matricule']
    permission_classes = [IsAdminUser]

# def ajouter_session(request):
#     salles = Salle.objects.all()
#     creneaux = Creneau.objects.all()

#     if request.method == "POST":
#         intitule = request.POST['intitule']
#         salle_id = request.POST['salle']
#         creneau_id = request.POST['creneau']

#         Session.objects.create(
#             intitule=intitule,
#             salle_id=salle_id,
#             creneau_id=creneau_id
#         )
#         return redirect('index')

#     return render(request, 'ajouter_session.html', {
#         'salles': salles,
#         'creneaux': creneaux
#     })
