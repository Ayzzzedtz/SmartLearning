# SmartLearning - Django Tutorial Part 1 dan 2

Mengikuti https://docs.djangoproject.com/en/6.1/intro/ sampai Part 2, dengan tabel dari
ERD SmartLearning menggantikan `Question` dan `Choice`.

- Project : `mysite` (di folder `djangotutorial`)
- App     : `elearning` (menggantikan `polls`)

## Isi tiap part

**Part 1 (request dan response)**
- `elearning/views.py`: view `index` yang mengembalikan `HttpResponse`.
- `elearning/urls.py`: URLconf aplikasi.
- `mysite/urls.py`: `include("elearning.urls")` di alamat `elearning/`.

**Part 2 (database, model, admin)**
- `mysite/settings.py`: SQLite, `TIME_ZONE = "Asia/Jakarta"`, dan `elearning.apps.ElearningConfig` di `INSTALLED_APPS`.
- `elearning/models.py`: model dari ERD, lengkap dengan `__str__()`.
- `elearning/admin.py`: semua model didaftarkan ke halaman admin.

## Cara menjalankan (Windows)

Buka terminal di folder yang berisi `manage.py`, lalu:

    py -m venv venv
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    venv\Scripts\activate
    pip install -r requirements.txt
    py manage.py makemigrations elearning
    py manage.py migrate
    py manage.py createsuperuser
    py manage.py runserver

(`Set-ExecutionPolicy` hanya perlu di PowerShell.)

Lalu buka:
- http://127.0.0.1:8000/elearning/  -> teks dari view `index` (Part 1)
- http://127.0.0.1:8000/admin/      -> halaman admin, login dengan akun dari `createsuperuser` (Part 2)

Saat `createsuperuser`: isi username, email, dan password. Email wajib dan harus unik.

## Mencoba API database lewat shell (Part 2)

    py manage.py shell

    >>> Kategori.objects.all()
    >>> k = Kategori.objects.create(nama_kategori="Pemrograman", deskripsi="Belajar coding")
    >>> kursus = Kursus.objects.create(judul_kursus="Dasar Python", kategori=k, harga=0, rating=4.5)
    >>> kursus.daftar_materi.create(judul_materi="Variabel", jenis_file="teks", deskripsi="Isi materi")
    >>> kursus.daftar_materi.count()
    >>> kursus.jumlah_materi()
    >>> Kursus.objects.filter(judul_kursus__startswith="Dasar")
    >>> k.daftar_kursus.all()
    >>> kursus.kategori

## ERD -> model

| Entitas ERD | Model | Catatan |
|-------------|-------|---------|
| Pengguna | `Pengguna` | Model user Django (`id_user`, `nama`, `email`, `role`, `tanggal_daftar`, `foto_profil`). Password di-hash oleh Django. |
| Admin | `Admin` | Profil tambahan (`level`) yang terhubung ke satu `Pengguna`. |
| Kategori | `Kategori` | `Kursus.kategori` = `kategori_id` (FK). |
| Kursus | `Kursus` | `judul_kursus`, `deskripsi`, `harga`, `rating`, `gambar`. |
| Materi | `Materi` | FK ke `Kursus` dan ke `Admin` (relasi "Mengelola"). |
| Kuis | `Kuis` | Satu baris = satu soal. Pilihan ditulis satu per baris. |
| Jawaban_Pengguna | `JawabanPengguna` | FK ke `Kuis` dan `Pengguna`. |
| Progress_Belajar | `ProgressBelajar` | FK ke `Pengguna` dan `Kursus`. |
| Sertifikat | `Sertifikat` | FK ke `Pengguna` dan `Kursus`. |

Satu tabel tambahan di luar gambar ERD: `Pendaftaran`, untuk relasi "Mengikuti". Di ERD tertulis 1:N,
padahal satu pengguna bisa mengikuti banyak kursus dan satu kursus punya banyak peserta (N:M).

## CRUD (Create, Read, Update, Delete) lewat API

Tabel Kategori, Kursus, Materi, dan Kuis punya CRUD lengkap (Django REST Framework, `ModelViewSet`).
Alamat: `/api/kategori/`, `/api/kursus/`, `/api/materi/`, `/api/kuis/`.

| Aksi                | Method | URL                  |
|---------------------|--------|----------------------|
| Tambah (Create)     | POST   | /api/kategori/       |
| Lihat semua (Read)  | GET    | /api/kategori/       |
| Lihat satu (Read)   | GET    | /api/kategori/1/     |
| Ubah (Update)       | PUT    | /api/kategori/1/     |
| Ubah sebagian       | PATCH  | /api/kategori/1/     |
| Hapus (Delete)      | DELETE | /api/kategori/1/     |

Catatan: field gambar dan file (Kursus.gambar, Materi.file_path) tidak ikut di API, isi lewat halaman admin.
Sebelum pertama kali dijalankan: `pip install -r requirements.txt` (sekarang ada djangorestframework).

Contoh body POST:

    /api/kategori/  {"nama_kategori": "Pemrograman", "deskripsi": "Belajar coding"}
    /api/kursus/    {"judul_kursus": "Dasar Python", "kategori": 1, "harga": 0, "rating": 4.5}
    /api/materi/    {"kursus": 1, "judul_materi": "Variabel", "jenis_file": "teks"}
    /api/kuis/      {"kursus": 1, "pertanyaan": "Apa itu variabel?", "pilihan_jawaban": "Tempat menyimpan data\nNama fungsi", "jawaban_benar": "A"}

## Bruno

Folder `bruno/` berisi koleksi Bruno.

1. Jalankan server: `py manage.py runserver`
2. Di Bruno: Open Collection, pilih folder `bruno`.
3. Pojok kanan atas, pilih environment `local`.
4. Klik kanan collection, Run, jalankan semua request.
   Urutan: 1-Kategori, 2-Kursus, 3-Materi, 4-Kuis, 5-Hapus.
   Id disimpan otomatis, jadi tidak perlu mengetik angka id.

Request `Index.bru` tetap ada untuk mencoba view Part 1 (`GET /elearning/`).
