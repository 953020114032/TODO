from django.shortcuts import render
from .serializers import TaskSerializer
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from apps.user.models import AccountUser
from rest_framework.response import Response
# Create your views here.
class Taskview(APIView):
    permission_classes=[IsAuthenticated]
    def post(self,request):
        user=request.user
        try:
            account_user = AccountUser.objects.get(user=user)
        except AccountUser.DoesNotExist:
            return Response({"error": "AccountUser not found"}, status=404)
        serializer=TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=account_user)
            return Response({"message":"task add successfully"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)