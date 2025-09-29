from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# Register your models here.


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("username", "email", "role", "farm", "is_staff", "is_superuser")
    search_fields = ('username', 'email', 'role')
    list_filter = ("role", "farm", "is_staff", "is_superuser")
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "username", "first_name", "last_name", "email",
                "password1", "password2", "role", "farm"
            ),
        }),
    )
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Role & Farm Info", {"fields": ("role", "farm")}),
    )
    