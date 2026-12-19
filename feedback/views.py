from rest_framework.views import  APIView,Response
from django.shortcuts import render
import datetime
# Create your views here.
from feedback.models import Feedback
def post_feedback(request):
    ss=request.session['uid']
    if request.method=="POST":
        f=Feedback()
        f.feedback=request.POST.get('Feedback')
        f.date=datetime.datetime.today()
        f.user_id=ss
        f.save()
    return render(request,'feedback/post_feedback.html')


def view_feedback (request):
    obj=Feedback.objects.all()
    context={
        'fff':obj
    }
    return render(request,'feedback/view_feedback.html',context)
from django.http import HttpResponseRedirect
class feedback(APIView):
    def post(self, request):
        obj=Feedback()
        obj.feedback=request.data['feedback']
        obj.user_id=request.data['xxx']
        obj.date=datetime.datetime.today()
        obj.save()
        return HttpResponseRedirect('jjk')




