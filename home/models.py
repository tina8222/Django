from django.db import models

# Create your models here.
class Todo(models.Model):
    title = models.CharField()
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)