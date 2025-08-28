from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.conf import settings
import jwt
from datetime import datetime, timezone, timedelta

User = get_user_model()


class JWTViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="testuser", email="test@example.com", password="password123"
        )
        self.obtain_url = reverse("obtain-token")
        self.refresh_url = reverse("refresh-token")
        self.protected_url = reverse("restricted-view")

    def get_token_pair(self):
        response = self.client.post(
            self.obtain_url,
            {"username": "testuser", "password": "password123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        return response.data["access_token"], response.data["refresh_token"]

    def test_obtain_jwt_success(self):
        response = self.client.post(
            self.obtain_url,
            {"username": "testuser", "password": "password123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access_token", response.data)
        self.assertIn("refresh_token", response.data)
        self.assertEqual(response.data["user"]["username"], "testuser")

    def test_obtain_jwt_invalid_credentials(self):
        response = self.client.post(
            self.obtain_url,
            {"username": "testuser", "password": "wrongpass"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_protected_view_no_token(self):
        response = self.client.get(self.protected_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_protected_view_valid_token(self):
        access, _ = self.get_token_pair()
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
        response = self.client.get(self.protected_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("Hello testuser", response.data["message"])

    def test_protected_view_invalid_token(self):
        self.client.credentials(HTTP_AUTHORIZATION="Bearer iuqweiuqywiue")
        response = self.client.get(self.protected_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_refresh_jwt_success(self):
        _, refresh = self.get_token_pair()
        response = self.client.post(
            self.refresh_url, {"refresh_token": refresh}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access_token", response.data)
        self.assertIn("refresh_token", response.data)

    def test_refresh_jwt_missing_token(self):
        response = self.client.post(self.refresh_url, {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_refresh_jwt_invalid_token(self):
        response = self.client.post(
            self.refresh_url, {"refresh_token": "invalid"}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_refresh_jwt_expired_token(self):
        expired_payload = {
            "user_id": self.user.id,
            "type": "refresh",
            "exp": datetime.now(timezone.utc) - timedelta(seconds=1),
            "iat": datetime.now(timezone.utc) - timedelta(minutes=10),
        }
        expired_token = jwt.encode(
            expired_payload, settings.SECRET_KEY, algorithm="HS256"
        )
        response = self.client.post(
            self.refresh_url, {"refresh_token": expired_token}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)
