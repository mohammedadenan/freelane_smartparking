from rest_framework.views import  APIView,Response
from django.shortcuts import render
from traffic_updates.models import TrafficUpdates
from .seriaizers import android_serializer
# Create your views here.
def post_traffic_updates(request):
    if request.method == "POST":
      obj=TrafficUpdates()
      obj.longitude=request.POST.get('longitude')
      obj.latitude=request.POST.get('latitude')
      obj.description=request.POST.get('description')
      obj.save()
    return render(request,'traffic _update/traffic_updates.html')


def view_traffic_updates(request):
    obj=TrafficUpdates.objects.all()
    context={
        'rrr':obj
    }
    return render(request,'traffic _update/view_traffic_updates.html',context)
class view_tp(APIView):
    def get(self,request):
        obj=TrafficUpdates.objects.all()
        ser=android_serializer(obj,many=True)
        return Response(ser.data)
