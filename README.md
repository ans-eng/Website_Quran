# 📖 Website Al-Qur'an Digital (`website_quran`)

Aplikasi web Al-Qur'an digital berbasis **Python Flask** yang responsif, ringan, dan modern. Dibangun dengan antarmuka bersih menggunakan **Bootstrap** dan memanfaatkan REST API publik dari **eQuran.id** untuk menyajikan bacaan Al-Qur'an, pemutar audio murottal, Asmaul Husna, serta kumpulan doa sehari-hari.

![License](https://img.shields.io/badge/License-MIT-green.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Framework-Flask-black.svg)
![Bootstrap](https://img.shields.io/badge/UI-Bootstrap_5-purple.svg)

---

## ✨ Fitur Utama

* **Daftar Surat Lengkap (114 Surat):** Menampilkan nomor surat, nama surat (Arab & Latin), arti nama surat, tempat turunnya surat (Mekah/Madinah), serta jumlah ayat.
* **Detail Bacaan & Terjemahan:** Menampilkan teks Arab per ayat, transliterasi Latin, dan terjemahan bahasa Indonesia yang nyaman dibaca.
* **Pemutar Audio Murottal:** Dilengkapi tombol pemutar audio langsung pada halaman detail surat untuk mendengarkan lantunan ayat suci Al-Qur'an.
* **Asmaul Husna:** Menampilkan 99 nama Allah beserta tulisan Arab, bacaan Latin, dan artinya dalam tampilan grid kartu yang rapi.
* **Kumpulan Doa Harian:** Menyediakan berbagai kategori doa (Doa Sebelum & Sesudah Tidur, Doa di Kamar Mandi, Doa Saat Wudhu, Doa Berpakaian, dll.) beserta jumlah doa di tiap kategori.
* **Desain Responsif (Mobile-First):** Tampilan otomatis menyesuaikan ukuran layar, sangat nyaman diakses melalui perangkat *mobile* maupun desktop.

---

## 🛠️ Teknologi yang Digunakan

* **Backend:** `Python 3` `Flask` `requests`
* **Frontend:** `HTML5` `JavaScript`, `Bootstrap 5`
* **Sumber Data / API:** [eQuran.id API](https://equran.id/apidev)

---

## 📸 Tangkapan Layar (Screenshots)

| Daftar Surat | Asmaul Husna | Detail Surat & Audio | Kumpulan Doa |
| :---: | :---: | :---: | :---: |
| ![Daftar Surat](assets/screenshots/1.png) | ![Detail Surat](assets/screenshots/2.png) | ![Asmaul Husna](assets/screenshots/3.png) | ![Doa](assets/screenshots/4.png) |


---

## 📂 Struktur Direktori

```text
website_quran/
├── asmaul_husna/         # File asmaul husna (JSON file)
├── assets/
│   ├── screenshots/      # Tangkapan Layar
├── data_surat/           # Menyimpan data surat (JSON file)
├── list_doa/             # List doa-doa (JSON file)
├── static/
│   ├── audios/           # List audio (MP3) 
│   ├── bootstrap/        # framework front-end
├── templates/            # Tampilan halaman utama (HTML)
├── .ignore
├── app_quran.py          # File routing
├── LICENSE               # File lisensi MIT
├── main.py               # File utama
├── Surat.json
├── README.md             # Dokumentasi proyek
└── requirements.txt      # Dependancies Proyek
```

---

## 🚀 Cara Menjalankan Proyek (Instalasi Lokal)

Ikuti langkah-langkah berikut untuk menjalankan proyek ini di komputer lokal Anda:

1. **Clone repositori ini**
   ```bash
   git clone https://github.com/ans-eng/Website_Quran.git
   cd Website_Quran
   ```

2. **Buat dan aktifkan Virtual Environment (Opsional namun disarankan)**
   * **Linux / macOS:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   * **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```

3. **Install dependensi yang dibutuhkan**
   ```bash
   pip install flask requests
   ```
   *(Atau jika sudah tersedia `requirements.txt`, jalankan: `pip install -r requirements.txt`)*

4. **Jalankan server Flask**
   ```bash
   python app.py
   ```

5. **Buka di Browser**
   Akses aplikasi melalui alamat: `http://127.0.0.1:5000`

---

## 🤝 Kontribusi

Kontribusi selalu terbuka! Jika Anda ingin menambahkan fitur baru atau memperbaiki bug:

1. *Fork* repositori ini.
2. Buat *branch* fitur baru (`git checkout -b fitur-baru`).
3. *Commit* perubahan Anda (`git commit -m 'Menambahkan fitur baru'`).
4. *Push* ke *branch* tersebut (`git push origin fitur-baru`).
5. Buat *Pull Request*.

---

## 🙏 Kredit & Sumber API

Seluruh data ayat Al-Qur'an, terjemahan, audio murottal, Asmaul Husna, dan doa-doa bersumber dari layanan API publik gratis yang disediakan oleh **[eQuran.id](https://equran.id/)**.

---

## 📄 Lisensi

Proyek ini bersifat *open-source* dan dilisensikan di bawah **MIT License** — silakan lihat file [LICENSE](LICENSE) untuk detail selengkapnya.
