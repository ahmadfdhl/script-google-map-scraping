# Google Maps Scraper (Mie Gacoan example)

Singkat: skrip Python untuk mengambil ulasan dari halaman Google Maps menggunakan Selenium (Firefox).

Fitur utama:
- Scraping nama tempat, user, review, rating
- Simpan hasil ke CSV (`ulasan_gacoan.csv`)
- Konfigurasi URL dan jumlah pengambilan di `main.py`

Persyaratan
- Python 3.8+
- Firefox browser
- geckodriver (di PATH)
- Paket Python: selenium, pandas

Instalasi cepat (Linux)
- Buat virtualenv dan aktifkan:
    python3 -m venv .venv
    source .venv/bin/activate
- Pasang dependensi:
    pip install selenium pandas
- Pasang geckodriver (contoh apt):
    sudo apt install firefox-geckodriver
  atau unduh dari https://github.com/mozilla/geckodriver/releases dan tar ke /usr/local/bin

Konfigurasi
- Buka `main.py`
  - Ubah `maps_url_setting` ke URL Google Maps yang ingin discrape
  - Ubah `take_setting` untuk jumlah ulasan yang diinginkan
- Jika ingin headless, tambahkan opsi:
    options.headless = True
  atau:
    options.add_argument('--headless')

Menjalankan
- Dari direktori proyek:
    python3 main.py
- Output: `ulasan_gacoan.csv` di folder proyek

Catatan penting
- Pastikan geckodriver kompatibel dengan versi Firefox.
- Hindari scraping berlebihan; patuhi ketentuan layanan Google.
- Jika layout Google Maps berubah, selector di `main.py` (kelas CSS/XPath) mungkin perlu disesuaikan.

Troubleshooting singkat
- Error driver not found -> pastikan geckodriver ada di PATH
- Elemen tidak ditemukan -> tambahkan `time.sleep()` lebih lama atau periksa selector
- Hasil kosong -> cek bahwa URL memuat reviews dan skrip membuka dialog "Ulasan lainnya"

File yang mungkin ingin di-.gitignore
- .venv/, ulasan_gacoan.csv, geckodriver*, *.log, __pycache__/

Lisensi
- Bebas untuk penggunaan pribadi/eksperimen. Sesuaikan lisensi jika diperlukan.