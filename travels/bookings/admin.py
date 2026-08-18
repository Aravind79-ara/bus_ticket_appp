from django.contrib import admin
from .models import Bus ,Seats
# Register your models here.

class Busadmin(admin.ModelAdmin):
  list_display=('bus_name','number')
  
class SeatsAdmin(admin.ModelAdmin):
    list_display = ('id', 'bus', 'seat_number', 'is_booked')
    list_filter = ('bus', 'is_booked')
  
admin.site.register(Bus,Busadmin)
admin.site.register(Seats,SeatsAdmin)

