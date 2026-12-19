from django.db import models

# Create your models here.

class PoliceRegister(models.Model):
    police_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    location = models.CharField(max_length=45)
    station = models.CharField(max_length=100)
    rank = models.CharField(max_length=45)
    user_name = models.CharField(max_length=45)
    password = models.CharField(db_column='Password', max_length=45)  # Field name made lowercase.
    email = models.CharField(max_length=45)
    phone_num = models.CharField(max_length=12)
    status = models.CharField(max_length=45)
    badge_id = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'police_register'




