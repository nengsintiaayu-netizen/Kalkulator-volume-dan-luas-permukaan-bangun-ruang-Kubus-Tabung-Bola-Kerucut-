# Kalkulator Volume dan Luas Permukaan Bangun Ruang

Program Python sederhana berbasis terminal untuk menghitung **volume** dan **luas permukaan** empat bangun ruang.

## Bangun Ruang yang Didukung

| No | Bangun Ruang | Input | Rumus Volume | Rumus Luas Permukaan |
|----|--------------|-------|--------------|----------------------|
| 1 | Kubus | sisi (s) | s³ | 6s² |
| 2 | Tabung | jari-jari (r), tinggi (t) | πr²t | 2πr(r + t) |
| 3 | Bola | jari-jari (r) | 4/3 πr³ | 4πr² |
| 4 | Kerucut | jari-jari (r), tinggi (t) | 1/3 πr²t | πr(r + s), dengan s = √(r² + t²) |

## Kebutuhan

- Python 3.8 atau lebih baru
- Tidak ada library tambahan (hanya memakai modul bawaan `math`)

## Cara Menjalankan

1. Pastikan Python sudah terpasang:
   ```bash
   python --version
   ```
2. (Opsional) Install dependensi — tidak ada yang perlu dipasang, tapi perintah ini tetap aman dijalankan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan program:
   ```bash
   python app.py
   ```

## Contoh Penggunaan

```
======================================
 KALKULATOR VOLUME DAN LUAS PERMUKAAN
======================================
1. Kubus
2. Tabung
3. Bola
4. Kerucut

Pilih bangun ruang (1-4): 1

--- KUBUS ---
Masukkan panjang sisi: 3
Volume kubus = 27.0
Luas permukaan kubus = 54.0

======================================
       PERHITUNGAN SELESAI
======================================
```

## Struktur File

```
├── app.py            # Program utama
├── requirements.txt  # Daftar dependensi (kosong, hanya modul bawaan)
└── README.md         # Dokumentasi
```
