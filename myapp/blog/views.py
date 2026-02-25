from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    return HttpResponse("hello vick...youre in blog page")

def detail(request):
    return HttpResponse("detail page")
