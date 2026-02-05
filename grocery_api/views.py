
from django.shortcuts import render
from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from grocery_api.serializers import UserSerializer,GrocerySerializers
from rest_framework import authentication,permissions,serializers
from grocery_api.models import Grocery
from django.contrib.auth.models import User
class SignUpView(CreateAPIView):

    serializer_class=UserSerializer

class GroceryCreateListView(CreateAPIView,ListAPIView):

    serializer_class = GrocerySerializers

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


    def get_queryset(self):
        return Grocery.objects.filter(owner=self.request.user)
    
class GroceryRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = GrocerySerializers

    def get_object(self):
        
        event_obj = Grocery.objects.get(id=self.kwargs.get("pk"))


        if event_obj.owner != self.request.user:
            raise serializers.ValidationError("You do not have permission to access this event.")

        return event_obj
    
