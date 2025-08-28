import jwt
from datetime import datetime, timezone, timedelta
from django.contrib.auth import get_user_model
from django.conf import settings
from rest_framework.test import APIClient, APITestCase
from rest_framework import status
from django.urls import reverse

User = get_user_model()


class ProtectedViewTestCase(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="testuser", password="testpassword123", email="test@example.com"
        )
        self.protected_url = reverse("restricted-view")

    def create_valid_token(self, user=None):
        if user is None:
            user = self.user

        payload = {
            "user_id": user.id,
            "username": user.username,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
            "iat": datetime.now(timezone.utc),
        }
        return jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")

    def create_expired_token(self, user=None):
        if user is None:
            user = self.user

        payload = {
            "user_id": user.id,
            "username": user.username,
            "exp": datetime.now(timezone.utc) - timedelta(minutes=30),
            "iat": datetime.now(timezone.utc) - timedelta(hours=1),
        }
        return jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")

    def test_protected_view_valid_token(self):
        token = self.create_valid_token()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data["message"],
            f"Hello {self.user.username}, you are authenticated!",
        )

    def test_protected_view_no_token(self):
        response = self.client.get(self.protected_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_protected_view_invalid_auth_header_format(self):
        self.client.credentials(HTTP_AUTHORIZATION="iuwqeihqwiu")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("Invalid Auth header format", str(response.data))

    def test_protected_view_invalid_token(self):
        self.client.credentials(HTTP_AUTHORIZATION="Bearer iuwqeiuwqeiuwq")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("Invalid token", str(response.data))

    def test_protected_view_expired_token(self):
        expired_token = self.create_expired_token()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {expired_token}")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("Token expired", str(response.data))

    def test_protected_view_nonexistent_user(self):
        payload = {
            "user_id": 99999,
            "username": "nonexistent",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
            "iat": datetime.now(timezone.utc),
        }
        token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("User not found", str(response.data))

    def test_protected_view_no_user_id(self):
        payload = {
            "username": self.user.username,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
            "iat": datetime.now(timezone.utc),
        }
        token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("no user found", str(response.data))

    def test_protected_view_wrong_secret_key(self):
        payload = {
            "user_id": self.user.id,
            "username": self.user.username,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
            "iat": datetime.now(timezone.utc),
        }

        token = jwt.encode(payload, "wrong_secret_key", algorithm="HS256")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("Invalid token", str(response.data))

    def test_protected_view_with_different_algorithm(self):
        payload = {
            "user_id": self.user.id,
            "username": self.user.username,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
            "iat": datetime.now(timezone.utc),
        }

        token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS512")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

        response = self.client.get(self.protected_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_protected_view_token_reuse(self):
        token = self.create_valid_token()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

        response1 = self.client.get(self.protected_url)
        self.assertEqual(response1.status_code, status.HTTP_200_OK)

        response2 = self.client.get(self.protected_url)
        self.assertEqual(response2.status_code, status.HTTP_200_OK)

        self.assertEqual(response1.data, response2.data)
