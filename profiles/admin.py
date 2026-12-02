from django.contrib import admin
from .models import Profiles

class profilesAdmin(admin.ModelAdmin):
    list_display = ('id', 'st_name', 'st_code')

admin.site.register(Profiles, profilesAdmin)


