from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SalleViewSet,
    CreneauViewSet,
    SessionViewSet,
    FormateurViewSet,
    MyTokenObtainPairView,
    InscriptionView,
    ListeUsersView,
    register,
)
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()
router.register(r'salles', SalleViewSet)
router.register(r'creneaux', CreneauViewSet)
router.register(r'sessions', SessionViewSet)
router.register(r'formateurs', FormateurViewSet)

urlpatterns = [
    # Router endpoints (salles, creneaux, sessions, formateurs)
    path('', include(router.urls)),

    # DRF session-based auth (login/logout via browsable API)
    path('auth/', include('rest_framework.urls')),

    # JWT token endpoints
    path('token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # User management
    path('inscription/', InscriptionView.as_view(), name='inscription'),
    path('users/', ListeUsersView.as_view(), name='liste_users'),
    path('register/', register, name='register'),
]