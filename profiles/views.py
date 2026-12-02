from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.
def profile(request):
    #return HttpResponse("<H1> Hello profile sample view</H1>")
    return render(request, 'profile.html',{})

