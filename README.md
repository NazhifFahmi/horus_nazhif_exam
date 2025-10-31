# Horus Exam - User Management System

Full-stack web application untuk manajemen pengguna dengan REST API backend (Flask) dan frontend modern (Vue.js).

## 📋 Daftar Isi
- [Fitur Utama](#fitur-utama)
- [Teknologi](#teknologi)
- [Struktur Project](#struktur-project)
- [Instalasi](#instalasi)
- [Cara Menjalankan](#cara-menjalankan)
- [API Documentation](#api-documentation)
- [Screenshots](#screenshots)

## ✨ Fitur Utama

### Backend
- ✅ REST API lengkap untuk CRUD pengguna
- ✅ Autentikasi dengan JWT Token
- ✅ Password hashing dengan bcrypt
- ✅ Validasi data input
- ✅ Error handling yang baik
- ✅ Modular architecture dengan service layer

### Frontend
- ✅ Login & Registrasi
- ✅ Dashboard dengan tabel pengguna
- ✅ Fitur pencarian real-time
- ✅ Update data pengguna
- ✅ Hapus pengguna dengan konfirmasi
- ✅ Protected routes
- ✅ Responsive design

## 🛠️ Teknologi

### Backend
- Python 3.8+
- Flask 3.0
- Flask-SQLAlchemy
- Flask-JWT-Extended
- Flask-CORS
- PyMySQL
- Bcrypt

### Frontend
- Vue.js 3
- Vue Router 4
- Pinia (State Management)
- Axios
- Modern CSS

### Database
- MySQL 8.0+ / PostgreSQL / MariaDB

## 📁 Struktur Project

```
horus-[nama-panggilan]-exam/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── extensions.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── user.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   └── users.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── user_service.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── validators.py
│   ├── migrations/
│   ├── .env.example
│   ├── requirements.txt
│   └── run.py
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── UserTable.vue
│   │   │   └── SearchBar.vue
│   │   ├── views/
│   │   │   ├── Login.vue
│   │   │   ├── Register.vue
│   │   │   ├── Dashboard.vue
│   │   │   └── UpdateUser.vue
│   │   ├── router/
│   │   │   └── index.js
│   │   ├── store/
│   │   │   └── auth.js
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.vue
│   │   └── main.js
│   ├── public/
│   │   └── index.html
│   ├── .env.example
│   └── package.json
│
└── README.md
```

## 🚀 Instalasi

### Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL 8.0+ (atau database lain yang didukung)
- Git

### 1. Clone Repository
```bash
git clone https://github.com/[username]/horus-[nama]-exam.git
cd horus-[nama]-exam
```

### 2. Setup Database

Buat database baru:
```sql
CREATE DATABASE horus_[nama]_db;
```

Atau jalankan file SQL yang disediakan:
```bash
mysql -u root -p < database_schema.sql
```

### 3. Setup Backend

```bash
cd backend

# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy .env.example ke .env dan sesuaikan konfigurasi
cp .env.example .env

# Edit .env file dengan konfigurasi database Anda
nano .env
```

Isi file `.env`:
```env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/horus_nama_db
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
FLASK_ENV=development
```

Inisialisasi database migration:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 4. Setup Frontend

```bash
cd ../frontend

# Install dependencies
npm install

# Copy .env.example ke .env
cp .env.example .env

# Edit .env jika perlu
nano .env
```

Isi file `.env`:
```env
VUE_APP_API_URL=http://localhost:5000
```

## 🎮 Cara Menjalankan

### Backend

```bash
cd backend
python run.py
```

Backend akan berjalan di `http://localhost:5000`

### Frontend

```bash
cd frontend
npm run serve
```

Frontend akan berjalan di `http://localhost:8080`

### Akses Aplikasi

Buka browser dan akses: `http://localhost:8080`

## 📚 API Documentation

### Base URL
```
http://localhost:5000
```

### Endpoints

#### 1. Register User
```http
POST /users/register
Content-Type: application/json

{
  "username": "johndoe",
  "password": "password123",
  "email": "john@email.com",
  "nama": "John Doe"
}
```

**Response (201 Created):**
```json
{
  "message": "Registrasi berhasil"
}
```

#### 2. Login
```http
POST /users/login
Content-Type: application/json

{
  "username": "johndoe",
  "password": "password123"
}
```

**Response (200 OK):**
```json
{
  "message": "Login berhasil",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "username": "johndoe",
    "email": "john@email.com",
    "nama": "John Doe"
  }
}
```

#### 3. Get All Users
```http
GET /users
Authorization: Bearer {token}
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "username": "johndoe",
    "email": "john@email.com",
    "nama": "John Doe",
    "created_at": "2025-01-15T10:30:00"
  }
]
```

#### 4. Update User
```http
PUT /users/{id}
Authorization: Bearer {token}
Content-Type: application/json

{
  "username": "johndoe_updated",
  "email": "john.new@email.com",
  "nama": "John Doe Updated"
}
```

**Response (200 OK):**
```json
{
  "message": "Data user berhasil diperbarui"
}
```

#### 5. Delete User
```http
DELETE /users/{id}
Authorization: Bearer {token}
```

**Response (200 OK):**
```json
{
  "message": "User berhasil dihapus"
}
```

### Error Responses

**400 Bad Request:**
```json
{
  "error": "Field wajib diisi: username, email"
}
```

**401 Unauthorized:**
```json
{
  "error": "Username atau password salah"
}
```

**404 Not Found:**
```json
{
  "error": "User tidak ditemukan"
}
```

**500 Internal Server Error:**
```json
{
  "error": "Terjadi kesalahan server"
}
```

## 🎨 Screenshots

### Login Page
```
+-------------------------------------------+
|                                           |
|                  LOGIN                    |
|                                           |
|  Username: [___________________________]  |
|  Password: [___________________________]  |
|                                           |
|       (    Login    ) ( Registrasi )      |
+-------------------------------------------+
```

### Dashboard
```
+----------------------------------------------------------------------+
| DASHBOARD PENGGUNA                                                   |
|                                                                      |
|  Cari Pengguna: [_________________] ( Cari )                         |
|                                                                      |
| | ID | Username   | Nama Lengkap      | Email               | Aksi   |
| |----|------------|-------------------|---------------------|--------|
| | 1  | andi_dev   | Andi Wijaya       | andi@email.com      | [U][H] |
| | 2  | budi_s     | Budi Santoso      | budi@email.com      | [U][H] |
+----------------------------------------------------------------------+
```

## 🔒 Security Features

- Password hashing dengan bcrypt
- JWT token untuk autentikasi
- Protected routes di frontend
- Input validation di backend dan frontend
- SQL injection prevention dengan ORM
- CORS configuration


---

**Note**: Pastikan untuk mengganti `[nama-panggilan]` dan `[username]` dengan informasi Anda yang sebenarnya.
