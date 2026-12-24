import requests
from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Lesson
from .permissions import IsTeacherOrReadOnly
from .serializers import GoogleCodeSerializer, LessonSerializer, UserSerializer
from .services import google_login


class LessonListCreateView(generics.ListCreateAPIView):
    queryset = Lesson.objects.order_by("id")
    serializer_class = LessonSerializer
    permission_classes = [IsTeacherOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(teacher=self.request.user)


class GoogleAuthView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = GoogleCodeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            user, is_new, tokens = google_login(serializer.validated_data["code"])
        except requests.RequestException:
            return Response({"detail": "Google недоступен."}, status=status.HTTP_502_BAD_GATEWAY)
        return Response({**tokens, "is_new_user": is_new, "user": UserSerializer(user).data})
