from web.auth import LibJWTAuthentication
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status, generics


class ProtectedView(generics.GenericAPIView):
    authentication_classes = [LibJWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(
            {"message": f"Hello {request.user.username}, you are authenticated!"},
            status=status.HTTP_200_OK,
        )
