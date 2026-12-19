from django.shortcuts import render
from police_register.models import PoliceRegister
from login.models import Login
# Create your views here.
def police_registration(request):
    if request.method == "POST":
        obj=PoliceRegister()
        obj.name=request.POST.get('polname')
        obj.email=request.POST.get('email')
        obj.password=request.POST.get('password')
        obj.badge_id=request.POST.get('bid')
        obj.location=request.POST.get('loc')
        obj.user_name=request.POST.get('Police')
        obj.station=request.POST.get('Station')
        obj.rank=request.POST.get('rank')
        obj.phone_num=request.POST.get('phone')
        obj.status='pending'
        obj.save()

        ob=Login()
        ob.username=obj.user_name
        ob.password=obj.password
        ob.type='police'
        ob.uid=obj.police_id
        ob.save()
    return render(request,'police_register/police_registration.html')

def view_police(request):
    obj=PoliceRegister.objects.all()
    context={
        'po':obj
    }
    return render(request,'police_register/manage_police.html',context)

def accept(request,idd):
    obj=PoliceRegister.objects.get(badge_id=idd)
    obj.status='accepted'
    obj.save()
    return view_police(request)

def reject(request,idd):
    obj=PoliceRegister.objects.get(badge_id=idd)
    obj.status='rejected'
    obj.save()
    return view_police(request)

def view_user(request):
    ss=request.session['uid']
    obj=PoliceRegister.objects.filter(police_id=ss)
    context={
        'us':obj
    }
    return render(request,'police_register/view_police.html',context)
