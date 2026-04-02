from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, CustomTokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from django.utils import timezone
from datetime import timedelta
from .models import User

@api_view(['POST'])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered successfully"})
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

    def post(self, request, *args, **kwargs):
        username = request.data.get('username')

        # Check if user exists FIRST
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return Response(
                {"error": "No account found with this username."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Check if account is locked
        if user.is_locked():
            remaining = (user.locked_until - timezone.now()).seconds // 60
            return Response(
                {"error": f"Account locked. Try again in {remaining} minutes."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Attempt login
        response = super().post(request, *args, **kwargs)

        if response.status_code == 200:
            # Success — reset failed attempts and save session token
            user.failed_login_attempts = 0
            user.locked_until = None
            user.active_session_token = response.data.get('access')
            user.save()

        else:
            # Failed — increment counter
            user.failed_login_attempts += 1

            if user.failed_login_attempts >= 5:
                user.locked_until = timezone.now() + timedelta(minutes=15)
                user.failed_login_attempts = 0
                user.save()
                return Response(
                    {"error": "Too many failed attempts. Account locked for 15 minutes."},
                    status=status.HTTP_403_FORBIDDEN
                )

            user.save()
            remaining = 5 - user.failed_login_attempts
            return Response(
                {"error": f"Wrong password. {remaining} attempts remaining before lockout."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        return response


@api_view(['POST'])
def logout_user(request):
    try:
        refresh_token = request.data.get('refresh')
        token = RefreshToken(refresh_token)
        token.blacklist()

        if request.user.is_authenticated:
            request.user.active_session_token = None
            request.user.save()

        return Response({"message": "Logged out successfully"})
    except Exception:
        return Response({"error": "Invalid token"}, status=400)