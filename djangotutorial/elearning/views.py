from django.http import HttpResponse
from rest_framework import viewsets

from .models import Kategori, Kuis, Kursus, Materi
from .serializers import (
    KategoriSerializer,
    KuisSerializer,
    KursusSerializer,
    MateriSerializer,
)


# Part 1
def index(request):
    return HttpResponse("Hello, world. You're at the SmartLearning index.")


# ViewSet = satu class yang sudah bisa lihat, tambah, ubah, hapus data (CRUD)
class KategoriViewSet(viewsets.ModelViewSet):
    queryset = Kategori.objects.all().order_by("id_kategori")
    serializer_class = KategoriSerializer


class KursusViewSet(viewsets.ModelViewSet):
    queryset = Kursus.objects.all().order_by("id_kursus")
    serializer_class = KursusSerializer


class MateriViewSet(viewsets.ModelViewSet):
    queryset = Materi.objects.all().order_by("id_materi")
    serializer_class = MateriSerializer


class KuisViewSet(viewsets.ModelViewSet):
    queryset = Kuis.objects.all().order_by("id_kuis")
    serializer_class = KuisSerializer
