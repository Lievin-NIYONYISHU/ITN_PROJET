from rest_framework import serializers
from .models import *
from django.contrib.auth.models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        data['user_id'] = self.user.id
        data['username'] = self.user.username
        data['is_staff'] = self.user.is_staff
        return data
    
class InscriptionSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=4,
        error_messages={
            "min_length": "Le code doit contenir au moins 4 caractères.",
            "blank": "Le code ne peut pas être vide.",    
        }
    )
    class Meta:
        model = User
        fields = ["username", "password"]
        extra_kwargs = {
            "username": {
                "error_messages": {
                    "blank":    "Le nom d'utilisateur est requis.",
                    "unique":   "Ce nom d'utilisateur est déjà pris.",
                    "max_length": "Nom d'utilisateur trop long (max 150 caractères).",
                }
            }
        }


    def validate_username(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Minimum 3 caractères.")
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("Ce nom d'utilisateur est déjà pris.")
        return value

    def create(self, validated_data):
        # create_user() hashe automatiquement le mot de passe (code)
        user = User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
        )
        # Profile créé automatiquement par le signal dans models.py
        return user       

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_staff']

        

class SalleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salle
        fields = '__all__'  

class CreneauSerializer(serializers.ModelSerializer):  
    class Meta:
        model = Creneau
        fields = '__all__' 

class SessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Session
        fields = '__all__'  

class FormateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Formateur
        fields = '__all__' 