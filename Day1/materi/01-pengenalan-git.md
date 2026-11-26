# Bab 1: Pengenalan Git & Version Control

## Tujuan Pembelajaran
- Memahami apa itu Version Control System (VCS)
- Mengetahui sejarah dan keunggulan Git
- Memahami cara kerja Git (snapshot, three states, workflow)

---

## 1. Apa itu Version Control?

**Version Control System (VCS)** adalah sistem yang mencatat perubahan pada file dari waktu ke waktu sehingga kita bisa melihat riwayat, kembali ke versi tertentu, dan berkolaborasi dengan aman.

![Version Control Lokal](https://git-scm.com/book/en/v2/images/local.png)

### Jenis Version Control

| Jenis | Deskripsi | Contoh | Kelebihan | Kekurangan |
|---|---|---|---|---|
| **Local VCS** | Database versi di komputer lokal | RCS | Sederhana | Risiko kehilangan data, tidak kolaboratif |
| **Centralized VCS (CVCS)** | Satu server pusat menyimpan semua versi | SVN, CVS, Perforce | Kolaborasi mudah, kontrol terpusat | Single point of failure |
| **Distributed VCS (DVCS)** | Setiap klien memiliki salinan penuh repository | Git, Mercurial | Cepat, aman, bisa offline | Kurva belajar awal |

![Centralized VCS](https://git-scm.com/book/en/v2/images/centralized.png)

![Distributed VCS](https://git-scm.com/book/en/v2/images/distributed.png)

---

## 2. Sejarah Singkat Git

- **2002-2005**: Kernel Linux menggunakan DVCS proprietary bernama BitKeeper.
- **2005**: Hubungan Linux community dengan BitKeeper berakhir.
- **2005**: Linus Torvalds mengembangkan Git dengan tujuan:
  - Kecepatan tinggi
  - Desain sederhana
  - Dukungan kuat untuk branching non-linear
  - Terdistribusi penuh
  - Mampu menangani proyek besar seperti Linux kernel secara efisien

> Git bukan singkatan. Linus pernah bercanda menyebutnya "the stupid content tracker".

---

## 3. Keunggulan Git

- **Cepat**: Hampir semua operasi lokal, tanpa latensi jaringan.
- **Distributed**: Setiap clone adalah backup penuh repository.
- **Integrity**: Semua objek diidentifikasi dengan hash SHA-1/SHA-256 (checksum).
- **Branching ringan**: Membuat dan berpindah branch sangat murah.
- **Staging area**: Kontrol presisi atas apa yang masuk ke commit.

---

## 4. Cara Kerja Git: Snapshot, Bukan Delta

VCS lain menyimpan perubahan sebagai daftar delta (perubahan file). Git menyimpan data sebagai **snapshot** dari seluruh file pada setiap commit. Jika file tidak berubah, Git hanya menyimpan referensi ke file sebelumnya.

![Snapshots](https://git-scm.com/book/en/v2/images/snapshots.png)

---

## 5. Three States di Git

File dalam Git berada di salah satu dari tiga keadaan utama:

| State | Lokasi | Deskripsi |
|---|---|---|
| **Modified** | Working Directory | File diubah tapi belum ditandai untuk commit |
| **Staged** | Staging Area (Index) | Perubahan ditandai akan masuk ke commit berikutnya |
| **Committed** | Repository (.git) | Data tersimpan aman di database Git |

![Three Areas](https://git-scm.com/book/en/v2/images/areas.png)

### Alur Kerja Dasar

1. **Modify** - ubah file di working directory.
2. **Stage** - pilih perubahan dengan `git add`.
3. **Commit** - simpan snapshot ke repository dengan `git commit`.

```text
Working Directory  --git add-->  Staging Area  --git commit-->  Repository
       ^                                                            |
       |------------------------ git checkout ----------------------|
```

---

## 6. Git vs GitHub

| | Git | GitHub |
|---|---|---|
| **Apa** | Software VCS terdistribusi | Platform hosting repository Git berbasis web |
| **Dijalankan di** | Lokal (CLI/GUI) | Cloud (website + API) |
| **Fungsi utama** | Tracking perubahan, branching, merging | Kolaborasi, PR, Issues, Actions, hosting |
| **Butuh internet?** | Tidak untuk operasi lokal | Ya |
| **Alternatif** | - | GitLab, Bitbucket, Gitea |

> Git bisa digunakan tanpa GitHub. GitHub membutuhkan Git (atau kompatibel) untuk mengelola repository.

---

## 7. Istilah Penting

| Istilah | Arti |
|---|---|
| **Repository (repo)** | Folder proyek yang dilacak Git, berisi folder `.git` |
| **Commit** | Snapshot perubahan yang disimpan dengan pesan |
| **Branch** | Pointer bergerak ke commit; jalur pengembangan terpisah |
| **HEAD** | Pointer ke commit/branch yang sedang aktif |
| **Remote** | Repository Git yang berada di server/lokasi lain |
| **Clone** | Salinan penuh repository remote ke lokal |
| **Merge** | Menggabungkan perubahan dari branch lain |
| **Pull Request** | Permintaan untuk menggabungkan perubahan di platform seperti GitHub |

---

## Ringkasan

- VCS membantu melacak perubahan dan kolaborasi.
- Git adalah DVCS: cepat, terdistribusi, aman, dan mendukung branching kuat.
- Tiga area Git: Working Directory, Staging Area, Repository.
- Git adalah tool-nya; GitHub adalah platform kolaborasinya.

## Latihan

1. Jelaskan perbedaan CVCS dan DVCS dengan contoh.
2. Sebutkan tiga state file di Git dan perintah yang memindahkan antar state.
3. Apa bedanya Git dan GitHub?

---

**Selanjutnya:** [Bab 2 - Instalasi & Konfigurasi Awal](02-instalasi-konfigurasi.md)
