from django.db import models
from user_register.models import UserRegistration
# Create your models here.

class Complaints(models.Model):
    complaint_id = models.AutoField(db_column='Complaint_id', primary_key=True)  # Field name made lowercase.
    complaint = models.CharField(max_length=500)
    reply = models.CharField(max_length=500)
    # user_id = models.IntegerField()
    user=models.ForeignKey(UserRegistration,on_delete=models.CASCADE)
    date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'complaints'



