from django.shortcuts import render
from .models import AlertDb
def alert_db (request):
    ss=request.session['uid']
    obj=AlertDb.objects.filter(user_id=ss)
    context={
        'ee':obj
    }
    return render(request,'alert/alert.html',context)

def alert_user (request):
    obj=AlertDb.objects.all()
    context={
        'dd':obj
    }
    return render(request,'alert/alert_police.html',context)


