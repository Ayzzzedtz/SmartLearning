from rest_framework import serializers

from .models import Kategori, Kuis, Kursus, Materi


# Serializer = penerjemah: mengubah isi tabel menjadi JSON (dan sebaliknya)
class KategoriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategori
        fields = ["id_kategori", "nama_kategori", "deskripsi"]


class KursusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kursus
        fields = ["id_kursus", "judul_kursus", "deskripsi", "kategori", "harga", "rating"]


class MateriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Materi
        fields = ["id_materi", "kursus", "judul_materi", "jenis_file", "deskripsi"]


class KuisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kuis
        fields = ["id_kuis", "kursus", "pertanyaan", "pilihan_jawaban", "jawaban_benar"]
