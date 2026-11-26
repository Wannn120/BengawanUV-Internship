# Bab 7: GitHub CLI (`gh`)

## Tujuan Pembelajaran
- Memahami apa itu GitHub CLI dan manfaatnya
- Mengautentikasi dan mengonfigurasi `gh`
- Mengelola repository, issue, PR, dan workflow dari terminal
- Menggunakan fitur lanjutan: API, alias, extension

---

## 1. Apa itu GitHub CLI?

**GitHub CLI (`gh`)** adalah tool resmi GitHub untuk berinteraksi dengan GitHub dari terminal. Anda bisa membuat PR, review, mengelola issue, melihat Actions, dan lain-lain tanpa membuka browser.

```bash
gh --version
gh --help
```

Manfaat:
- Lebih cepat untuk workflow harian
- Mudah di-script/otomasi
- Terintegrasi dengan git di repo lokal

---

## 2. Autentikasi

```bash
# Login interaktif
gh auth login

# Cek akun aktif
gh auth status

# Login ke GitHub Enterprise
gh auth login --hostname github.example.com

# Logout
gh auth logout

# Refresh scope token
gh auth refresh -s read:org,repo
```

Saat login, pilih host, protokol (HTTPS/SSH), dan metode (browser/token).

### Environment Variables

| Variable | Fungsi |
|---|---|
| `GH_TOKEN` / `GITHUB_TOKEN` | Token autentikasi (otomasi/CI) |
| `GH_HOST` | Default GitHub host |
| `GH_EDITOR` | Editor untuk gh |
| `GH_PROMPT_DISABLED` | Non-interactive mode |

---

## 3. Konfigurasi

```bash
gh config list
gh config get editor
gh config set editor "code --wait"
gh config set git_protocol ssh
gh config set prompt enabled
```

---

## 4. Repository (`gh repo`)

```bash
# Membuat repo baru
gh repo create nama-repo --public --source=. --remote=origin --push
gh repo create nama-repo --private

# Clone
gh repo clone owner/repo
gh repo clone owner/repo folder-lokal

# Lihat repo di browser
gh repo view
gh repo view owner/repo --web

# Fork
gh repo fork owner/repo --clone

# List repo
gh repo list
gh repo list owner --limit 20

# Edit metadata
gh repo edit --description "Deskripsi baru" --visibility public

# Archive/delete (hati-hati)
gh repo archive owner/repo
gh repo delete owner/repo --yes
```

---

## 5. Issue (`gh issue`)

```bash
# List issue
gh issue list
gh issue list --state open --label bug --assignee @me

# Lihat detail
gh issue view 123
gh issue view 123 --web
gh issue view 123 --comments

# Buat issue
gh issue create --title "Bug: login gagal" --body "Langkah reproduksi..." --label bug --assignee @me

# Buat interaktif
gh issue create

# Edit
gh issue edit 123 --title "Judul baru" --add-label "priority:high"

# Comment
gh issue comment 123 --body "Saya sedang investigasi."

# Close / reopen
gh issue close 123
gh issue reopen 123

# Status issue milik Anda
gh issue status
```

---

## 6. Pull Request (`gh pr`)

```bash
# List PR
gh pr list
gh pr list --state open --author @me

# Lihat detail
gh pr view 45
gh pr view 45 --web
gh pr view 45 --comments

# Buat PR
gh pr create --title "feat: tambah profil" --body "Closes #45" --base main --head fitur/profil
gh pr create --fill           # ambil judul/body dari commit
gh pr create --web            # buka form di browser

# Checkout PR lokal
gh pr checkout 45

# Diff PR
gh pr diff 45

# Review
gh pr review 45 --approve
gh pr review 45 --request-changes --body "Perlu perbaiki validasi"
gh pr review 45 --comment --body "LGTM dengan catatan kecil"

# Merge
gh pr merge 45 --merge
gh pr merge 45 --squash --delete-branch
gh pr merge 45 --rebase

# Cek CI/status
gh pr checks 45

# Close/reopen
gh pr close 45
gh pr reopen 45

# Status PR Anda
gh pr status
```

---

## 7. GitHub Actions (`gh run`, `gh workflow`)

```bash
# List workflow
gh workflow list

# Lihat workflow
gh workflow view ci.yml

# Jalankan workflow (jika punya workflow_dispatch)
gh workflow run ci.yml
gh workflow run ci.yml -f environment=production

# Enable/disable
gh workflow enable ci.yml
gh workflow disable ci.yml

# List run
gh run list
gh run list --workflow ci.yml --branch main

# Lihat detail run
gh run view 123456789
gh run view 123456789 --log
gh run view 123456789 --web

# Watch run sampai selesai
gh run watch 123456789

# Rerun
gh run rerun 123456789
gh run rerun 123456789 --failed
```

---

## 8. Perintah Berguna Lainnya

### `gh api` - Panggil GitHub API

```bash
gh api user
gh api repos/owner/repo/issues --jq '.[].title'
gh api -X POST repos/owner/repo/issues -f title="Bug" -f body="Deskripsi"
```

### `gh gist`

```bash
gh gist create file.txt --public
gh gist list
gh gist view <id>
```

### `gh release`

```bash
gh release list
gh release create v1.0.0 --title "v1.0.0" --notes "Rilis pertama"
gh release upload v1.0.0 ./dist/app.zip
gh release view v1.0.0 --web
```

### `gh alias`

```bash
gh alias set prs 'pr list --author @me --state open'
gh alias set co 'pr checkout'
gh alias list
gh prs
```

### `gh extension`

```bash
gh extension list
gh extension install owner/gh-extension
gh extension upgrade --all
```

### `gh search`

```bash
gh search repos "machine learning" --language python --limit 10
gh search issues "bug login" --repo owner/repo --state open
gh search prs "fix" --author @me
```

### `gh ssh-key` dan `gh gpg-key`

```bash
gh ssh-key list
gh ssh-key add ~/.ssh/id_ed25519.pub --title "Laptop"
gh gpg-key list
```

---

## 9. Contoh Alur Kerja Harian dengan `gh`

```bash
# 1. Sinkronkan main
git switch main
git pull

# 2. Buat branch
git switch -c fitur/notifikasi

# 3. Kerja dan commit
git add .
git commit -m "feat: tambah notifikasi email"

# 4. Push dan buat PR
git push -u origin fitur/notifikasi
gh pr create --fill --base main

# 5. Cek status PR & CI
gh pr status
gh pr checks

# 6. Setelah review, merge
gh pr merge --squash --delete-branch

# 7. Bersihkan lokal
git switch main
git pull
```

---

## 10. Referensi Cepat `gh`

| Area | Perintah | Fungsi |
|---|---|---|
| Auth | `gh auth login` | Login ke GitHub |
| Auth | `gh auth status` | Cek status login |
| Repo | `gh repo clone owner/repo` | Clone repo |
| Repo | `gh repo create` | Buat repo |
| Repo | `gh repo view --web` | Buka repo di browser |
| Issue | `gh issue list` | Daftar issue |
| Issue | `gh issue create` | Buat issue |
| PR | `gh pr create --fill` | Buat PR dari commit |
| PR | `gh pr checkout 123` | Checkout PR |
| PR | `gh pr merge --squash` | Merge PR |
| Actions | `gh run list` | Lihat workflow runs |
| Actions | `gh run watch <id>` | Pantau run |
| API | `gh api <endpoint>` | Panggil GitHub API |
| Alias | `gh alias set` | Buat shortcut |

---

## Ringkasan

- `gh` membawa alur GitHub ke terminal: repo, issue, PR, Actions, release, dll.
- Autentikasi dengan `gh auth login`; cek dengan `gh auth status`.
- Gunakan `gh pr create`, `gh pr checks`, `gh pr merge` untuk alur PR end-to-end.
- `gh api` dan `gh alias` membuat `gh` fleksibel untuk otomasi.

## Latihan

1. Login dengan `gh auth login` dan cek `gh auth status`.
2. Buat repo test dengan `gh repo create`.
3. Buat issue dan PR dari terminal.
4. Lihat workflow run dengan `gh run list` di repo yang punya Actions.

---

**Sebelumnya:** [Bab 6 - GitHub Workflow](06-github-workflow.md) | **Selanjutnya:** [Bab 8 - Best Practices & Cheatsheet](08-best-practices-cheatsheet.md)
