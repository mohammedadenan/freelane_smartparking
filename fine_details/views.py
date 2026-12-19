from rest_framework.views import APIView,Response
from django.shortcuts import render
from fine_details.models import FineDetails
from user_register.models import UserRegistration
from .serializers import android_serializer
# Create your views here.
def post_fine(request):
    obj=UserRegistration.objects.all()
    context={
        'us':obj
    }
    if request.method == "POST":
        obj=FineDetails()
        obj.fine_reason=request.POST.get('r')
        obj.fine_amount=request.POST.get('a')
        obj.fine_date=request.POST.get('d')
        obj.user_id=request.POST.get('u')
        obj.save()
    return render(request,'fine_details/post_fine.html',context)


def view_fine(request):
    ss=request.session['uid']
    obj=FineDetails.objects.filter(user_id=ss)
    context={
        'mmm':obj
    }
    return render(request,'fine_details/view_fine.html',context)
class view_fd(APIView):
    def post(self,request):
        obj=FineDetails.objects.filter(user_id=request.data['sss'])
        ser=android_serializer(obj,many=True)
        return Response(ser.data)