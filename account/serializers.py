from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import Users 

class RegisterSerializer(serializers.ModelSerializer):
    password= serializers.CharField(write_only= True)

    class Meta:
        model= Users
        fields= ['username', 'email', 'password']

    def create(self, validated_data):
        username= validated_data.get('username')
        email= validated_data.get('email')
        password= validated_data.get('password')

        user= Users.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return user
    
class LoginSerializer(serializers.Serializer):
    email= serializers.CharField()
    password= serializers.CharField(write_only= True)

    def validate(self, data):
        email= data.get('email')
        password= data.get('password')

        user= authenticate(email=email, password=password)

        if user is None:
            raise serializers.ValidationError("Email or password not correct")

        data['user']= user
        return data
    

class VerifiedEmailSerializer(serializers.Serializer):
    email= serializers.EmailField(required= True)
    otp= serializers.CharField(required=True, max_length= 6)

