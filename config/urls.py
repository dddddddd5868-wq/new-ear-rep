from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from users.views import GoogleAuthView, LessonListCreateView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/auth/jwt/create/", TokenObtainPairView.as_view()),
    path("api/v1/auth/jwt/refresh/", TokenRefreshView.as_view()),
    path("api/v1/auth/google/", GoogleAuthView.as_view()),
    path("api/v1/lessons/", LessonListCreateView.as_view()),
]
