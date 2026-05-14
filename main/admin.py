from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, PostClass, PostList


class CustomUserAdmin(UserAdmin):

    list_display = ("email", "firstname", "lastname")

    search_fields = ("email", "firstname", "lastname")

    ordering = ("email",)

    # =====================
    # EDIT USER FORM
    # =====================
    fieldsets = (
        (
            "Authentication",
            {
                "fields": ("email", "password")
            }
        ),
    )

    # =====================
    # CREATE USER FORM
    # =====================
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "password1", "password2"),
            }
        ),
    )

all_models = [
    PostClass,
    PostList
]

admin.site.register(CustomUser, CustomUserAdmin)

for single_model in all_models:
    admin.site.register(single_model)
