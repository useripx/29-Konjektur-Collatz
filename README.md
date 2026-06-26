<div align="center">

# 🔢 Konjektur Collatz (3n+1 Problem)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/29-Konjektur-Collatz?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Implementasi Konjektur Collatz (Masalah 3n+1) — salah satu teka-teki matematika paling terkenal yang belum terpecahkan hingga saat ini.**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 29 (Konjektur Collatz)** adalah program Python yang mengimplementasikan dugaan Collatz (*Collatz Conjecture*), juga dikenal sebagai Masalah 3n+1. Konjektur ini menyatakan bahwa untuk **setiap bilangan bulat positif**, jika kita menerapkan aturan berikut secara berulang, barisan angka tersebut pada akhirnya **selalu konvergen ke angka 1**:

- Jika **n genap** → bagi dengan 2 (`n / 2`)
- Jika **n ganjil** → kalikan 3 lalu tambah 1 (`3n + 1`)

Meskipun terdengar sederhana, konjektur ini belum pernah terbukti secara formal dan tetap menjadi salah satu masalah terbuka paling terkenal dalam dunia matematika.

## ✨ Fitur Utama

- 🧮 **Generator Barisan Collatz** — Menghasilkan seluruh rangkaian bilangan (*sequence*) dari input pengguna hingga mencapai angka 1.
- ✅ **Validasi Input** — Memastikan bahwa bilangan yang dimasukkan pengguna adalah bilangan bulat positif (> 0).
- 📊 **Output Lengkap** — Menampilkan seluruh urutan bilangan dalam bentuk list Python.

## 📁 Struktur Proyek

```
29 Konjektur Collatz/
└── Konjektur Collatz.py    # Source code utama
```

## 🚀 Cara Menjalankan

### Prasyarat

Hanya membutuhkan **Python 3.x**. Tidak ada dependensi atau modul eksternal yang diperlukan.

### Menjalankan Program

Buka terminal pada direktori proyek ini, lalu jalankan:

```bash
python "Konjektur Collatz.py"
```

Program akan meminta Anda memasukkan bilangan positif, kemudian mencetak seluruh urutan Collatz hingga mencapai angka 1.

### Contoh Output

```text
Masukkan bilangan positif: 27
Urutan Collatz untuk 27 adalah: [27, 82, 41, 124, 62, 31, 94, 47, 142, 71, 214, 107, 322, 161, 484, 242, 121, 364, 182, 91, 274, 137, 412, 206, 103, 310, 155, 466, 233, 700, 350, 175, 526, 263, 790, 395, 1186, 593, 1780, 890, 445, 1336, 668, 334, 167, 502, 251, 754, 377, 1132, 566, 283, 850, 425, 1276, 638, 319, 958, 479, 1438, 719, 2158, 1079, 3238, 1619, 4858, 2429, 7288, 3644, 1822, 911, 2734, 1367, 4102, 2051, 6154, 3077, 9232, 4616, 2308, 1154, 577, 1732, 866, 433, 1300, 650, 325, 976, 488, 244, 122, 61, 184, 92, 46, 23, 70, 35, 106, 53, 160, 80, 40, 20, 10, 5, 16, 8, 4, 2, 1]
```

> 💡 **Fakta menarik:** Bilangan 27 membutuhkan **111 langkah** sebelum akhirnya mencapai 1, dan mencapai puncak tertinggi pada angka **9232**!

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| Algoritma | Iteratif (while-loop) |
| Konsep Matematika | Konjektur Collatz / Masalah 3n+1 |
| Interface | CLI (Command Line Interface) |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
