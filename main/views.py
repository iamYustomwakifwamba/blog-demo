from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import generics
from .serializers import PostClassSerializer, PostListSerializer
from .models import PostClass, PostList


# Create your views here.

def home_view(response):
	return HttpResponse("hello world")


def login_api_view(response):
	return HttpResponse("<h1>login page here </h1>")

class CreatePostClass(generics.ListCreateAPIView):
	queryset = PostList.objects.all()
	serializer_class = PostClassSerializer


class CreatePostList(generics.ListCreateAPIView):
	queryset = PostList.objects.all()
	serializer_class = PostListSerializer
