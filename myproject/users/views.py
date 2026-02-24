from django.shortcuts import render
from .models import CustomUser
from .serializers import UserSerializer, RegisterSerializer
from rest_framework import viewsets ,generics
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny


User = get_user_model()

class UserViewSet(viewsets.ModelViewSet):
    queryset=CustomUser.objects.all()
    serializer_class =UserSerializer
    permission_classes =[IsAuthenticated]

class RegisterView(generics.CreateAPIView):
    permission_classes =[AllowAny]
    queryset= User.objects.all()
    serializer_class = RegisterSerializer


class LoginView(APIView):
    permission_classes =[AllowAny   ]
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user= authenticate(username=username, password=password)

        if user:
            token,created = Token.objects.get_or_create(user=user)
            return Response({"token": token.key})
        return Response({"error": "Invliad cred"}, status=400)