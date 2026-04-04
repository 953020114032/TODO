from django.shortcuts import render,get_object_or_404
from .serializers import TaskSerializer
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from apps.user.models import AccountUser
from rest_framework.response import Response
from .models import Task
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

    def get(self,request,id=None):
        user=request.user
        try:
            account_user = AccountUser.objects.get(user=user,is_verified=True)
        except AccountUser.DoesNotExist:
            return Response({"error": "User not found"}, status=404)
        if id:
            task=Task.objects.get(id=id,user=account_user)
            serializer=TaskSerializer(task)
            return Response(serializer.data,status=status.HTTP_200_OK)
        task=Task.objects.filter(user=account_user)
        serializer=TaskSerializer(task,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def patch(self, request, id=None):
        user = request.user

        try:
            account_user = AccountUser.objects.get(user=user, is_verified=True)
        except AccountUser.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_400_BAD_REQUEST)

        # ✅ safer query
        task = get_object_or_404(Task, id=id, user=account_user)

        serializer = TaskSerializer(task, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "task updated successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StatusUpdated(APIView):
    permission_classes=[IsAuthenticated]
    def patch(self,request):
        user=request.user
        try:
            account_user = AccountUser.objects.get(user=user,is_verified=True)
        except AccountUser.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_400_BAD_REQUEST)
        ids=request.data.get('ids',[])
        if not ids or not isinstance(ids, list):
            return Response({"error": "ids must be a non-empty list"}, status=400)
        
        queryset = Task.objects.filter(
            id__in=ids,
            user=account_user,
            status='pending'
        )

        updated_count = queryset.update(status='completed')

        if updated_count == 0:
            return Response({"message": "No tasks updated"}, status=status.HTTP_400_BAD_REQUEST)

        return Response({
            "message": "Tasks completed successfully",
            "updated_count": updated_count
        }, status=status.HTTP_200_OK)
    
class TaskDeleteApi(APIView):
    permission_classes=[IsAuthenticated]
    def delete(self,request):
        user=request.user
        try:
            account_user = AccountUser.objects.get(user=user,is_verified=True)
        except AccountUser.DoesNotExist:
            return Response({"error": "User not found"}, status=status.HTTP_400_BAD_REQUEST)
        ids=request.data.get('ids',[])
        if not ids or not isinstance(ids, list):
            return Response({"error": "ids must be a non-empty list"}, status=400)
        
        queryset = Task.objects.filter(
            id__in=ids,
            user=account_user
        )
        delete_count,_=queryset.delete()
        if delete_count==0:
            return Response({"message":"no task deleted"},status=status.HTTP_400_BAD_REQUEST)
        return Response({
            "message": "Tasks deleted successfully",
            "updated_count": delete_count
        }, status=status.HTTP_200_OK)