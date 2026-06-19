from django.shortcuts import render
from rest_framework.response import Response
from .models import students
from .serializers import studentserial
from rest_framework.views import APIView


class create_view(APIView):
    def post(self,request):
        serializer=studentserial(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    def get(self, request):
        student=students.objects.all()
        serializer=studentserial(student , many=True)
        return Response(serializer.data)
    
class update_view(APIView):

    def get(self, request , pk):
        student=students.objects.get(id=pk)
        serializer=studentserial(student)
        return Response(serializer.data)

    def put(self,request, pk):
        student = students.objects.get(id=pk)
        serializer=studentserial(student , data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    def patch(self, request , pk):
        student= students.objects.get(id=pk)
        serializer= studentserial(student, data=request.data , partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors)
    
    
    def delete(self , request , pk):
        student = students.objects.get(id=pk)
        student.delete()
        return Response({'message':'Deleted !'})
        



