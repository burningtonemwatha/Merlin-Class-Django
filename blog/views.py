from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.
# Create viewsa as simple functions

def home(request): # Request is simply a paramenter that caters for the action to be handled : default is get
    return HttpResponse("Hello, django Developer!!")

