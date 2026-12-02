from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    # return HttpResponse("<H1> Hello sample view</H1>")
    return render(request,'index.html',{})

def products(request):
    return render(request,'products.html',{})

def profile(request):
    return render(request,'profile.html',{})

def services(request):
    #return HttpResponse("<H1> services availble</H1>")
    return render(request,'services.html',{})
def login(request):
    return render(request,'login.html',{})