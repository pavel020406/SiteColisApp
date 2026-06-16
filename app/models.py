from django.db import models
import random
from django.utils import timezone
class Parcel(models.Model):
    tracking_number = models.CharField(max_length=11, unique=True)
    adress_dep = models.CharField(max_length=100)
    adress_arrv = models.CharField(max_length=100)
    weigh = models.IntegerField()
    statut = models.IntegerField(default=0)
    date= models.DateTimeField(default=timezone.now)
    
    
    def save(self, *args, **kwargs):
        if not self.tracking_number:
            self.tracking_number = 'FR' + str(random.randint(111, 999)) 
        super().save(*args, **kwargs)  

    def __str__(self):
        return f"Colis N°{self.id} - {self.weigh}kg"