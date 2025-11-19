from django.contrib import admin
# import modesl to be registered for this app

from .models import Post
# Register your models here.
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "body") # Display options on the interface for the saved dataset
    search_fields = ("title",) # Defines a search field term for our admins in terms listings
admin.site.register(Post)
