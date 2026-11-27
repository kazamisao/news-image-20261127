[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kazamisao/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kazamisao/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# Keputusan Hari Ini — news-image-20261127

Satu gambar yang merangkum berita dunia Jumat, 27 November 2026, digambar sebagai papan keputusan redaksi: setiap berita adalah kartu yang ditimbang, dipilih, lalu ditempel pada hari itu juga. Konsep ini memenangkan gerbang diferensiasi panel penasihat (Sol 44/50 buta, DeepSeek 43/50 buta — keduanya memilih konsep yang sama dari tiga kandidat).

## Isi gambar

Sepuluh berita terverifikasi lintas minimal dua media pada 27 November 2026, antara lain: persetujuan FCC untuk konstelasi pusat data orbit SpaceX, janji dua saham SpaceX per anak AS, kisruh drone Iran di Kuwait, kebakaran kapal tanker di Giza, kenaikan suku bunga Bank of Korea ke 3,25%, status CreditWatch Negative untuk Nvidia dari S&P, perdagangan AS yang tipis seusai Thanksgiving, serangan Houthi ke Jazan, banjir tambang emas di Indonesia, dan migrasi bersih Inggris terendah sejak 1997.

## Cara kerja

- `draw.py` merender `entry.png` dari nol (Pillow, supersampling) — papan keputusan dengan kartu-kartu berita, cap tanggal, dan palet koran pagi.
- `main.py` (Python standar murni, tanpa dependensi) menyalin `entry.png` ke `$MAKEFUN_OUTPUT_DIR/entry.png`, sesuai kontrak grader make.fun yang berjalan dalam mode terisolasi pada repo baca-saja.

## Menjalankan

```sh
python3 draw.py    # menghasilkan entry.png
python3 main.py    # menyalin entry.png ke $MAKEFUN_OUTPUT_DIR
```

## Lisensi

MIT — lihat `LICENSE`.

## Catatan verifikasi

Setiap judul dalam gambar dicek silang ke minimal dua media independen pada hari yang sama sebelum digambar. Satu kandidat andalan — kabar persetujuan FCC atas satu juta satelit SpaceX — dikeluarkan dari posisi utama setelah penelusuran ulang menunjukkan peristiwanya bertanggal 25 November, bukan 27 November; papan keputusan hanya memuat berita yang benar-benar terjadi pada 27 November 2026.
