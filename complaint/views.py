from django.shortcuts import render
from complaint.models import Complaints
import datetime
from .serializers import android_serializer
from rest_framework.views import APIView,Response
# Create your views here.
def post_complaints(request):
    ss=request.session['uid']
    if request.method=="POST":
        c=Complaints()
        c.complaint=request.POST.get('comp')
        c.date=datetime.datetime.today()
        c.user_id=ss
        c.reply='pending'
        c.save()
    return render(request,'complaint/post_complaints.html')


def reply_complaint_admin(request,idd):
    if request.method=='POST':
        o=Complaints.objects.get(complaint_id=idd)
        o.reply=request.POST.get('policereply')
        o.save()
        return view_complaint(request)
    return render(request,'complaint/reply_complaint_admin.html')


def view_complaint(request):
    obj=Complaints.objects.all()
    context={
        'ccc':obj
    }
    return render(request,'complaint/view_complaint.html',context)

def view_reply(request):
    ss=request.session['uid']
    obj=Complaints.objects.filter(user_id=ss)
    context={
        'ccc':obj
    }
    return render(request,'complaint/view_reply.html',context)

def view_available_parking_user(request):
    obj=Complaints.objects.all()
    context={
        'av':obj
    }
    return render(request,'available_parking_areas/view_available_parking_user.html',context)


from django.http import HttpResponseRedirect
class Complaint(APIView):
    def post(self, request):
        obj=Complaints()
        obj.user_id = request.data['abc']
        obj.complaint = request.data['complaint']
        obj.reply='pending'
        obj.date=datetime.datetime.today()
        obj.save()
        return HttpResponseRedirect('vvv')

class view_cmp(APIView):
    def post(self,request):
        obj=Complaints.objects.filter(user_id=request.data['xxx'])
        ser=android_serializer(obj,many=True)
        return Response(ser.data)


