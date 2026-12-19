from django.db import models
from police_register.models import PoliceRegister
# Create your models here.
class AvailableParkingAreas(models.Model):
    parking_id = models.AutoField(primary_key=True)
    area = models.CharField(max_length=45)
    availibility = models.CharField(max_length=4500)
    # police_id = models.IntegerField()
    police=models.ForeignKey(PoliceRegister,on_delete=models.CASCADE)
    latitude = models.IntegerField()
    longitude = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'available_parking_areas'

