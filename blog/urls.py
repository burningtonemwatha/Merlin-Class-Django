from django.urls import path
from . import views

# register our view actions as routes
urlpatterns = [
    path("", views.home, name="home"),
    # Add more routes
]

# We register the apps route to the main project routes

# http://127.0.0.1:8000/ : base url
# The base url has a default route : blank route : root route : ""
