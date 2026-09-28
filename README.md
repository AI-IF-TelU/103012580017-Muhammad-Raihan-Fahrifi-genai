# Tugas GenAI - Repo Mahasiswa

Repo ini dibuat khusus untuk Anda dari template tugas. **Repo ini adalah pengumpulan
Anda** - dosen menilai langsung dari isi repo ini, jadi jangan hapus/ubah struktur di
luar yang diminta.

Ada 2 folder tugas di repo ini. Kerjakan sesuai yang diumumkan dosen (biasanya satu per
satu, tidak sekaligus):

- `assignment-01-convnet/` - Task 1: ConvNet (PyTorch, CIFAR-10)
- `assignment-02-autoregressive/` - Task 2: Char-LSTM, PixelRNN, PixelCNN (PyTorch)

## Langkah kerja (berlaku untuk tugas manapun yang sedang dikerjakan)

1. Buka `<folder-tugas>/student_template.ipynb` di Google Colab:
   *File -> Open notebook -> GitHub*, cari repo ini (atau clone repo ini lalu upload
   manual file `.ipynb`-nya ke Colab).
2. Kerjakan semua cell bertanda `EXERCISE`:
   - Isi `NIM` dan `Nama` (`Nama = "Budi"`, NIM tanpa tanda kutip), bukan `??`.
   - Ganti **semua** `??`. Tidak boleh tersisa satu pun.
   - **Jangan menghapus/mengubah cell yang diberi komentar "JANGAN diubah"** (cell
     seed, misalnya `AUTOGRADESEED01`/`AUTOGRADESEED02`) - cell ini menghitung
     parameter unik dari NIM Anda dan dipakai untuk mengecek keaslian jawaban Anda.
   - Jangan menghapus/menambah/memindah cell exercise lain, dan jangan mengubah id
     cell (jangan copy-paste ulang cell dari notebook lain atau dari teman).
3. Jalankan seluruh notebook di Colab (*Runtime -> Run all*) dan pastikan tidak ada
   error. Target akurasi/loss ada di masing-masing cell `EXPECTED OUTPUT` di notebook
   (informasi saja, bukan patokan lulus/gagal otomatis di sini).
4. **Simpan/unduh notebook dari Colab** (*File -> Download -> Download .ipynb*),
   dengan output hasil eksekusi tetap tersimpan di dalamnya (jangan "Clear all
   outputs" sebelum mengunduh).
5. **Push file itu ke repo ini**, menimpa `<folder-tugas>/student_template.ipynb`
   (lewat GitHub web UI *Add file -> Upload files*, atau `git add` / `commit` /
   `push` dari lokal jika familiar dengan git). Ini yang jadi pengumpulan Anda.
6. Push memicu cek otomatis (*Actions* tab di repo ini) yang **hanya mengecek
   struktur per folder tugas** (placeholder terisi, cell tidak terhapus) - bukan
   nilai akhir. Kalau gagal, baca pesan errornya, perbaiki, lalu push lagi sebelum
   tenggat.
7. Nilai/umpan balik akurasi/loss dan hasil akhir diberikan dosen lewat penilaian
   batch terpisah setelah tenggat, bukan otomatis dari tab Actions. Tunggu
   pengumuman dosen soal cara melihat hasil.

## Penyebab gagal cek struktur yang umum

| Pesan | Arti |
|---|---|
| `Masih ada placeholder '??'` | Ada `??` yang belum diganti |
| `Cell exercise berikut hilang/terhapus` | Cell exercise terhapus/id berubah; ambil ulang dari template, jangan copy-paste manual dari notebook lain |
| `NIM belum diisi` / `Nama belum diisi` | Isi cell identitas dengan benar |
| `Cell identitas tidak ditemukan` | Cell NIM/Nama terhapus |

## Aturan penggunaan AI

Ikuti aturan yang diumumkan dosen di kelas/LMS soal penggunaan AI (ChatGPT/Claude/dll)
untuk tugas ini. Kalau diizinkan dengan syarat (misal wajib mencatat prompt), penuhi
syarat tersebut.
