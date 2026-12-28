"""Model SmartLearning sesuai ERD (Tutorial Part 2).

Catatan pemetaan ERD -> Django:
- Pengguna  : model user Django (AbstractUser) + nama, role, foto_profil.
              Password di-hash oleh Django, jadi tidak disimpan polos.
- Admin     : profil tambahan (level) yang menempel ke satu Pengguna.
- Mengikuti : relasi Pengguna-Kursus disimpan di tabel Pendaftaran.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class Pengguna(AbstractUser):
    ROLE_CHOICES = [("pengguna", "Pengguna"), ("admin", "Admin")]

    id_user = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100, blank=True)
    email = models.EmailField("email", max_length=150, unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="pengguna")
    tanggal_daftar = models.DateTimeField(default=timezone.now)
    foto_profil = models.ImageField(upload_to="foto_profil/", blank=True, null=True)

    class Meta:
        verbose_name = "pengguna"
        verbose_name_plural = "pengguna"

    def save(self, *args, **kwargs):
        if self.role == "admin":
            self.is_staff = True  # admin boleh masuk halaman /admin/
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nama or self.username


class Admin(models.Model):
    LEVEL_CHOICES = [("super", "Super Admin"), ("editor", "Editor")]

    id_admin = models.AutoField(primary_key=True)
    pengguna = models.OneToOneField(
        Pengguna,
        on_delete=models.CASCADE,
        related_name="profil_admin",
        limit_choices_to={"role": "admin"},
    )
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="editor")

    class Meta:
        verbose_name = "admin"
        verbose_name_plural = "admin"

    @property
    def nama(self):
        return self.pengguna.nama or self.pengguna.username

    @property
    def email(self):
        return self.pengguna.email

    def __str__(self):
        return f"{self.nama} ({self.get_level_display()})"


class Kategori(models.Model):
    id_kategori = models.AutoField(primary_key=True)
    nama_kategori = models.CharField(max_length=100)
    deskripsi = models.TextField(blank=True)

    class Meta:
        verbose_name = "kategori"
        verbose_name_plural = "kategori"
        ordering = ["nama_kategori"]

    def __str__(self):
        return self.nama_kategori


class Kursus(models.Model):
    id_kursus = models.AutoField(primary_key=True)
    judul_kursus = models.CharField(max_length=200)
    deskripsi = models.TextField(blank=True)
    kategori = models.ForeignKey(
        Kategori, on_delete=models.CASCADE, related_name="daftar_kursus"
    )
    harga = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)
    gambar = models.ImageField(upload_to="kursus/", blank=True, null=True)
    peserta = models.ManyToManyField(
        Pengguna, through="Pendaftaran", related_name="kursus_diikuti"
    )

    class Meta:
        verbose_name = "kursus"
        verbose_name_plural = "kursus"
        ordering = ["judul_kursus"]

    def __str__(self):
        return self.judul_kursus

    def jumlah_materi(self):
        return self.daftar_materi.count()


class Pendaftaran(models.Model):
    """Relasi 'Mengikuti' antara Pengguna dan Kursus."""

    pengguna = models.ForeignKey(
        Pengguna, on_delete=models.CASCADE, related_name="pendaftaran"
    )
    kursus = models.ForeignKey(
        Kursus, on_delete=models.CASCADE, related_name="pendaftaran"
    )
    tanggal_daftar = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = "pendaftaran kursus"
        verbose_name_plural = "pendaftaran kursus"
        constraints = [
            models.UniqueConstraint(
                fields=["pengguna", "kursus"], name="unik_pengguna_kursus"
            )
        ]

    def __str__(self):
        return f"{self.pengguna} mengikuti {self.kursus}"


class Materi(models.Model):
    JENIS_CHOICES = [("teks", "Teks"), ("pdf", "PDF"), ("video", "Video")]

    id_materi = models.AutoField(primary_key=True)
    kursus = models.ForeignKey(
        Kursus, on_delete=models.CASCADE, related_name="daftar_materi"
    )
    judul_materi = models.CharField(max_length=200)
    jenis_file = models.CharField(max_length=10, choices=JENIS_CHOICES, default="teks")
    file_path = models.FileField(upload_to="materi/", blank=True)
    deskripsi = models.TextField(blank=True)
    admin = models.ForeignKey(
        Admin,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="materi_dikelola",
    )

    class Meta:
        verbose_name = "materi"
        verbose_name_plural = "materi"
        ordering = ["id_materi"]

    def __str__(self):
        return self.judul_materi


class Kuis(models.Model):
    """Satu baris = satu soal pilihan ganda milik sebuah kursus."""

    id_kuis = models.AutoField(primary_key=True)
    kursus = models.ForeignKey(
        Kursus, on_delete=models.CASCADE, related_name="daftar_kuis"
    )
    pertanyaan = models.TextField()
    pilihan_jawaban = models.TextField(
        help_text="Tulis satu pilihan per baris. Baris pertama = A, kedua = B, dst."
    )
    jawaban_benar = models.CharField(
        max_length=1, help_text="Huruf pilihan yang benar, misalnya A."
    )

    class Meta:
        verbose_name = "kuis"
        verbose_name_plural = "kuis"
        ordering = ["id_kuis"]

    def __str__(self):
        return self.pertanyaan[:60]


class JawabanPengguna(models.Model):
    id_jawaban = models.AutoField(primary_key=True)
    kuis = models.ForeignKey(Kuis, on_delete=models.CASCADE, related_name="jawaban")
    pengguna = models.ForeignKey(
        Pengguna, on_delete=models.CASCADE, related_name="jawaban_kuis"
    )
    jawaban = models.CharField(max_length=1)
    nilai = models.PositiveIntegerField(default=0)
    tanggal_ujian = models.DateTimeField(default=timezone.now)

    class Meta:
        verbose_name = "jawaban pengguna"
        verbose_name_plural = "jawaban pengguna"
        constraints = [
            models.UniqueConstraint(
                fields=["kuis", "pengguna"], name="unik_jawaban_kuis_pengguna"
            )
        ]

    def __str__(self):
        return f"{self.pengguna} - soal {self.kuis_id}: {self.jawaban}"


class ProgressBelajar(models.Model):
    STATUS_CHOICES = [
        ("belum", "Belum mulai"),
        ("berjalan", "Sedang belajar"),
        ("selesai", "Selesai"),
    ]

    id_progress = models.AutoField(primary_key=True)
    pengguna = models.ForeignKey(
        Pengguna, on_delete=models.CASCADE, related_name="progres"
    )
    kursus = models.ForeignKey(
        Kursus, on_delete=models.CASCADE, related_name="progres"
    )
    persentase = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="belum")
    tanggal_update = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "progres belajar"
        verbose_name_plural = "progres belajar"
        constraints = [
            models.UniqueConstraint(
                fields=["pengguna", "kursus"], name="unik_progres_pengguna_kursus"
            )
        ]

    def __str__(self):
        return f"{self.pengguna} - {self.kursus}: {self.persentase}%"


class Sertifikat(models.Model):
    id_sertifikat = models.AutoField(primary_key=True)
    pengguna = models.ForeignKey(
        Pengguna, on_delete=models.CASCADE, related_name="sertifikat"
    )
    kursus = models.ForeignKey(
        Kursus, on_delete=models.CASCADE, related_name="sertifikat"
    )
    tanggal_terbit = models.DateTimeField(default=timezone.now)
    link_sertifikat = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name = "sertifikat"
        verbose_name_plural = "sertifikat"
        constraints = [
            models.UniqueConstraint(
                fields=["pengguna", "kursus"], name="unik_sertifikat_pengguna_kursus"
            )
        ]

    def __str__(self):
        return f"Sertifikat {self.kursus} untuk {self.pengguna}"
