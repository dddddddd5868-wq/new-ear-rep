from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Lesson, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("email", "username", "role", "is_active")
    fieldsets = UserAdmin.fieldsets + (("Роль", {"fields": ("role",)}),)
    add_fieldsets = (
        (None, {"fields": ("email", "username", "role", "password1", "password2")}),
    )


admin.site.register(Lesson)
