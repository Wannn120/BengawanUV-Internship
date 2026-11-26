# Bab 3: Dasar-dasar Git

## Tujuan Pembelajaran
- Membuat repository dan memahami siklus hidup file
- Menggunakan `add`, `commit`, `status`, `log`, `diff`
- Mengabaikan file dengan `.gitignore`
- Membatalkan perubahan dengan aman

---

## 1. Membuat Repository

### Init Repository Baru

```bash
mkdir proyek-saya
cd proyek-saya
git init
```

Perintah ini membuat folder tersembunyi `.git` yang berisi seluruh database Git.

### Clone Repository yang Ada

```bash
git clone https://github.com/user/repo.git
git clone https://github.com/user/repo.git nama-folder-lokal
```

---

## 2. Siklus Hidup File

![Lifecycle File](https://git-scm.com/book/en/v2/images/lifecycle.png)

| Status | Keterangan |
|---|---|
| **Untracked** | File baru, belum dikenal Git |
| **Unmodified** | File dilacak, belum berubah sejak commit terakhir |
| **Modified** | File dilacak, sudah diubah |
| **Staged** | Perubahan siap masuk commit berikutnya |

---

## 3. Perintah Dasar

### `git status` - Cek Status

```bash
git status
git status -s   # format singkat
```

Format singkat: `??` untracked, `A` staged baru, `M` modified, `D` deleted. Kolom kiri = staging area, kanan = working directory.

### `git add` - Stage Perubahan

```bash
git add file.txt            # stage satu file
git add src/                # stage satu folder
git add .                   # stage semua perubahan di direktori saat ini
git add -p                  # stage interaktif per hunk
```

> `git add` menandai snapshot file untuk commit berikutnya. Jika file diubah lagi setelah di-add, perubahan baru itu belum staged.

### `git commit` - Simpan Snapshot

```bash
git commit -m "feat: tambah halaman login"
git commit                  # buka editor untuk pesan panjang
git commit -am "fix: perbaiki typo"  # add+commit untuk file yang sudah tracked
```

Pesan commit yang baik:
- Singkat, jelas, imperatif: "Tambah validasi email"
- Baris pertama <= 50-72 karakter
- Jelaskan *apa* dan *mengapa*, bukan *bagaimana*

### `git log` - Riwayat Commit

```bash
git log
git log --oneline
git log --oneline --graph --decorate --all
git log -n 5
git log --since="2 weeks ago"
git log --author="Nama"
git log -- path/to/file
git log -p                  # tampilkan diff tiap commit
```

### `git diff` - Lihat Perubahan

```bash
git diff                    # modified vs staged (belum di-add)
git diff --staged           # staged vs commit terakhir
git diff HEAD               # semua perubahan vs commit terakhir
git diff main..feature      # perbedaan antar branch
```

### `git rm` dan `git mv`

```bash
git rm file.txt             # hapus file dari working dir dan stage penghapusan
git rm --cached file.txt    # hapus dari tracking, tapi simpan file di disk
git mv lama.txt baru.txt    # rename/move file
```

---

## 4. .gitignore

File `.gitignore` memberitahu Git file/folder mana yang tidak perlu dilacak.

```gitignore
# Dependencies
node_modules/
vendor/

# Build output
dist/
build/
*.exe
*.dll

# Environment & secrets
.env
.env.local
*.pem

# IDE
.vscode/
.idea/

# OS
Thumbs.db
.DS_Store

# Logs
*.log
logs/
```

Aturan pola:
- `*.log` - semua file .log
- `build/` - folder build
- `/TODO` - hanya TODO di root repo
- `doc/**/*.pdf` - semua PDF di bawah doc/
- `!penting.log` - pengecualian (jangan abaikan)

> Tambahkan `.gitignore` sebelum commit pertama. Untuk file yang sudah terlanjur tracked, gunakan `git rm --cached`.

Template siap pakai: [github.com/github/gitignore](https://github.com/github/gitignore)

---

## 5. Membatalkan Perubahan

| Situasi | Perintah | Catatan |
|---|---|---|
| Ubah pesan commit terakhir | `git commit --amend -m "pesan baru"` | Jangan amend commit yang sudah dipush |
| Tambah file ke commit terakhir | `git add file` lalu `git commit --amend --no-edit` | Mengubah hash commit |
| Unstage file | `git restore --staged file.txt` | File tetap modified |
| Buang perubahan working dir | `git restore file.txt` | **Destruktif** - perubahan hilang |
| Unstage (cara lama) | `git reset HEAD file.txt` | Masih umum dipakai |

> Hati-hati dengan perintah yang destruktif. Jika ragu, buat branch/cadangan dulu.

---

## 6. Melihat Objek Git

```bash
git show                    # detail commit terakhir
git show <commit-hash>      # detail commit tertentu
git blame file.txt          # siapa mengubah baris mana
```

---

## Ringkasan

- Siklus: Untracked/Modified -> Staged (`git add`) -> Committed (`git commit`).
- Gunakan `status`, `diff`, `log` untuk memahami keadaan repo.
- `.gitignore` mencegah file yang tidak perlu masuk repository.
- `restore` dan `amend` membantu memperbaiki kesalahan; pahami efeknya.

## Latihan

1. Buat repo baru, tambahkan 2 file, stage, dan commit.
2. Ubah satu file, lihat bedanya dengan `git diff`, lalu commit.
3. Buat `.gitignore` untuk mengabaikan `*.log` dan folder `temp/`.
4. Coba unstage file dengan `git restore --staged`.

---

**Sebelumnya:** [Bab 2 - Instalasi & Konfigurasi](02-instalasi-konfigurasi.md) | **Selanjutnya:** [Bab 4 - Branching & Merging](04-branching-merging.md)
