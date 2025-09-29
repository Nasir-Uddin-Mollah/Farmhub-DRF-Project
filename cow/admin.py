from django.contrib import admin
from .models import Cow, Activity, MilkRecord
# Register your models here.


@admin.register(Cow)
class CowAdmin(admin.ModelAdmin):
    list_display = ('id', 'tag', 'farm', 'owner')
    search_fields = ('tag',)
    list_filter = ('farm',)


class ActivityAdmin(admin.ModelAdmin):
    list_display = ('id', 'cow', 'type', 'date', 'performed_by')
    list_filter = ('type', 'date', 'cow__farm')
    search_fields = ('cow__tag', 'notes')


admin.site.register(Activity, ActivityAdmin)


@admin.register(MilkRecord)
class MilkRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'farm', 'cow', 'date', 'yield_liters')
    list_filter = ('date', 'farm')
    search_fields = ('cow__tag',)
