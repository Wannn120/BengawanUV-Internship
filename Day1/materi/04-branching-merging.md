# Bab 4: Branching & Merging

## Tujuan Pembelajaran
- Memahami konsep branch sebagai pointer ke commit
- Membuat, berpindah, dan mengelola branch
- Melakukan merge dan menyelesaikan konflik
- Memahami rebase, stash, dan cherry-pick

---

## 1. Konsep Branch

Branch di Git adalah **pointer ringan** yang menunjuk ke sebuah commit. Branch default biasanya bernama `main`. `HEAD` menunjuk ke branch yang sedang aktif.

![Branch dan History](https://git-scm.com/book/en/v2/images/branch-and-history.png)

Keunggulan branching Git:
- Membuat branch sangat cepat (hanya membuat pointer)
- Berpindah branch cepat
- Mendorong workflow eksperimen/fitur terisolasi

---

## 2. Perintah Branch Dasar

```bash
# Lihat branch lokal
git branch

# Lihat semua branch (termasuk remote)
git branch -a

# Buat branch baru
git branch fitur-login

# Pindah branch
git switch fitur-login
# atau cara lama:
git checkout fitur-login

# Buat dan langsung pindah
git switch -c fitur-login
# atau:
git checkout -b fitur-login

# Rename branch saat ini
git branch -m nama-baru

# Hapus branch yang sudah di-merge
git branch -d fitur-login

# Paksa hapus (belum di-merge)
git branch -D fitur-login
```

---

## 3. Merge

Merge menggabungkan riwayat dari satu branch ke branch lain.

### Fast-forward Merge

Terjadi jika branch target tidak punya commit baru sejak branch fitur dibuat. Git hanya memajukan pointer.

```bash
git switch main
git merge fitur-login
```

![Fast-forward](https://git-scm.com/book/en/v2/images/basic-branching-4.png)

### Three-way Merge

Terjadi jika kedua branch punya commit baru. Git membuat **merge commit** baru.

```bash
git switch main
git merge fitur-login -m "Merge branch 'fitur-login'"
```

![Three-way merge](https://git-scm.com/book/en/v2/images/basic-merging-1.png)

![Merge commit](https://git-scm.com/book/en/v2/images/basic-merging-2.png)

---

## 4. Merge Conflict

Konflik terjadi ketika Git tidak bisa menggabungkan perubahan secara otomatis (misalnya baris yang sama diubah di kedua branch).

```bash
git merge fitur-login
# Auto-merging file.txt
# CONFLICT (content): Merge conflict in file.txt
# Automatic merge failed; fix conflicts and then commit the result.
```

Tanda konflik di file:

```text
<<<<<<< HEAD
versi di branch saat ini
=======
versi di branch yang di-merge
>>>>>>> fitur-login
```

### Langkah Menyelesaikan Konflik

1. Buka file yang konflik, pilih/ubah konten yang benar.
2. Hapus marker `<<<<<<<`, `=======`, `>>>>>>>`.
3. Stage file yang sudah diperbaiki.
4. Commit.

```bash
git status                  # lihat file konflik
# edit file...
git add file.txt
git commit -m "Resolve merge conflict in file.txt"
```

Alat bantu:
```bash
git mergetool
```

---

## 5. Rebase

Rebase memindahkan/menerapkan ulang commit di atas base baru, menghasilkan riwayat linear.

```bash
git switch fitur-login
git rebase main
```

![Rebase](https://git-scm.com/book/en/v2/images/basic-rebase-3.png)

### Merge vs Rebase

| | Merge | Rebase |
|---|---|---|
| **Riwayat** | Mempertahankan riwayat asli + merge commit | Riwayat linear, lebih bersih |
| **Commit hash** | Tidak berubah | Berubah (commit ditulis ulang) |
| **Aman untuk commit publik?** | Ya | **Tidak** - jangan rebase commit yang sudah dipush/shared |
| **Kapan pakai** | Integrasi branch bersama | Merapikan branch lokal sebelum PR |

> **Golden rule:** Jangan rebase commit yang sudah ada di repository publik dan mungkin dipakai orang lain.

---

## 6. Stash

Simpan perubahan sementara tanpa commit, berguna saat perlu pindah branch mendadak.

```bash
git stash                   # simpan perubahan tracked
git stash -u                # termasuk untracked
git stash push -m "WIP: form login"
git stash list
git stash show -p stash@{0}
git stash apply stash@{0}   # terapkan, stash tetap ada
git stash pop               # terapkan dan hapus dari stash list
git stash drop stash@{0}    # hapus stash tertentu
git stash clear             # hapus semua stash
```

---

## 7. Cherry-pick

Mengambil satu commit tertentu dari branch lain dan menerapkannya ke branch saat ini.

```bash
git cherry-pick <commit-hash>
git cherry-pick abc123 def456
```

Gunakan untuk hotfix spesifik tanpa merge seluruh branch.

---

## 8. Workflow Branching Umum

| Workflow | Keterangan | Cocok untuk |
|---|---|---|
| **Feature Branch** | Satu branch per fitur, merge ke main via PR | Tim kecil-menengah |
| **GitHub Flow** | main selalu deployable, branch fitur pendek, PR + review | Continuous delivery |
| **Git Flow** | main, develop, feature, release, hotfix | Release terjadwal |
| **Trunk-based** | Commit kecil langsung ke trunk/main, feature flag | CI/CD matang |

---

## Ringkasan

- Branch adalah pointer murah; gunakan untuk isolasi pekerjaan.
- `merge` menggabungkan riwayat; konflik diselesaikan manual lalu commit.
- `rebase` merapikan riwayat tapi jangan untuk commit publik.
- `stash` menyimpan WIP; `cherry-pick` mengambil commit spesifik.

## Latihan

1. Buat branch `fitur-a`, tambah commit, merge ke `main`.
2. Buat konflik sengaja di dua branch, lalu selesaikan.
3. Simpan perubahan dengan `stash`, pindah branch, lalu `pop`.
4. Coba `git log --oneline --graph --all` untuk melihat riwayat.

---

**Sebelumnya:** [Bab 3 - Dasar-dasar Git](03-dasar-git.md) | **Selanjutnya:** [Bab 5 - Remote Repository](05-remote-repository.md)
