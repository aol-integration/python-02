# python-02

## English Version

This project was built using **Python 3** and integrates Accurate Online API using [OAuth2 Authorization Code Flow](https://accurate.id/api-integration/) authentication with automatic redirect callback.

---

## 1. Setup in Accurate Developer Area (REQUIRED)

Before running this project, you **must create and configure an application** in the Accurate Developer Area.

### Steps:

1. Login to **Accurate Online**
2. Open **Developer / API Settings**
3. Create a new application
4. Configure as follows:

**OAuth Section**
- Client ID → Given from Accurate
- Client Secret → Given from accurate

**Application Settings**
- App Name: any name
- OAuth Callback URL:
  ```
  http://localhost:8000/callback
  ```

**Platform Website**
- Website URL:
  ```
  http://localhost
  ```

5. Save the configuration
6. Copy **Client ID** and **Client Secret**

---

## 2. Features

- OAuth2 auto redirect login
- Automatic token exchange
- Database listing
- Open database session
- Accurate API calls

---

## 3. Install Dependencies

```bash
pip install requests python-dotenv flask
```

---

## 4. Environment Setup

Create `.env` file:

```env
ACCURATE_CLIENT_ID=your_client_id
ACCURATE_CLIENT_SECRET=your_client_secret
```

---

## 5. Run

```bash
python main.py
```

The browser will open automatically and complete the OAuth flow.


## Bahasa Indonesia

Project ini dibuat dengan menggunakan **Python 3** merupakan integrasi Accurate Online API menggunakan [Otorisasi & Otentikasi OAuth2](https://accurate.id/api-integration/) dengan mekanisme auto redirect callback.

---

## 1. Setup di Accurate Developer Area (WAJIB)

Sebelum menjalankan project ini, **kamu harus membuat dan mengatur aplikasi terlebih dahulu di Accurate Developer Area**.

### Langkah-langkah:

1. Login ke **Accurate Online**
2. Masuk ke menu **Developer / API Setting**
3. Buat aplikasi baru
4. Isi konfigurasi sebagai berikut:

**OAuth Section**
- Client ID → Diberi oleh Accurate
- Client Secret → Diberi oleh Accurate

**Setting Aplikasi**
- Nama Aplikasi: bebas (contoh: `NewTesting`)
- URL OAuth Callback:
  ```
  http://localhost:8000/callback
  ```
  > Pastikan **SAMA PERSIS** dengan yang digunakan di project

**Platform Website**
- URL Website:
  ```
  http://localhost
  ```

5. Simpan konfigurasi
6. Salin **Client ID** dan **Client Secret** untuk digunakan di project

---

## 2. Fitur Project

- OAuth2 auto redirect login
- Automatic token exchange
- List database Accurate
- Open database session
- Panggil API Accurate

---

## 3. Struktur Project

```
main.py
oauth.py
callback_server.py
db.py
accurate_api.py
config.py
.env
README.md
```

---

## 4. Install Dependency

```bash
pip install requests python-dotenv flask
```

---

## 5. Setup Environment Variable (.env)

Buat file `.env` di root project:

```env
ACCURATE_CLIENT_ID=your_client_id
ACCURATE_CLIENT_SECRET=your_client_secret
```

> Gunakan **Client ID** dan **Client Secret** dari Accurate Developer Area

---

## 6. Menjalankan Aplikasi

```bash
python main.py / python3 main.py (tergantung version)
```

Alur yang akan terjadi:
1. Browser terbuka otomatis
2. Login Accurate
3. Redirect ke `http://localhost:8000/callback`
4. Token otomatis tersimpan
5. API siap digunakan

---

