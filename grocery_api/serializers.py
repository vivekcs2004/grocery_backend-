from rest_framework import serializers
from grocery_api.models import Grocery
from django.contrib.auth.models import User

class GrocerySerializers(serializers.ModelSerializer):

    class Meta:
        model = Grocery

        fields = "__all__"

        read_only_fields = ['id','created_date','updated_date','owner']

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ["id","username","email","password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)