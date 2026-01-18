from django.db import models
from app.models import *


class projectmodel(models.Model):
      status=[
           ('pending','pending'),
           ('ongoing','ongoing'),
           ('completed','completed'),

]
      project_name=models.CharField(max_length=100,null=True)
      description=models.TextField(null=True)
      status=models.CharField(choices=status,max_length=200,null=True)
      deadline=models.DateField(null=True)
