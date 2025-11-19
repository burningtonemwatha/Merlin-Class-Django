from django.shortcuts import render

from django.http import HttpResponse
from .models import Post

# Create your views here.
# Create viewsa as simple functions

def home(request): # Request is simply a paramenter that caters for the action to be handled : default is get
    # ORM methods to query my database model
    # Querying for the post records
    # Object Relational Mapper (OOP clasees as database tables, rows as objects, columns atributes)
    # ORM simply abstract sql commands as methods
    # objects.all() : selwscts all records froma specific table

    posts = Post.objects .all()

    # Render the html to showcase the posts or send a httpresponse

    return render(request, "home.html", {"posts" : posts})
