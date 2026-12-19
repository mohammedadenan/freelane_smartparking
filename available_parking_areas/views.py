from django.shortcuts import render
from available_parking_areas.models import AvailableParkingAreas
from .serializers import android_serializer
from rest_framework.views import APIView,Response
# Create your views here.
def post_available(request):
    ss=request.session['uid']
    if request.method == "POST":
        obj=AvailableParkingAreas()
        obj.area=request.POST.get('area')
        obj.availibility=request.POST.get('Availablity')
        obj.latitude=request.POST.get('latitude')
        obj.longitude=request.POST.get('Longitude')
        obj.police_id=ss
        obj.save()
    return render(request,'available_parking_areas/post_available.html')


def view_available_parking(request):
    obj=AvailableParkingAreas.objects.all()
    context={
        'kkk':obj
    }
    return render(request,'available_parking_areas/view_available_parking.html',context)


def view_available_parking_user(request):
    obj=AvailableParkingAreas.objects.all()
    context={
        'av':obj
    }
    return render(request,'available_parking_areas/view_available_parking_user.html',context)
class view_apa(APIView):
    def get(self,request):
        obj=AvailableParkingAreas.objects.all()
        ser=android_serializer(obj,many=True)
        return Response(ser.data)