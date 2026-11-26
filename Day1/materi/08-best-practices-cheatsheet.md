# Bab 8: Best Practices & Cheatsheet

## Tujuan Pembelajaran
- Menerapkan praktik baik dalam penggunaan Git sehari-hari
- Menggunakan pesan commit yang jelas dan konsisten
- Memiliki referensi cepat perintah Git dan GitHub CLI

---

## 1. Best Practices Git

### Commit
- **Commit kecil dan atomik**: satu commit = satu perubahan logis.
- **Jangan commit secrets**: API key, password, `.env` - gunakan `.gitignore` dan secret manager.
- **Jangan commit file build/dependency**: `node_modules`, `dist`, binary besar.
- **Review sebelum commit**: `git status`, `git diff --staged`.

### Branch
- Buat branch per fitur/bugfix: `fitur/login`, `fix/typo-readme`.
- Jaga branch tetap pendek umur; sering sinkronkan dengan `main`.
- Hapus branch setelah merge.

### Kolaborasi
- Pull/update sebelum mulai kerja.
- Gunakan PR untuk semua perubahan ke `main`.
- Tulis deskripsi PR yang jelas dan tautkan issue.
- Resolve konflik dengan hati-hati; jangan asal pilih "ours/theirs".

### Keamanan
- Aktifkan 2FA di GitHub.
- Gunakan SSH atau credential manager.
- Tinjau dependency dan secret scanning.
- Jangan `git push --force` ke branch bersama (gunakan `--force-with-lease` jika benar-benar perlu).

---

## 2. Conventional Commits (Rekomendasi)

Format:

```text
<type>(<scope>): <subject>

<body opsional>

<footer opsional>
```

Tipe umum:

| Type | Kegunaan |
|---|---|
| `feat` | Fitur baru |
| `fix` | Perbaikan bug |
| `docs` | Dokumentasi |
| `style` | Format, tanpa mengubah logika |
| `refactor` | Refactor tanpa ubah perilaku |
| `test` | Tambah/perbaiki test |
| `chore` | Maintenance, dependency, config |
| `ci` | Perubahan CI/CD |

Contoh:

```text
feat(auth): tambah login dengan Google

Menambahkan OAuth2 flow untuk Google Sign-In.
Closes #42
```

---

## 3. Cheatsheet Git

### Setup & Config

```bash
git config --global user.name "Nama"
git config --global user.email "email@contoh.com"
git config --list --show-origin
```

### Buat / Clone

```bash
git init
git clone <url>
```

### Perubahan Harian

```bash
git status
git add <file>
git add .
git commit -m "pesan"
git diff
git diff --staged
git log --oneline --graph --decorate --all
```

### Branch & Merge

```bash
git branch
git switch -c fitur-x
git switch main
git merge fitur-x
git branch -d fitur-x
```

### Remote

```bash
git remote -v
git remote add origin <url>
git fetch origin
git pull
git push -u origin main
```

### Undo / Recovery

```bash
git restore <file>                 # buang perubahan working dir
git restore --staged <file>        # unstage
git commit --amend                 # ubah commit terakhir (belum dipush)
git revert <commit>                # buat commit pembalik (aman untuk publik)
git reset --soft HEAD~1            # undo commit, simpan perubahan staged
git reset --mixed HEAD~1           # undo commit, simpan perubahan unstaged
git reflog                         # lihat riwayat HEAD untuk recovery
```

> `reset --hard` menghapus perubahan. Gunakan sangat hati-hati.

### Stash & Tag

```bash
git stash
git stash pop
git tag -a v1.0.0 -m "Rilis 1.0.0"
git push origin --tags
```

---

## 4. Cheatsheet GitHub CLI (`gh`)

### Auth & Config

```bash
gh auth login
gh auth status
gh config set editor "code --wait"
```

### Repo

```bash
gh repo create
gh repo clone owner/repo
gh repo view --web
gh repo fork owner/repo --clone
```

### Issue

```bash
gh issue list
gh issue create --title "..." --body "..."
gh issue view 123
gh issue close 123
```

### Pull Request

```bash
gh pr create --fill
gh pr list
gh pr view 45 --web
gh pr checkout 45
gh pr checks 45
gh pr review 45 --approve
gh pr merge 45 --squash --delete-branch
```

### Actions

```bash
gh workflow list
gh run list
gh run view <id> --log
gh run watch <id>
```

### Lainnya

```bash
gh api user
gh alias set co 'pr checkout'
gh release create v1.0.0
gh search repos "kata kunci"
```

---

## 5. Alur Kerja Ringkas (End-to-End)

```bash
# mulai
gh repo clone owner/repo
cd repo
git switch -c fitur/x

# kerja
# ... edit files ...
git add .
git commit -m "feat: implement X"
git push -u origin fitur/x

# PR
gh pr create --fill --base main
gh pr checks
gh pr merge --squash --delete-branch

# bersih
git switch main
git pull
git branch -d fitur/x
```

---

## 6. Troubleshooting Umum

| Masalah | Penyebab Umum | Solusi |
|---|---|---|
| `fatal: not a git repository` | Bukan di dalam repo | `git init` atau `cd` ke repo |
| Push ditolak (non-fast-forward) | Remote punya commit baru | `git pull --rebase`, selesaikan konflik, push |
| Merge conflict | Perubahan bentrok | Edit file, `git add`, `git commit` |
| Salah commit ke branch | Lupa buat branch | `git switch -c branch-baru`, reset branch lama |
| Commit file rahasia | `.env` terlanjur commit | Hapus dari tracking, rotate secret, bersihkan riwayat jika perlu |
| `gh` tidak autentikasi | Token belum ada/expired | `gh auth login` / `gh auth refresh` |

---

## 7. Sumber Belajar Lanjutan

- [Pro Git Book](https://git-scm.com/book/en/v2) - referensi lengkap gratis
- [Git Reference](https://git-scm.com/docs)
- [GitHub Skills](https://skills.github.com/)
- [GitHub CLI Manual](https://cli.github.com/manual/)
- [GitHub Docs](https://docs.github.com/)
- [Oh My Git!](https://ohmygit.org/) - game belajar Git
- [Learn Git Branching](https://learngitbranching.js.org/) - visual interaktif

---

## Ringkasan

- Commit kecil, pesan jelas, branch pendek, PR teratur.
- Pahami perbedaan undo: `restore`, `revert`, `reset`, `reflog`.
- `gh` mempercepat workflow GitHub dari terminal.

---

**Sebelumnya:** [Bab 7 - GitHub CLI](07-github-cli.md) | **Kembali ke Index:** [README](../README.md)
