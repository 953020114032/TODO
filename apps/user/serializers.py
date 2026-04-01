from rest_framework import serializers
from .models import AccountUser,OTPVerify
from django.contrib.auth.models import User
import random
from django.core.mail import send_mail
from datetime import timedelta
from django.utils import timezone

class Userserializers(serializers.ModelSerializer):
    username=serializers.CharField()
    email=serializers.CharField()
    password=serializers.CharField(write_only=True)
    confirm_password=serializers.CharField(write_only=True)
    class Meta:
        model=AccountUser
        fields='__all__'
        read_only_fields=["user"]

    def validate(self, attrs):
        password = attrs.get("password")
        confirm_password = attrs.get("confirm_password")

        if password != confirm_password:
            raise serializers.ValidationError("Passwords do not match")
        
        if User.objects.filter(username=attrs['username']).exists():
            raise serializers.ValidationError("Username already exists")

        if User.objects.filter(email=attrs['email']).exists():
            raise serializers.ValidationError("Email already exists")
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        username = validated_data.get('username')
        email = validated_data.get('email')
        password = validated_data.get('password')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_active=False
        )

        AccountUser.objects.create(
            user=user
        )
        otp = str(random.randint(100000, 999999))

        # Save OTP
        OTPVerify.objects.create(user=user, otp=otp)

        send_mail(
            subject="Your OTP Code",
            message=f"Your OTP is {otp}",
            from_email=None,
            recipient_list=[email],
        )

        return user
    
class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField()

    def validate(self, attrs):
        email = attrs.get('email')
        otp = attrs.get('otp')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("User not found")

        otp_obj = OTPVerify.objects.filter(user=user).last()

        if not otp_obj:
            raise serializers.ValidationError("OTP not found")

        if timezone.now() > otp_obj.created_at + timedelta(minutes=3):
            raise serializers.ValidationError("OTP expired")
        
        if otp_obj.otp != otp:
            raise serializers.ValidationError("Invalid OTP")

        user.is_active = True
        user.save()

        account = AccountUser.objects.get(user=user)
        account.is_verified = True
        account.save()

        return attrs


class ResendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate(self, attrs):
        email = attrs.get('email')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("User not found")

        if user.is_active:
            raise serializers.ValidationError("User already verified")

        attrs['user'] = user
        return attrs

    def save(self, **kwargs):
        user = self.validated_data['user']

        OTPVerify.objects.filter(user=user).delete()

        otp = str(random.randint(100000, 999999))

        OTPVerify.objects.create(user=user, otp=otp)

        send_mail(
            subject="Resend OTP",
            message=f"Your new OTP is {otp}",
            from_email=None,
            recipient_list=[user.email],
        )

        return {"message": "OTP resent successfully"}
    
class LoginSerializer(serializers.Serializer):
    email=serializers.CharField()
    password=serializers.CharField()
