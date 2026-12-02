from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def transport(request):
    #return HttpResponse("welcome to transport area")
    return render(request,'transport.html',{})


