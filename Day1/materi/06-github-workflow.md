# Bab 6: GitHub Workflow

## Tujuan Pembelajaran
- Memahami alur kolaborasi di GitHub
- Membuat dan mengelola Issue serta Pull Request
- Melakukan code review dan menangani merge
- Memahami fork, protections, dan praktik kolaborasi

---

## 1. GitHub dalam Alur Kerja Tim

GitHub adalah platform kolaborasi di atas Git. Fitur utamanya:

| Fitur | Fungsi |
|---|---|
| **Repository** | Hosting kode dan riwayat Git |
| **Issue** | Pelacakan bug, fitur, tugas |
| **Pull Request (PR)** | Usulan perubahan kode + diskusi + review |
| **Actions** | CI/CD dan otomasi |
| **Projects** | Manajemen pekerjaan (kanban/table) |
| **Wiki / Pages** | Dokumentasi dan situs statis |
| **Code Review** | Komentar, approval, request changes |

---

## 2. Issue

Issue digunakan untuk melacak pekerjaan, bug, atau ide.

### Praktik Baik Issue

- Judul jelas dan spesifik.
- Deskripsi: konteks, langkah reproduksi (bug), perilaku yang diharapkan, screenshot/log.
- Gunakan **labels** (`bug`, `enhancement`, `docs`).
- Gunakan **assignees** dan **milestone**.
- Tautkan ke PR dengan keyword: `Closes #12`, `Fixes #12`.

### Contoh Template Issue (Bug)

```markdown
## Deskripsi
Login gagal saat password mengandung karakter khusus.

## Langkah Reproduksi
1. Buka halaman login
2. Masukkan password `P@ss!word`
3. Klik Login

## Perilaku yang Diharapkan
Login berhasil.

## Lingkungan
- OS: Windows 11
- Browser: Chrome 120
```

---

## 3. Pull Request (PR)

PR adalah permintaan untuk menggabungkan perubahan dari satu branch ke branch lain.

### Alur PR

1. Buat branch dari `main`.
2. Commit perubahan.
3. Push branch ke GitHub.
4. Buka PR.
5. Diskusi dan code review.
6. Perbaiki berdasarkan feedback.
7. Merge PR.
8. Hapus branch.

```bash
git switch -c fitur/profil
# ... edit ...
git add .
git commit -m "feat: tambah halaman profil"
git push -u origin fitur/profil
# buka PR di GitHub atau: gh pr create
```

### Anatomi PR yang Baik

- **Judul**: ringkas, menjelaskan perubahan.
- **Deskripsi**: apa, mengapa, cara uji, screenshot (jika UI).
- **Link issue**: `Closes #45`.
- **Ukuran kecil**: lebih mudah direview.
- **CI hijau**: semua test/lint lulus.

### Contoh Deskripsi PR

```markdown
## Ringkasan
Menambahkan halaman profil pengguna.

## Perubahan
- Menambah komponen ProfilePage
- Menambah endpoint GET /api/profile
- Menambah test unit

## Cara Uji
1. Jalankan `npm test`
2. Buka /profile setelah login

Closes #45
```

---

## 4. Code Review

### Sebagai Author
- Jelaskan konteks perubahan.
- Responsif terhadap komentar.
- Jangan defensif; fokus pada kualitas kode.

### Sebagai Reviewer
- Periksa kebenaran, kejelasan, keamanan, performa, dan test.
- Beri komentar spesifik dan konstruktif.
- Gunakan: **Comment**, **Approve**, atau **Request changes**.

### Status Review

| Status | Arti |
|---|---|
| **Comment** | Masukan tanpa blokir merge |
| **Approve** | Perubahan disetujui |
| **Request changes** | Harus diperbaiki sebelum merge |

---

## 5. Strategi Merge di GitHub

| Strategi | Hasil | Kapan dipakai |
|---|---|---|
| **Merge commit** | Semua commit + merge commit | Pertahankan riwayat lengkap |
| **Squash and merge** | Gabung jadi 1 commit di main | PR dengan banyak commit kecil/WIP |
| **Rebase and merge** | Commit diterapkan ulang di atas main | Riwayat linear tanpa merge commit |

Pilih sesuai kebijakan tim. Banyak tim memilih **squash** untuk menjaga riwayat `main` bersih.

---

## 6. Fork Workflow

Digunakan saat Anda tidak punya akses tulis ke repo utama (umum di open source).

1. **Fork** repo ke akun Anda.
2. **Clone** fork Anda.
3. Tambah remote `upstream` ke repo asli.
4. Buat branch fitur, commit, push ke fork.
5. Buka PR dari fork ke repo upstream.
6. Sinkronkan fork secara berkala.

```bash
git remote add upstream https://github.com/original/repo.git
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

---

## 7. Branch Protection (Best Practice)

Atur di **Settings > Branches > Branch protection rules** untuk `main`:
- Require pull request before merging
- Require approvals (minimal 1-2 reviewer)
- Require status checks to pass (CI)
- Require branch to be up to date
- Restrict who can push

---

## 8. GitHub Actions (Sekilas)

GitHub Actions menjalankan workflow otomatis saat event terjadi (push, PR, schedule).

Contoh `.github/workflows/ci.yml`:

```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - run: npm ci
      - run: npm test
```

---

## Ringkasan

- Issue melacak pekerjaan; PR mengusulkan dan mereview perubahan kode.
- Tulis PR kecil, jelas, terhubung ke issue, dan pastikan CI lulus.
- Pilih strategi merge sesuai kebijakan tim.
- Fork workflow umum untuk kontribusi open source.

## Latihan

1. Buat issue dengan deskripsi lengkap dan label.
2. Buat branch, commit, push, dan buka PR yang menutup issue tersebut.
3. Lakukan review PR teman: beri comment dan approve/request changes.

---

**Sebelumnya:** [Bab 5 - Remote Repository](05-remote-repository.md) | **Selanjutnya:** [Bab 7 - GitHub CLI](07-github-cli.md)
