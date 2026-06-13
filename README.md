# Phishing TLD Indonesia Crawler

Crawler ini mengumpulkan data URL phishing dari beberapa sumber publik, lalu memfilter URL yang termasuk TLD Indonesia. Hasil akhirnya disimpan dalam bentuk bersih tanpa `http://` atau `https://`, agar sesuai dengan kebutuhan riset dan analisis lanjutan.

## Ringkasan

- Mengambil data dari beberapa feed phishing sekaligus.
- Mendukung format input `txt`, `csv`, dan `json`.
- Melakukan retry otomatis jika request gagal.
- Memfilter hanya URL dengan TLD Indonesia.
- Menyimpan hasil yang sudah dibersihkan tanpa protocol.
- Menghapus duplikasi dan mengurutkan hasil sebelum disimpan.

## Sumber Data

Crawler ini mengambil data dari sumber berikut:

1. Phishing.Database (main)
2. Phishing.Database (mitchellkrogza)
3. Phishing Army Extended
4. URLhaus Phishing Tag
5. PhishTank CSV
6. PhishStats Recent

## Referensi TLD Indonesia

Daftar TLD Indonesia diambil berdasarkan referensi domain yang tersedia di PANDI.id.

## Struktur Hasil

Output disimpan sebagai file `.txt` dengan nama otomatis yang berisi jumlah data dan timestamp.

Contoh nama file:

```text
phishing_{jumlah-data}-data_tld_id_{timestamp}.txt
```

Contoh bentuk URL hasil:

```text
example.com
login.bank.co.id
subdomain.domain.id
```

## Kebutuhan

- Python 3.8 atau lebih baru
- Library Python:
  - `requests`

## Instalasi

Masuk ke folder proyek, lalu install dependensi berikut:

```bash
pip install requests
```

## Cara Menjalankan

Jalankan script berikut:

```bash
python crawler.py
```

## Alur Kerja

1. Mengambil data dari setiap feed.
2. Membaca isi feed sesuai formatnya (`txt`, `csv`, atau `json`).
3. Memeriksa apakah URL termasuk TLD Indonesia.
4. Menggabungkan seluruh hasil.
5. Membersihkan URL agar tanpa protocol.
6. Menghapus duplikasi, mengurutkan hasil, lalu menyimpannya ke file.

## Catatan

- Tidak semua feed selalu aktif atau dapat diakses setiap saat.
- Jika request gagal, script akan mencoba ulang hingga tiga kali.
- Jumlah data dapat berubah setiap kali script dijalankan, tergantung kondisi feed saat itu.
- Karena hasil digunakan untuk riset, format output dibuat sederhana agar mudah diproses ulang.

## Disclaimer

Data berasal dari pihak ketiga dan digunakan untuk kebutuhan riset, edukasi, serta analisis keamanan siber. Gunakan secara etis dan sesuai hukum yang berlaku.
