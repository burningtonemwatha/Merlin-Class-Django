from django.db import models

# Create your models here.

# POSTS MODEL
# 1. Create a model always use the singular notation : post
# 2. Inherit from models package the .Model Class : this will define your class as a db schema
# 3. Observe OOP rules
# 4. Run the migration commands


class Post(models.Model):
    # Define the attributes : this will be related to the columns
    title = models.CharField(max_length = 100)
    body = models.TextField()


    # Special class function that translates objects created from this blueprint as a string
    def __str__(self):
        return f"{self.title} : {self.body}"