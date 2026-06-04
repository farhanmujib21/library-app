# 📚 LibraryApp — Perpustakaan Digital

Aplikasi web perpustakaan digital berbasis Django yang memungkinkan pengelolaan koleksi buku secara online.

## 🚀 Fitur

### Halaman Publik
- Landing page dengan statistik dan buku terbaru
- Katalog buku dengan fitur search & filter kategori
- Halaman detail buku

### Dashboard Admin
- Login & logout admin
- CRUD Buku (tambah, lihat, edit, hapus)
- CRUD Kategori
- CRUD Member

## 🛠️ Teknologi

- **Backend**: Django 6 (Python)
- **Database**: SQLite
- **Frontend**: Bootstrap 5 + Bootstrap Icons
- **Auth**: Django Built-in Authentication

## ⚙️ Instalasi & Menjalankan Project

### 1. Clone Repository
```bash
git clone https://github.com/username/library-app.git
cd library-app
```

### 2. Buat Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install django pillow
```

### 4. Migrasi Database
```bash
python manage.py migrate
```

### 5. Buat Akun Admin
```bash
python manage.py createsuperuser
```

### 6. Jalankan Server
```bash
python manage.py runserver
```

Buka browser → `http://127.0.0.1:8000`

## 📁 Struktur Folder