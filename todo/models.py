from django.db import models
from django.contrib.auth.models import User




class TODOO(models.Model):
    srno=models.AutoField(auto_created=True,primary_key=True)
    title= models.CharField(max_length=25)
    date = models.DateTimeField(auto_now_add=True)
    task_time = models.DateTimeField(null=True, blank=True)  
    status = models.BooleanField(default=False,blank=True,)
    user = models.ForeignKey( User, on_delete=models.CASCADE)
