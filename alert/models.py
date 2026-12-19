from django.db import models

# Create your models here.
class AlertDb(models.Model):
    vehicle_no = models.AutoField(primary_key=True)
    date = models.DateField()
    place = models.CharField(max_length=45)
    si_no = models.CharField(max_length=45)
    user_id = models.CharField(max_length=45)
    time = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'alert_db'

