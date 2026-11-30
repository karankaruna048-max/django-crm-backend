from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

User = get_user_model()

class RegisterSerializer(serializers.Serializer):

    username = serializers.CharField(max_length = 100)

    email = serializers.EmailField()

    first_name = serializers.CharField()

    last_name = serializers.CharField()

    password = serializers.CharField(
        write_only = True,
        allow_blank = False
    )
    password2 = serializers.CharField(
        write_only = True,
        allow_blank = False
    )

    def validate_username(self,value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "username already exist"
            )
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "email already exist"
            )
        return value
    def validate(self,data):
        if data["password"] != data["password2"]:
            raise serializers.ValidationError(
                "password mismatch"
            )
        validate_password(data["password"])
        return data

    def create(self,validated_data):
        validated_data.pop("password2")
        password = validated_data.pop("password")
        user = User.objects.create_user(
            password=password,
            **validated_data
        )
        return user