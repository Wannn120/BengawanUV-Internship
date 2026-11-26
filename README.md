# BengawanUV Learning Materials

Repository ini berisi materi pembelajaran harian (**Day 1, Day 2, dst.**) dalam format Markdown dan web statis interaktif.

## Portal Web

Buka [index.html](index.html) di browser untuk portal utama. Dari portal ini, kamu bisa memilih **Day 1**, **Day 2**, dan Day berikutnya.

## Struktur Repo

Rencana struktur repo ini menggunakan **satu repository** dengan **satu branch per Day** agar materi tiap hari terpisah rapi, tetapi tetap berada dalam repo yang sama.

| Branch | Folder / Konten | Status | Deskripsi |
|---|---|---|---|
| `day-1` | `Day1/` | Tersedia | Git & GitHub CLI: konsep version control, workflow Git, remote, GitHub, dan GitHub CLI |
| `day-2` | `Day2/` | Tersedia | Python Dasar: sintaks, tipe data, kontrol alur, fungsi, stack/queue, modularitas |

> Tambahkan baris baru di tabel ini setiap kali ada materi Day berikutnya.

## Konvensi Branch

- **Nama branch:** `day-1`, `day-2`, `day-3`, dst.
- **Isi branch:** materi untuk Day terkait (folder `DayX/` beserta `materi/`, `web/`, `README.md`, dan `.gitignore`).
- **Branch utama (`main`/`master`):** dapat digunakan sebagai indeks/root repo yang menjelaskan daftar Day dan branch terkait.

## Struktur Folder per Day

Setiap Day mengikuti pola yang sama:

```text
BengawanUV/
├── .gitignore
├── README.md
├── index.html              # portal utama ke semua Day
├── Day1/
│   ├── README.md
│   ├── materi/
│   │   └── *.md
│   └── web/
│       ├── index.html
│       ├── assets/
│       └── *.html
└── Day2/
    ├── README.md
    ├── materi/
    │   └── *.md
    └── web/
        ├── index.html
        ├── assets/
        └── *.html
```

## Cara Menambah Day Baru

1. Buat branch baru, misalnya `day-3`.
2. Tambahkan folder `Day3/` dengan struktur `materi/` dan `web/`.
3. Salin pola `.gitignore` dan `README.md` dari Day sebelumnya, lalu sesuaikan isinya.
4. Perbarui tabel daftar Day di README root (branch utama).
5. Commit perubahan di branch Day yang sesuai.

## Catatan

- Saat ini penataan ini hanya **pengaturan file**, belum termasuk aksi Git (init/branch/commit/push).
- Folder [Day1](Day1/) sudah memiliki `.git` internal dari riwayat sebelumnya; saat menjadikan `BengawanUV` sebagai satu repo, pastikan folder `.git` internal tersebut ditangani sesuai kebutuhan agar tidak menjadi nested repository yang tidak diinginkan.
- Buka [index.html](index.html) untuk portal utama, atau `web/index.html` di masing-masing Day untuk melihat materi Day secara langsung.

