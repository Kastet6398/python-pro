import jwt
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate
from datetime import datetime, timezone, timedelta
from django.conf import settings

User = get_user_model()


class LibJWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return None

        if not auth_header.startswith("Bearer "):
            raise AuthenticationFailed(
                'Invalid Auth header format. Expected "Bearer <token>"'
            )

        token = auth_header.split(" ")[1]

        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
            exp = payload.get("exp")

            if exp and datetime.now(timezone.utc).timestamp() > exp:
                raise AuthenticationFailed("Token has expired!")

            user_id = payload.get("user_id")

            if not user_id:
                raise AuthenticationFailed("Invalid token: no user found")

            try:
                user = User.objects.get(id=user_id)
            except User.DoesNotExist:
                raise AuthenticationFailed("User not found")

            return (user, token)

        except jwt.DecodeError:
            raise AuthenticationFailed("Invalid token")
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Token expired")
        except jwt.InvalidTokenError:
            raise AuthenticationFailed("Invalid token signature")

    def authenticate_header(self, request):
        return 'Bearer realm="api"'


class ObtainJWT(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)

        if not user:

            return Response({"error": "Invalid credentials!!!"}, status=400)

        token_payload = {
            "user_id": user.id,
            "exp": datetime.now(timezone.utc)
            + settings.SIMPLE_JWT.get("ACCESS_TOKEN_LIFETIME", timedelta(minutes=5)),
            "iat": datetime.now(timezone.utc),
        }

        access_payload = token_payload.copy()
        access_payload["username"] = user.username

        refresh_payload = token_payload.copy()
        refresh_payload["type"] = "refresh"
        refresh_payload["exp"] = datetime.now(timezone.utc) + settings.SIMPLE_JWT.get(
            "REFRESH_TOKEN_LIFETIME", timedelta(minutes=1)
        )

        access_token = jwt.encode(
            access_payload, settings.SECRET_KEY, algorithm="HS256"
        )
        refresh_token = jwt.encode(
            refresh_payload, settings.SECRET_KEY, algorithm="HS256"
        )

        return Response(
            {
                "access_token": access_token,
                "refresh_token": refresh_token,
                "user": {"id": user.id, "username": user.username},
            }
        )


class RefreshJWT(APIView):

    def post(self, request):

        refresh_token = request.data.get("refresh_token")

        if not refresh_token:

            return Response({"error": "Refresh token is required!"}, status=400)

        try:

            payload = jwt.decode(
                refresh_token, settings.SECRET_KEY, algorithms=["HS256"]
            )

            if payload.get("type") != "refresh":

                return Response({"error": "Invalid refresh token"}, status=400)

            user_id = payload.get("user_id")
            if not user_id:
                raise AuthenticationFailed("Invalid token: no user found")

            try:
                user = User.objects.get(id=user_id)
            except User.DoesNotExist:
                raise AuthenticationFailed("User not found")

            token_payload = {
                "user_id": user.id,
                "exp": datetime.now(timezone.utc)
                + settings.SIMPLE_JWT.get(
                    "ACCESS_TOKEN_LIFETIME", timedelta(minutes=5)
                ),
                "iat": datetime.now(timezone.utc),
            }

            access_payload = token_payload.copy()
            access_payload["username"] = user.username

            refresh_payload = token_payload.copy()
            refresh_payload["type"] = "refresh"
            refresh_payload["exp"] = datetime.now(timezone.utc) + settings.SIMPLE_JWT.get(
                "REFRESH_TOKEN_LIFETIME", timedelta(minutes=1)
            )

            access_token = jwt.encode(
                access_payload, settings.SECRET_KEY, algorithm="HS256"
            )
            refresh_token = jwt.encode(
                refresh_payload, settings.SECRET_KEY, algorithm="HS256"
            )

            return Response(
                {
                    "access_token": access_token,
                    "refresh_token": refresh_token,
                    "user": {"id": user.id, "username": user.username},
                }
            )
        except jwt.DecodeError:
            return Response({"error": "Invalid token"}, status=400)
        except jwt.ExpiredSignatureError:
            return Response({"error": "Token expired"}, status=400)
        except jwt.InvalidTokenError:
            return Response({"error": "Invalid token signature"}, status=400)
