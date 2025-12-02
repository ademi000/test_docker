from rest_framework import serializers
from .models import UserProfile, City, Property, PropertyImage, Booking, Review
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = 'all'


class UserProfilePropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'avatar']

class UserProfileReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username']



class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name']


class CityPropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['image']


class PropertyListSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    city = CityPropertySerializer()
    owner = UserProfilePropertySerializer()

    class Meta:
        model = Property
        fields = ['id', 'images', 'title', 'description', 'price_per_night', 'city',
                  'property_type', 'rules', 'max_guests', 'owner', 'avg_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()


class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = 'all'


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = 'all'


class ReviewPropertySerializer(serializers.ModelSerializer):
    guest = UserProfileReviewSerializer(read_only=True)
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    class Meta:
        model = Review
        fields = ['id', 'guest', 'rating', 'comment', 'created_date']


class PropertyDetailSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    city = CityPropertySerializer()
    owner = UserProfilePropertySerializer()
    reviews = ReviewPropertySerializer(many=True, read_only=True)


    class Meta:
        model = Property
        fields = ['id', 'title', 'description', 'price_per_night', 'city',
                  'property_type', 'rules', 'max_guests', 'bedrooms', 'bathrooms',  'images', 'owner', 'reviews']


class PropertyCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = 'all'


class CityDetailSerializer(serializers.ModelSerializer):
    properties = PropertyListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['city_name', 'properties']