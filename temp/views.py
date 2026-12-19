from django.shortcuts import render

# Create your views here.
def admin_homepage(request):
    return render(request,'temp/admin.html')


def home(request):
    return render(request,'temp/home.html')


def police_homepage(request):
    return render(request,'temp/police_homepage.html')

def user_homepage(request):
    return render(request,'temp/user_homepage.html')
