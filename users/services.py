import uuid

import requests
from django.conf import settings
from rest_framework.exceptions import AuthenticationFailed, ValidationError
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User

TOKEN_URL = "https://oauth2.googleapis.com/token"
USERINFO_URL = "https://www.googleapis.com/oauth2/v2/userinfo"


def exchange_code(code):
    response = requests.post(TOKEN_URL, data={
        "code": code,
        "client_id": settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "grant_type": "authorization_code",
    }, timeout=10)
    if not response.ok:
        raise ValidationError({"code": "Неверный или просроченный код Google."})
    return response.json()["access_token"]


def get_profile(access_token):
    response = requests.get(
        USERINFO_URL, headers={"Authorization": f"Bearer {access_token}"}, timeout=10
    )
    if not response.ok:
        raise ValidationError({"detail": "Не удалось получить профиль Google."})
    return response.json()


def get_or_create_user(profile):
    email = profile.get("email", "").lower()
    if not email or not profile.get("verified_email"):
        raise ValidationError({"detail": "Email в Google не подтверждён."})

    user = User.objects.filter(email__iexact=email).first()
    if user:
        if not user.is_active:
            raise AuthenticationFailed("Пользователь заблокирован.")
        return user, False

    user = User.objects.create_user(
        username=uuid.uuid4().hex,
        email=email,
        password=None,
        role=User.Role.STUDENT,
        first_name=profile.get("given_name", "")[:150],
        last_name=profile.get("family_name", "")[:150],
    )
    return user, True


def google_login(code):
    user, is_new = get_or_create_user(get_profile(exchange_code(code)))
    refresh = RefreshToken.for_user(user)
    return user, is_new, {"access": str(refresh.access_token), "refresh": str(refresh)}
