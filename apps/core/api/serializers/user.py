import logging
from django.conf import settings
from rest_framework import serializers
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from apps.core.models import User
from shared.enums import EmailTemplate
from apps.notifications.services.email_service import EmailNotificationService

logger = logging.getLogger(__name__)


class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "email",
            "password",
            "first_name",
            "last_name",
            "username",
            "contact_number",
        ]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserLoginSerializer(TokenObtainPairSerializer):
    username_field = "email"

    def validate(self, attrs):
        data = super().validate(attrs)

        if not self.user.is_active:
            raise serializers.ValidationError("User account is inactive.")

        if self.user.is_staff:
            raise serializers.ValidationError("Admins must use the admin login endpoint.")

        data.update(
            {
                "user": {
                    "email": self.user.email,
                    "username": self.user.username,
                    "is_staff": self.user.is_staff,
                }
            }
        )
        return data


class AdminLoginSerializer(TokenObtainPairSerializer):
    username_field = "email"

    def validate(self, attrs):
        data = super().validate(attrs)

        if not self.user.is_staff:
            raise serializers.ValidationError("Not authorized as admin.")

        data.update(
            {
                "admin": {
                    "email": self.user.email,
                    "username": self.user.username,
                    "is_staff": self.user.is_staff,
                }
            }
        )
        return data


class UserReadOnlySerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "username",
            "first_name",
            "last_name",
            "contact_number",
            "is_staff",
        ]
        read_only_fields = fields


class ForgotPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, value):
        if not User.objects.filter(email=value).exists():
            raise serializers.ValidationError("User with this email does not exist.")
        return value

    def save(self, request):
        email = self.validated_data["email"]
        user = User.objects.get(email=email)

        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)

        EmailNotificationService.send_email(
            template_name=EmailTemplate.PASSWORD_RESET,
            recipient_emails=[user.email],
            context_data={
                "user": user.get_full_name() or user.get_username(),
                "uid": uid,
                "token": token,
                "FRONTEND_URL": settings.FRONTEND_URL,
            },
        )


class PasswordResetTokenValidationSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()

    def validate(self, attrs):
        uidb64 = attrs.get("uid")
        token = attrs.get("token")

        if not uidb64 or not token:
            raise serializers.ValidationError("UID and token are required.")

        try:
            uid = urlsafe_base64_decode(uidb64).decode()
            user = User.objects.get(pk=uid)
        except (User.DoesNotExist, ValueError, TypeError, OverflowError):
            raise serializers.ValidationError("Invalid user ID.")

        if not default_token_generator.check_token(user, token):
            raise serializers.ValidationError("Invalid or expired token.")
        return {"uid": uidb64, "token": token}


class ResetPasswordConfirmSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if attrs["new_password"] != attrs["confirm_password"]:
            raise serializers.ValidationError("Passwords do not match.")
        return attrs

    def save(self):
        try:
            uid = urlsafe_base64_decode(self.validated_data["uid"]).decode()
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            raise serializers.ValidationError("Invalid user.")

        token = self.validated_data["token"]
        if not default_token_generator.check_token(user, token):
            raise serializers.ValidationError("Invalid or expired token.")

        user.set_password(self.validated_data["new_password"])
        user.save()
