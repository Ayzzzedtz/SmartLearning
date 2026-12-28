from django.contrib import admin
from django.urls import include, path
from rest_framework import routers

from elearning import views

# Router = pembuat alamat otomatis: /api/kategori/, /api/kursus/, dst.
router = routers.DefaultRouter()
router.register(r"kategori", views.KategoriViewSet)
router.register(r"kursus", views.KursusViewSet)
router.register(r"materi", views.MateriViewSet)
router.register(r"kuis", views.KuisViewSet)

urlpatterns = [
    path("elearning/", include("elearning.urls")),
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]
