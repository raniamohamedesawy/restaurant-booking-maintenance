from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_booking, name='create_booking'),
    path('update/<int:pk>/', views.update_booking, name='update_booking'),
    path('cancel/<int:pk>/', views.cancel_booking, name='cancel_booking'),
    path('list/', views.booking_list, name='booking_list'),
    path('waiting-list/join/', views.join_waiting_list, name='join_waiting_list'),
    path('waiting-list/leave/<int:pk>/', views.leave_waiting_list, name='leave_waiting_list'),
    path('waiting-list/accept/<int:pk>/', views.accept_waiting_offer, name='accept_waiting_offer'),
    path('waiting-list/', views.waiting_list_view, name='waiting_list'),
]
