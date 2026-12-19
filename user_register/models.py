from django.db import models

# Create your models here.


class UserRegistration(models.Model):
    user_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    user_name = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    phone_num = models.CharField(max_length=45)
    email_id = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'user_registration'

