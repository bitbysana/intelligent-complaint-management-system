import logging
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.permissions import AllowAny, IsAuthenticated

from ...models import User
from ..schema.user import user_create_schema
from config.utils.response import JSendResponse, JSendResponseMixin
from ..serializers import (
    UserLoginSerializer,
    AdminLoginSerializer,
    UserCreateSerializer,
    UserReadOnlySerializer,
    ForgotPasswordSerializer,
    ResetPasswordConfirmSerializer,
    PasswordResetTokenValidationSerializer,
)

logger = logging.getLogger(__name__)


@user_create_schema
class UserCreateView(CreateAPIView, JSendResponseMixin):
    queryset = User.objects.all()
    serializer_class = UserCreateSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        headers = self.get_success_headers(serializer.data)

        return JSendResponse.success(
            data=serializer.data, status_code=status.HTTP_201_CREATED, headers=headers
        )


class UserLoginView(TokenObtainPairView):
    serializer_class = UserLoginSerializer


class AdminLoginView(TokenObtainPairView):
    serializer_class = AdminLoginSerializer


class CurrentUserView(APIView):
    serializer_class = UserReadOnlySerializer
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserReadOnlySerializer(request.user)
        return Response(serializer.data)


class ForgotPasswordView(APIView):
    serializer_class = ForgotPasswordSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(request=request)
        return Response({"detail": "Password reset email sent."})


class PasswordResetTokenValidationView(APIView):
    serializer_class = PasswordResetTokenValidationSerializer
    permission_classes = [AllowAny]

    def get(self, request):
        serializer = PasswordResetTokenValidationSerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)
        return Response(
            {"detail": "Token is valid.", **serializer.validated_data},
            status=status.HTTP_200_OK,
        )


class ResetPasswordConfirmView(APIView):
    serializer_class = ResetPasswordConfirmSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ResetPasswordConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail": "Password has been reset."})
