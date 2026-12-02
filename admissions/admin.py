
from django.contrib import admin
from .models import Admission

class AdmissionAdmin(admin.ModelAdmin):
    list_display = ('student', 'f_name', 'age', 'dob', 'email','st_class','mobile_number')

admin.site.register(Admission, AdmissionAdmin)
