from django.db import models
from user_register.models import UserRegistration
class FineDetails(models.Model):
    fine_id = models.AutoField(primary_key=True)
    fine_amount = models.IntegerField()
    fine_date = models.DateField()
    fine_reason = models.CharField(max_length=200)
    # user_id = models.IntegerField()
    user=models.ForeignKey(UserRegistration,on_delete=models.CASCADE)

    class Meta:
        managed = False
        db_table = 'fine_details'

