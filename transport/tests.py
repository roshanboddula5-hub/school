from django.test import TestCase
from django.http import HttpResponse

# Create your views here.
def Transport(request):
    return HttpResponse("<H1> Hello Transport sample view</H1>")


