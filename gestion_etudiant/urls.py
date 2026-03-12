from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register(r'salles', SalleViewSet)
router.register(r'creneaux', CreneauViewSet)
router.register(r'sessions', SessionViewSet)
router.register(r'formateurs', FormateurViewSet)

urlpatterns = [
    path('gestion_etudiant/', include(router.urls)),
    path('gestion_etudiant/auth/', include('rest_framework.urls')), 
    path('gestion_etudiant/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('gestion_etudiant/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('gestion_etudiant/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path("api/register/", register),
    # path('ajouter/', views.ajouter_session, name='ajouter_session'),  # Commenté pour l'instant
]