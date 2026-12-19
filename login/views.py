
from django.http import HttpResponseRedirect
from django.shortcuts import render
from login.models import Login
from police_register.models import PoliceRegister
from user_register.models import UserRegistration
#create your views here
from login.models import Login
def login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        obj=Login.objects.filter(username=username,password=password)
        tp=""
        for i in obj:
                tp=i.type
                uid=i.uid
                if tp=="admin":
                    request.session['uid']=uid
                    return HttpResponseRedirect('/temp/admin_homepage/')
                elif tp=="police":
                    try:
                        police=PoliceRegister.objects.get(police_id=uid)
                        if police.status=="accepted":
                            request.session['uid']=uid
                            return HttpResponseRedirect('/temp/police_homepage/')
                        else:
                            msg="your police account is not yet accepted"
                    except PoliceRegister.DoesNotExist:
                        msg="police account not found"
                    return render(request,'login/login.html',{'msg':msg})

                    # request.session['uid']=uid
                    # return HttpResponseRedirect('/temp/police_homepage/')
                elif tp == "user":
                    try:
                        user = UserRegistration.objects.get(user_id=uid)
                        if user.status == "accepted":
                            request.session['uid'] = uid
                            return HttpResponseRedirect('/temp/user_homepage/')
                        else:
                            msg = "your user account is not yet accepted"
                    except UserRegistration.DoesNotExist:
                        msg = "user account not found"
                    return render(request, 'login/login.html', {'msg': msg})
        else:
                objlist="username or password incorrect....please try again"
                context={
                    'msg':objlist,
                }
                return render(request,'login/login.html',context)
    return render(request,'login/index.html')
from django.http import HttpResponseRedirect

from rest_framework.views import APIView, Response
from .serializers import android_serializer
class login_app(APIView):

    def get(self, request):
        obj = Login.objects.all()
        ser = android_serializer(obj, many=True)
        return Response(ser.data)

    def post(self, request):
        username = request.data['username']
        password = request.data['password']

        obj = Login.objects.filter(username=username, password=password)
        ser = android_serializer(obj, many=True)
        return Response(ser.data)


