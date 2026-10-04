# Tugas GenAI - Template Mahasiswa

## Cara mendapatkan repo Anda sendiri dari template ini

**Jangan kerjakan langsung di repo template ini.** Anda harus membuat salinan
repo ini dulu, lalu bekerja di salinan Anda sendiri. Begini caranya:

1. Pastikan Anda sudah login GitHub dan sudah di-invite jadi anggota organisasi
   `AI-IF-TelU` (cek email/notifikasi GitHub Anda, klik accept kalau belum).
2. Buka halaman repo ini: **https://github.com/AI-IF-TelU/genai-assignment-template**
3. Klik tombol hijau **`Use this template`** di kanan atas, lalu pilih
   **`Create a new repository`**.
4. Di form yang muncul:
   - **Owner**: pilih `AI-IF-TelU` (organisasi), **bukan** akun pribadi Anda.
   - **Repository name**: ikuti format yang diminta dosen (tanyakan ke dosen
     kalau belum diumumkan, misalnya `NIM-nama-genai`).
   - **Visibility**: pilih **Private**.
   - Klik **Create repository**.
5. Repo baru akan muncul di `https://github.com/AI-IF-TelU/<nama-repo-Anda>`.
   **Inilah repo Anda** - dosen menilai langsung dari isi repo ini, jadi semua
   pekerjaan (semua tugas, Task 1/2/3/dst) dikerjakan dan di-push ke repo ini,
   bukan ke repo template.

Kalau tombol `Use this template` tidak muncul atau Anda tidak bisa membuka
repo ini sama sekali, kemungkinan Anda belum di-invite atau undangannya belum
di-accept - hubungi dosen, jangan coba akses lewat cara lain.

## Daftar tugas

Repo hasil `Use this template` Anda berisi beberapa folder tugas. Kerjakan
sesuai yang diumumkan dosen (biasanya satu per satu, tidak sekaligus):

| Folder | Tugas |
|---|---|
| `assignment-01-convnet/` | Task 1 - ConvNet (PyTorch, CIFAR-10) |
| `assignment-02-autoregressive/` | Task 2 - Char-LSTM, PixelRNN, PixelCNN (PyTorch) |
| `assignment-03-network-viz/` | Task 3 - Saliency Maps, Class Visualization, Fooling Images (SqueezeNet) + RNN Hidden Activation (DistilBERT) |

## Langkah mengerjakan tiap tugas

Lakukan ini di **repo Anda sendiri** (hasil `Use this template`), bukan di
repo template.

1. Buka `<folder-tugas>/student_template.ipynb` **dari repo Anda** di Google
   Colab: *File -> Open notebook -> GitHub*, cari repo Anda (bukan
   `genai-assignment-template`) - atau clone repo Anda lalu upload manual
   file `.ipynb`-nya ke Colab.
2. Kerjakan semua cell bertanda `EXERCISE`:
   - Isi `NIM` dan `Nama` (`Nama = "Budi"`, NIM tanpa tanda kutip), bukan `??`.
   - Ganti **semua** `??`. Tidak boleh tersisa satu pun.
   - **Jangan menghapus/mengubah cell yang diberi komentar "JANGAN diubah"**
     (cell seed, misalnya `AUTOGRADESEED01`/`02`/`03`) - cell ini menghitung
     parameter unik dari NIM Anda dan dipakai untuk mengecek keaslian jawaban
     Anda. Lihat tabel di bawah untuk tahu apa yang dipersonalisasi di tiap
     tugas.
   - Jangan menghapus/menambah/memindah cell exercise lain, dan jangan ubah
     id cell (jangan copy-paste ulang cell dari notebook lain atau dari
     teman).
3. Jalankan seluruh notebook di Colab (*Runtime -> Run all*) dan pastikan
   tidak ada error. Target akurasi/loss ada di masing-masing cell
   `EXPECTED OUTPUT` di notebook (informasi saja, bukan patokan lulus/gagal
   otomatis di sini).
4. **Simpan/unduh notebook dari Colab** (*File -> Download -> Download
   .ipynb*), dengan output hasil eksekusi tetap tersimpan di dalamnya (jangan
   "Clear all outputs" sebelum mengunduh).
5. **Push file itu ke repo Anda sendiri**, menimpa
   `<folder-tugas>/student_template.ipynb` (lewat GitHub web UI *Add file ->
   Upload files*, atau `git add` / `commit` / `push` dari lokal kalau sudah
   terbiasa pakai git). Ini yang jadi pengumpulan Anda - tidak ada langkah
   submit terpisah.
6. Push memicu cek otomatis (tab **Actions** di repo Anda) yang **hanya
   mengecek struktur per folder tugas** (placeholder terisi, cell tidak
   terhapus) - bukan nilai akhir. Kalau gagal (tanda silang merah), klik run
   yang gagal untuk baca pesan errornya, perbaiki, lalu push lagi sebelum
   tenggat.
7. Nilai/umpan balik akurasi/loss dan hasil akhir diberikan dosen lewat
   penilaian batch terpisah setelah tenggat, **bukan** otomatis dari tab
   Actions (centang hijau di Actions cuma berarti struktur notebook sudah
   benar, bukan nilai Anda bagus). Tunggu pengumuman dosen soal cara melihat
   hasil.

### Apa yang dipersonalisasi per NIM di tiap tugas

| Tugas | Cell seed | Yang dipersonalisasi |
|---|---|---|
| Task 1 | `AUTOGRADESEED01` | `channel_1`/`channel_2` di Part 4.2 |
| Task 2 | `AUTOGRADESEED02` | `embedding_dim`/`hidden_dim` di Part 1 (Char-LSTM) |
| Task 3 | `AUTOGRADESEED03` | `TARGET_CLASS_ID` di Part 4 (Fooling Images) - kelas ImageNet yang wajib Anda jadikan target |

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
