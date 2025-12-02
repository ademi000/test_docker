from rest_framework.views import APIView
from rest_framework.response import Response
from .models import UserProfile, City, Property, Booking, Review
from .serializers import (UserProfileSerializer,
                          CityListSerializer,
                          CityDetailSerializer,
                          PropertyListSerializer,
                          PropertyDetailSerializer,
                          PropertyCreateSerializer,
                          BookingCreateSerializer,
                          ReviewCreateSerializer,

)

from rest_framework import viewsets,generics,status
from django_filters.rest_framework import DjangoFilterBackend
from .filters import PropertyFilter
from rest_framework.filters import SearchFilter, OrderingFilter
from .pagination import CheckGuestPagination, CheckOwnerPagination
from .permissions import CheckOwner, CheckGuest
from rest_framework.response import Response


class UserProfileViewSet(viewsets.ModelViewSet):
    def put(self, request, pk):
        queryset = UserProfile.objects.all()
        profile = UserProfile.objects.get(pk=pk)
        serializer = UserProfileSerializer(profile, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)


class UserAPIViewSet(generics.CreateAPIView):
    serializer_class = UserProfileSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class UserProfileListViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(username=self.request.user.username)



class CityListViewSet(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['city_name']


class CityDetailViewSet(generics.RetrieveAPIView):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializer


class PropertyListViewSet(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PropertyFilter
    search_fields = ['title', 'address', 'city__city_name']
    ordering_fields = ['price_per_night', 'created_date', 'bedrooms']
    pagination_class = CheckGuestPagination

class PropertyDetailViewSet(generics.RetrieveAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer


class PropertyCreateViewSet(generics.CreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyCreateSerializer
    permission_classes = [CheckOwner]

class BookingListViewSet(generics.ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingCreateSerializer
    permission_classes = [CheckOwner]

class BookingCreateViewSet(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingCreateSerializer
    permission_classes = [CheckGuest]

class BookingHostConfirmsViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingCreateSerializer
    permission_classes = [CheckOwner]

class ReviewCreateViewSet(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
