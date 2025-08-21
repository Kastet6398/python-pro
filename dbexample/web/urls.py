from django.urls import path
from web.views import ProtectedView
from web.auth import ObtainJWT, RefreshJWT

urlpatterns = [
    path("", ProtectedView.as_view(), name="restricted-view"),
    path("obtain-token/", ObtainJWT.as_view(), name="obtain-token"),
    path("refresh-token/", RefreshJWT.as_view(), name="refresh-token"),
]
