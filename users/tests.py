from unittest.mock import patch

from rest_framework.test import APITestCase

from .models import User


class ApiTests(APITestCase):
    def make(self, email, role):
        return User.objects.create_user(username=email, email=email, password="pass12345!", role=role)

    def login(self, email):
        r = self.client.post("/api/v1/auth/jwt/create/", {"email": email, "password": "pass12345!"})
        self.assertEqual(r.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {r.data['access']}")
        return r.data

    def test_anonymous_denied(self):
        self.assertEqual(self.client.get("/api/v1/lessons/").status_code, 401)

    def test_student_reads_only(self):
        self.make("s@x.com", "student")
        tokens = self.login("s@x.com")
        self.assertEqual(self.client.get("/api/v1/lessons/").status_code, 200)
        self.assertEqual(self.client.post("/api/v1/lessons/", {"title": "a"}).status_code, 403)
        r = self.client.post("/api/v1/auth/jwt/refresh/", {"refresh": tokens["refresh"]})
        self.assertEqual(r.status_code, 200)

    def test_teacher_creates(self):
        self.make("t@x.com", "teacher")
        self.login("t@x.com")
        self.assertEqual(self.client.post("/api/v1/lessons/", {"title": "a"}).status_code, 201)

    @patch("users.services.get_profile", return_value={"email": "g@x.com", "verified_email": True})
    @patch("users.services.exchange_code", return_value="token")
    def test_google(self, *mocks):
        first = self.client.post("/api/v1/auth/google/", {"code": "c"})
        second = self.client.post("/api/v1/auth/google/", {"code": "c"})
        self.assertEqual((first.status_code, first.data["is_new_user"]), (200, True))
        self.assertFalse(second.data["is_new_user"])
        self.assertEqual(first.data["user"]["role"], "student")
