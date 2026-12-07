from django.http import JsonResponse
from django.shortcuts import render,redirect
from bookApp import views
from .models import bookrecord,Bookmodel
from rest_framework import serializers
from rest_framework.generics import CreateAPIView,ListAPIView,UpdateAPIView,DestroyAPIView,RetrieveAPIView
from rest_framework import authentication,permissions
from bookApp.serializers import BookmodelSerializer,BookrecordSerializer
from rest_framework import response


# Create your views here.

class BookmodelSerializer(CreateAPIView,ListAPIView,UpdateAPIView,DestroyAPIView):
    serializer_class = BookmodelSerializer
    def get(self, request, *args, **kwargs):
        serializers=serializers.objects.all().values()
        return JsonResponse(list(serializers), safe=False)

    def post(self,request,*args,**kwargs):
        serializers=serializers.objects.get(id=1)
        return redirect(bookrecord)

    def put(self,request,*args,**kwargs):
        serializers=serializers.objects.get(id=1)
        if serializers.valid():
            serializers.save()
        else:
            return ValueError("book is not valid")
        return redirect(bookrecord)

    def delete(self,request,*args,**kwargs):
        serializers=serializers.objects.get(id=1)
        


    

    
