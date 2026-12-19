from rest_framework.views import APIView,Response
from django.shortcuts import render
from user_register.models import UserRegistration
from login.models import Login
# Create your views here.
def user_registration(request):
    if request.method == "POST":
        obj=UserRegistration()
        obj.name=request.POST.get('name')
        obj.email_id=request.POST.get('email')
        obj.phone_num=request.POST.get('phone_num')
        obj.user_name=request.POST.get('User_name')
        obj.password=request.POST.get('password')
        obj.status='pending'
        obj.save()

        ob = Login()
        ob.username = obj.user_name
        ob.password = obj.password
        ob.type = 'user'
        ob.uid = obj.user_id
        ob.save()
    return render(request, 'user_register/user_registration.html')

def manage_user(request):
    obj=UserRegistration.objects.all()
    context={
        'us':obj
    }
    return render(request,'user_register/Manage_User.html',context)

def accept(request,idd):
    obj=UserRegistration.objects.get(user_id=idd)
    obj.status='accepted'
    obj.save()
    return manage_user(request)

def reject(request,idd):
    obj=UserRegistration.objects.get(user_id=idd)
    obj.status='rejected'
    obj.save()
    return manage_user(request)

def view_user(request):
    ss=request.session['uid']
    obj=UserRegistration.objects.filter(user_id=ss)
    context={
        'us':obj
    }
    return render(request,'user_register/view_User.html',context)
from django.http import HttpResponseRedirect
class user_register(APIView):
    def post(self, request):
        obj=UserRegistration()
        obj.user_name=request.data['user_name']
        obj.name=request.data['name']
        obj.phone_num=request.data['phone_num']
        obj.password=request.data['password']
        obj.email_id=request.data['email_id']
        obj.status='pending'
        obj.save()

        ob = Login()
        ob.username = obj.user_name
        ob.password = obj.password
        ob.type = 'user'
        ob.uid = obj.user_id
        ob.save()

        return HttpResponseRedirect('jkj')