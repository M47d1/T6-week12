# Tugas 6 — Visualisasi Data Dashboard (Supermarket Sales)

Dashboard interaktif yang dibangun menggunakan **PySide6** untuk memvisualisasikan data penjualan supermarket. Proyek ini mencakup pengolahan data menggunakan **Pandas**, penyimpanan database, dan integrasi grafik **Matplotlib** langsung ke dalam antarmuka aplikasi.

## 👤 Informasi Mahasiswa
*   **Nama**: Zainul Majdi
*   **NIM**: F1D02310028
*   **Kelas**: IT - UNRAM
*   **Mata Kuliah**: Pemrograman Visual

---

## 📂 Struktur Proyek
Berdasarkan susunan folder aplikasi:
- `assets/`: Menyimpan hasil export grafik (`.png`).
- `src/`: Folder utama kode sumber.
    - `widgets/`: Komponen UI kustom (Chart Canvas).
    - `database.py`: Skrip untuk koneksi dan pemuatan data.
    - `main.py`: Jendela utama dan logika dashboard.
- `SuperMarket Analysis.csv`: Dataset sumber.

---

## 📊 Dataset & Database
- **Sumber Data**: [Kaggle - Supermarket Sales](https://www.kaggle.com/datasets/aungpyaeap/supermarket-sales)
- **Deskripsi**: Dataset ini berisi catatan penjualan historis dari supermarket di 3 cabang berbeda selama 3 bulan.
- **Teknologi Data**: Aplikasi ini membaca data dari file CSV dan dapat diintegrasikan dengan SQLite untuk manajemen query yang lebih efisien.

**Struktur Tabel Utama:**
| Kolom | Deskripsi |
| :--- | :--- |
| `Invoice ID` | Identifikasi nomor faktur penjualan |
| `Branch` | Cabang supermarket (A, B, C) |
| `Product line` | Kategori produk yang dijual |
| `Sales` | Total harga penjualan |
| `Customer type` | Tipe pelanggan (Member/Normal) |

---

## 🚀 Fitur Utama
1.  **Integrasi Native Chart**: Grafik ditampilkan langsung di dalam window aplikasi menggunakan `FigureCanvasQTAgg`.
2.  **Filter Real-time**: Pengguna dapat memfilter data berdasarkan "Branch" melalui dropdown.
3.  **Responsive UI**: Layout menggunakan `QHBoxLayout` dan `QVBoxLayout` agar tetap rapi saat window di-resize.
4.  **Export Function**: Fitur untuk menyimpan grafik Bar dan Pie ke dalam format `.png` melalui dialog "Save".

---

## 📸 Screenshot Aplikasi
Berikut adalah tampilan dashboard saat dijalankan:

![Dashboard Screenshot](assets/app.png)
*Gambar 1: Tampilan Utama Dashboard dan Grafik Penjualan.*

---

## 🛠 Cara Menjalankan
1. Pastikan Anda telah menginstal dependensi:
   ```bash
   pip install PySide6 matplotlib pandas

2. Jalankan aplikasi melalui terminal:
   ```bash
   cd .. src
   lalu jalankan
   python main.py