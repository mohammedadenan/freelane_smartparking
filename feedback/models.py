from django.db import models
from user_register.models import UserRegistration
# Create your models here.
class Feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    feedback = models.CharField(max_length=500)
    # user_id = models.IntegerField()
    user=models.ForeignKey(UserRegistration,on_delete=models.CASCADE)
    date = models.DateField()

    class Meta:
        managed = False
        db_table = 'feedback'
