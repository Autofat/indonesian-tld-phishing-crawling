# Phishing TLD Indonesia Crawler

Script ini mengambil data URL phishing dari beberapa sumber publik, lalu menyaring URL yang berakhiran TLD Indonesia (contoh: `.id`, `.co.id`, `.ac.id`, dan lainnya).

Hasil akhir disimpan ke file `.txt` dengan nama otomatis yang berisi jumlah data dan timestamp.

## Fitur

- Mengambil data dari beberapa feed phishing sekaligus.
- Mendukung format feed `txt`, `csv`, dan `json`.
- Retry otomatis hingga 3 kali jika request gagal.
- Filter hanya URL dengan TLD Indonesia.
- Menghapus duplikat dan mengurutkan hasil.
- Menyimpan output ke file teks dengan nama dinamis.

## Sumber Feed

Crawler ini menggunakan feed berikut:

1. Phishing.Database (main)
2. Phishing.Database (mitchellkrogza)
3. Phishing Army Extended
4. URLhaus Phishing Tag
5. PhishTank CSV
6. PhishStats Recent

## Kebutuhan

- Python 3.8+
- Library Python:
  - `requests`

## Instalasi

1. Masuk ke folder proyek.
2. Install dependensi:

```bash
pip install requests
```

## Cara Menjalankan

Jalankan script:

```bash
python crawler.py
```

## Output

Script akan:

- Menampilkan jumlah URL TLD Indonesia dari setiap feed.
- Menampilkan daftar URL hasil gabungan (unik).
- Membuat file output seperti:

```text
phishing_125-data_tld_id_2026-01-05_14-30-22.txt
```

Format nama file:

```text
phishing_{jumlah_data}-data_tld_id_{YYYY-MM-DD_HH-MM-SS}.txt
```

## Cara Kerja Singkat

1. Ambil data dari tiap feed.
2. Parse isi feed sesuai tipenya (`txt`, `csv`, `json`).
3. Cek setiap URL apakah termasuk TLD Indonesia.
4. Gabungkan semua hasil.
5. Hapus duplikat, urutkan, lalu simpan ke file.

## Catatan

- Tidak semua feed selalu aktif atau bisa diakses setiap saat.
- Jika feed gagal diakses, script akan mencoba ulang otomatis.
- Jumlah data dapat berubah setiap kali dijalankan, tergantung kondisi feed real-time.

## Disclaimer

Data feed berasal dari pihak ketiga dan digunakan untuk kebutuhan riset, edukasi, serta analisis keamanan siber. Gunakan secara etis dan sesuai hukum yang berlaku.
