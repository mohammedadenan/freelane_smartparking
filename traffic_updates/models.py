from django.db import models

# Create your models here.

class TrafficUpdates(models.Model):
    update_id = models.AutoField(primary_key=True)
    latitude = models.CharField(max_length=20, blank=True, null=True)
    longitude = models.CharField(max_length=20, blank=True, null=True)
    description = models.CharField(max_length=500)

    class Meta:
        managed = False
        db_table = 'traffic_updates'



