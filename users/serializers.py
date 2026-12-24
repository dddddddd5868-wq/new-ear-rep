from rest_framework import serializers

from .models import Lesson, User


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ("id", "title", "content", "teacher")
        read_only_fields = ("teacher",)


class GoogleCodeSerializer(serializers.Serializer):
    code = serializers.CharField()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "email", "role")
