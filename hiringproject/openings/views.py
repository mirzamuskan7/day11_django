from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def helloworld(request):
    return HttpResponse("this is openings page")

def blank(request):
    return HttpResponse("bkank page")
