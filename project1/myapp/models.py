from django.db import models
class userdata(models.Model):
    name=models.CharField(max_length=34)
    age=models.IntegerField()
    city=models.CharField(max_length=50)
