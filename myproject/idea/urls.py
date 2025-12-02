from .views import *
from django.urls import path, include
from rest_framework import routers


router = routers.SimpleRouter()
# router.register('booking_host', BookingStatusHostViewSet)
router.register('users', UserProfileViewSet, basename='users')



urlpatterns = [
    path('',include(router.urls)),
    path('property/', PropertyListViewSet.as_view(), name='property_list'),
    path('property/<int:pk>/',PropertyDetailViewSet.as_view(), name='property_detail'),
    path('city/', CityListViewSet.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailViewSet.as_view(), name='city_detail'),
    path('booking_create/', BookingCreateViewSet.as_view(), name='create_booking'),


]