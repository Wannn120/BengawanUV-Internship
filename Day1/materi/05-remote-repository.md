# Bab 5: Remote Repository

## Tujuan Pembelajaran
- Memahami konsep remote repository
- Mengelola remote dengan `git remote`
- Menggunakan `clone`, `fetch`, `pull`, `push`
- Bekerja dengan tag dan tracking branch

---

## 1. Apa itu Remote?

**Remote** adalah versi repository Anda yang disimpan di server/jaringan (misalnya GitHub, GitLab, Bitbucket, atau server internal). Kolaborasi Git terjadi dengan mengirim dan mengambil data dari remote.

![Remote](https://git-scm.com/book/en/v2/images/remote-branches-1.png)

Biasanya remote utama bernama `origin`.

---

## 2. Melihat dan Mengelola Remote

```bash
# Lihat daftar remote
git remote

# Lihat URL remote
git remote -v

# Tambah remote
git remote add origin https://github.com/user/repo.git

# Lihat detail remote
git remote show origin

# Ubah URL remote
git remote set-url origin https://github.com/user/repo-baru.git

# Rename remote
git remote rename origin upstream

# Hapus remote
git remote remove upstream
```

---

## 3. Clone

`git clone` menyalin repository remote beserta seluruh riwayat commit.

```bash
git clone https://github.com/user/repo.git
git clone git@github.com:user/repo.git
git clone https://github.com/user/repo.git folder-tujuan
git clone --depth 1 https://github.com/user/repo.git   # shallow clone (commit terakhir saja)
```

Clone otomatis:
- Membuat folder repo
- Menginisialisasi `.git`
- Menambahkan remote bernama `origin`
- Checkout branch default

---

## 4. Fetch, Pull, Push

### Fetch - Ambil Data, Tanpa Merge

```bash
git fetch origin
git fetch origin main
git fetch --all
git fetch --prune   # hapus referensi remote-tracking yang sudah tidak ada
```

`fetch` mengunduh data baru ke remote-tracking branch (mis. `origin/main`) tapi **tidak** mengubah working directory Anda.

### Pull - Fetch + Integrasi

```bash
git pull                    # fetch + merge dari upstream branch
git pull origin main
git pull --rebase           # fetch + rebase (riwayat lebih linear)
```

`git pull` = `git fetch` + `git merge` (default). Gunakan `--rebase` jika ingin riwayat linear.

### Push - Kirim Perubahan

```bash
git push origin main
git push -u origin fitur-login   # set upstream, selanjutnya cukup git push
git push                         # setelah upstream diset
git push --all origin            # push semua branch
git push --tags                  # push semua tag
```

> Push akan ditolak jika remote memiliki commit yang belum Anda miliki. Lakukan `git pull`/`fetch+merge` dulu, selesaikan konflik jika ada, lalu push lagi.

### Perbandingan

| Perintah | Arah | Mengubah Working Dir? | Keterangan |
|---|---|---|---|
| `fetch` | Remote -> Lokal (remote-tracking) | Tidak | Aman, hanya update referensi |
| `pull` | Remote -> Lokal + Merge/Rebase | Ya | Fetch lalu integrasi |
| `push` | Lokal -> Remote | Tidak (lokal) | Kirim commit ke remote |

---

## 5. Remote Tracking Branch

Remote-tracking branch adalah referensi read-only ke state branch di remote, formatnya `<remote>/<branch>` misalnya `origin/main`.

```bash
git branch -r               # remote branches
git branch -vv              # lokal branch + tracking info
git log origin/main..main   # commit lokal yang belum dipush
git log main..origin/main   # commit remote yang belum dipull
```

Set upstream:
```bash
git push -u origin nama-branch
# atau
git branch --set-upstream-to=origin/main main
```

---

## 6. Tag

Tag menandai titik penting dalam riwayat, biasanya untuk rilis versi.

### Jenis Tag

| Jenis | Perintah | Keterangan |
|---|---|---|
| **Lightweight** | `git tag v1.0.0` | Pointer sederhana ke commit |
| **Annotated** | `git tag -a v1.0.0 -m "Rilis 1.0.0"` | Objek penuh: tagger, tanggal, pesan, bisa di-sign |

```bash
# Lihat tag
git tag
git tag -l "v1.*"
git show v1.0.0

# Tag commit tertentu
git tag -a v1.0.0 abc123 -m "Rilis 1.0.0"

# Push tag
git push origin v1.0.0
git push origin --tags

# Hapus tag
git tag -d v1.0.0                    # lokal
git push origin --delete v1.0.0      # remote
```

---

## 7. Alur Kerja Remote Umum

```bash
# 1. Clone
git clone git@github.com:user/repo.git
cd repo

# 2. Buat branch fitur
git switch -c fitur-x

# 3. Kerja, commit
git add .
git commit -m "feat: implement fitur X"

# 4. Push branch
git push -u origin fitur-x

# 5. Buka Pull Request di GitHub / gh pr create

# 6. Setelah merge, update lokal
git switch main
git pull
git branch -d fitur-x
```

---

## 8. Fork dan Upstream (Kolaborasi Open Source)

```bash
# Fork via GitHub UI / gh repo fork, lalu clone fork Anda
git clone git@github.com:anda/repo.git
cd repo

# Tambah upstream ke repo asli
git remote add upstream git@github.com:original/repo.git

# Sinkronkan fork
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

---

## Ringkasan

- Remote adalah repo di lokasi lain; `origin` biasanya remote utama.
- `fetch` aman untuk melihat update; `pull` = fetch + integrasi; `push` mengirim commit.
- Gunakan `-u` saat push pertama untuk set tracking branch.
- Tag menandai rilis; annotated tag direkomendasikan untuk release.

## Latihan

1. Tambahkan remote ke repo lokal dan lakukan push.
2. Simulasikan perubahan dari remote, lalu `fetch` dan bandingkan dengan `log`.
3. Buat annotated tag dan push ke remote.

---

**Sebelumnya:** [Bab 4 - Branching & Merging](04-branching-merging.md) | **Selanjutnya:** [Bab 6 - GitHub Workflow](06-github-workflow.md)
