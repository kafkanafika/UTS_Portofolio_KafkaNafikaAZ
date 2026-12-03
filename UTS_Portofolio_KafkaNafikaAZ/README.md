# Website Portofolio

## Tentang Project

Website ini merupakan website portofolio pribadi yang dibuat untuk menampilkan informasi diri, keahlian, project, dan riwayat pendidikan.

Website ini dibuat menggunakan Python Flask, HTML, CSS, dan JavaScript. Selain menampilkan informasi portofolio, website ini juga memiliki halaman admin yang digunakan untuk mengelola data melalui dashboard.

## Fitur Website

- Menampilkan profil pribadi.
- Menampilkan daftar keahlian (Skills).
- Menampilkan project yang pernah dibuat.
- Menampilkan riwayat pendidikan.
- Login admin.
- Dashboard untuk mengelola data portofolio.
- Menambah, mengedit, dan menghapus data Skills, Projects, dan Education.

## Teknologi yang Digunakan

- Python
- Flask
- HTML
- CSS
- JavaScript
- JSON

## Cara Menjalankan Website

Berikut langkah-langkah untuk menjalankan website di komputer sendiri.

**1. Buka folder project**

Buka folder `UTS_Portofolio_KafkaNafikaAZ` melalui Visual Studio Code.

**2. Aktifkan virtual environment**

Jalankan perintah berikut di terminal:

```powershell
.\.venv\Scripts\Activate
```

**3. Install Flask**

```bash
pip install Flask
```

**4. Jalankan aplikasi**

```bash
python app.py
```

**5. Buka website**

Setelah aplikasi berjalan, buka browser dan masukkan alamat:

```text
http://127.0.0.1:5000
```

Untuk masuk ke halaman admin, buka:

```text
http://127.0.0.1:5000/login
```

**Login Admin (untuk pengujian lokal):**

- Username: `admin`
- Password: `admin123`

## Penyimpanan Data

Data portofolio disimpan dalam file `portfolio.json` yang berada di folder `data`. Data tersebut digunakan untuk menampilkan informasi pada halaman publik dan dashboard admin.

## Penutup

Website ini dibuat sebagai tugas Ujian Tengah Semester mata kuliah Pemrograman Web. Melalui website ini, informasi portofolio dapat ditampilkan dan dikelola melalui halaman admin.
