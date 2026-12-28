from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm

from .models import (
    Admin as AdminProfil,
    JawabanPengguna,
    Kategori,
    Kuis,
    Kursus,
    Materi,
    Pendaftaran,
    Pengguna,
    ProgressBelajar,
    Sertifikat,
)


class PenggunaCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Pengguna
        fields = ("username", "email", "nama", "role")


@admin.register(Pengguna)
class PenggunaAdmin(UserAdmin):
    add_form = PenggunaCreationForm
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "email", "nama", "role", "password1", "password2"),
            },
        ),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("Profil SmartLearning", {"fields": ("nama", "role", "foto_profil")}),
    )
    list_display = ("email", "nama", "role", "is_staff", "tanggal_daftar")
    list_filter = ("role", "is_staff", "is_active")
    search_fields = ("email", "nama", "username")


admin.site.register(AdminProfil)
admin.site.register(Kategori)
admin.site.register(Kursus)
admin.site.register(Pendaftaran)
admin.site.register(Materi)
admin.site.register(Kuis)
admin.site.register(JawabanPengguna)
admin.site.register(ProgressBelajar)
admin.site.register(Sertifikat)
