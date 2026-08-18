from .views import RegisterView ,LoginView,BusDetailView,BookingView,Buslistcreate,UserBookingView
from django.urls import path

urlpatterns = [
    path('buses/',Buslistcreate.as_view()),
    path('buses/<int:pk>/',BusDetailView.as_view()),
    path('register/',RegisterView.as_view()),
    path('login/',LoginView.as_view()),
    path('user/<int:user_id>/bookings/',UserBookingView.as_view()),
    path('booking/',BookingView.as_view())
]