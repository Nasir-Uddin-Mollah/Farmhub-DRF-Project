from django.contrib import admin
from .models import Farm
# Register your models here.


class FarmAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'agent')
    search_fields = ('name', 'location')
    list_filter = ('agent',)

admin.site.register(Farm, FarmAdmin)