

from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import *
from .serializers import *
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.auth.models import User
#from rest_framework.permissions import AllowAny
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework import status
import json
from rest_framework.views import APIView
from .serializers import InscriptionSerializer


class InscriptionView(APIView):
    """
    POST /api/inscription/
    Corps attendu : { "username": "...", "password": "..." }
    Le "password" correspond au "code" saisi dans le formulaire mobile.
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = InscriptionSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {
                    "message": "Inscription réussie !",
                    "user": {
                        "id":       user.id,
                        "username": user.username,
                    },
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ListeUsersView(APIView):
    """
    GET /api/users/
    Retourne la liste de tous les utilisateurs inscrits.
    Accessible aux administrateurs seulement.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Accès réservé aux administrateurs."},
                status=status.HTTP_403_FORBIDDEN,
            )
        users = User.objects.all().order_by("-date_joined")
        data = [
            {
                "id":           u.id,
                "username":     u.username,
                "date_joined":  u.date_joined.strftime("%d/%m/%Y %H:%M"),
                "is_active":    u.is_active,
                "is_staff":     u.is_staff,
            }
            for u in users
        ]
        return Response(data, status=status.HTTP_200_OK)

def register(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user = User.objects.create_user(
            username=data["username"],
            email=data["email"],
            password=data["password"]
        )
        return JsonResponse({"message": "ok"})

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [AllowAny]

class SalleViewSet(viewsets.ModelViewSet):
    queryset = Salle.objects.all()
    serializer_class = SalleSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['nom', ]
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
    permission_classes = [AllowAny]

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
