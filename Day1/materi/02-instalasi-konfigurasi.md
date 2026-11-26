# Bab 2: Instalasi & Konfigurasi Awal

## Tujuan Pembelajaran
- Menginstal Git dan GitHub CLI di Windows/macOS/Linux
- Melakukan konfigurasi awal Git (identitas, editor, default branch)
- Memverifikasi instalasi dan memahami level konfigurasi

---

## 1. Instalasi Git

### Windows

1. Unduh installer dari [git-scm.com/download/win](https://git-scm.com/download/win).
2. Jalankan installer, opsi default biasanya sudah cukup.
3. Rekomendasi opsi:
   - **Default editor**: Visual Studio Code (jika terpasang)
   - **PATH environment**: "Git from the command line and also from 3rd-party software"
   - **Line ending**: "Checkout Windows-style, commit Unix-style line endings"

```powershell
# Verifikasi
git --version
```

### macOS

```bash
# Opsi 1: Homebrew
brew install git

# Opsi 2: Xcode Command Line Tools
xcode-select --install

git --version
```

### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install git -y
git --version
```

### Linux (Fedora/RHEL)

```bash
sudo dnf install git -y
```

---

## 2. Instalasi GitHub CLI (`gh`)

GitHub CLI memungkinkan interaksi dengan GitHub langsung dari terminal.

### Windows

```powershell
winget install --id GitHub.cli
# atau
choco install gh
```

### macOS

```bash
brew install gh
```

### Linux (Debian/Ubuntu)

```bash
(type -p wget >/dev/null || sudo apt install wget -y) \
&& sudo mkdir -p -m 755 /etc/apt/keyrings \
&& out=$(mktemp) && wget -nv -O$out https://cli.github.com/packages/githubcli-archive-keyring.gpg \
&& cat $out | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
&& sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
&& sudo apt update \
&& sudo apt install gh -y
```

### Verifikasi

```bash
gh --version
```

---

## 3. Konfigurasi Awal Git

### Identitas (Wajib)

Git mencatat nama dan email pada setiap commit.

```bash
git config --global user.name "Nama Anda"
git config --global user.email "email@contoh.com"
```

> Gunakan email yang sama dengan akun GitHub agar commit terhubung ke profil Anda.

### Editor Default

```bash
# VS Code
git config --global core.editor "code --wait"

# Vim
git config --global core.editor "vim"

# Notepad++ (Windows)
git config --global core.editor "'C:/Program Files/Notepad++/notepad++.exe' -multiInst -notabbar -nosession -noPlugin"
```

### Nama Branch Default

```bash
git config --global init.defaultBranch main
```

### Konfigurasi Line Ending

```bash
# Windows
git config --global core.autocrlf true

# macOS/Linux
git config --global core.autocrlf input
```

### Konfigurasi Berguna Lainnya

```bash
# Warna output
git config --global color.ui auto

# Simpan credential (Windows)
git config --global credential.helper manager

# Simpan credential (macOS)
git config --global credential.helper osxkeychain

# Alias praktis
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.cm "commit -m"
git config --global alias.lg "log --oneline --graph --decorate --all"
```

---

## 4. Level Konfigurasi Git

Git memiliki 3 level konfigurasi. Level yang lebih spesifik menimpa level yang lebih umum.

| Level | Flag | Lokasi | Cakupan |
|---|---|---|---|
| **System** | `--system` | `[path]/etc/gitconfig` | Semua user di komputer |
| **Global** | `--global` | `~/.gitconfig` atau `~/.config/git/config` | User saat ini |
| **Local** | `--local` | `.git/config` di repo | Repository tertentu |

```bash
# Lihat semua konfigurasi dan asalnya
git config --list --show-origin

# Lihat satu nilai
git config user.name

# Hapus konfigurasi
git config --global --unset user.name
```

---

## 5. Autentikasi GitHub CLI

```bash
# Login interaktif
gh auth login

# Cek status autentikasi
gh auth status

# Login dengan token
gh auth login --with-token < mytoken.txt
```

Saat `gh auth login`, Anda akan diminta memilih:
- **GitHub.com** atau **GitHub Enterprise Server**
- Protokol: **HTTPS** atau **SSH**
- Metode autentikasi: **browser** atau **token**

---

## 6. Setup SSH Key (Opsional tapi Direkomendasikan)

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "email@contoh.com"

# Mulai ssh-agent (Windows PowerShell)
Get-Service -Name ssh-agent | Set-Service -StartupType Manual
Start-Service ssh-agent
ssh-add ~/.ssh/id_ed25519

# Tampilkan public key untuk ditambahkan ke GitHub
Get-Content ~/.ssh/id_ed25519.pub
```

Tambahkan key di GitHub: **Settings > SSH and GPG keys > New SSH key**.

```bash
# Tes koneksi
ssh -T git@github.com
```

Dengan GitHub CLI:
```bash
gh ssh-key add ~/.ssh/id_ed25519.pub --title "Laptop Saya"
```

---

## 7. Cek Kesehatan Setup

```bash
git --version
git config --list --show-origin
gh --version
gh auth status
ssh -T git@github.com
```

---

## Ringkasan

- Install Git dan `gh`, lalu verifikasi dengan `--version`.
- Set identitas `user.name` dan `user.email` sebelum commit pertama.
- Pahami level config: system < global < local.
- Autentikasi `gh` dengan `gh auth login`.

## Latihan

1. Install Git dan `gh`, tampilkan versinya.
2. Set `user.name`, `user.email`, dan `init.defaultBranch`.
3. Jalankan `git config --list --show-origin` dan identifikasi dari mana setiap nilai berasal.

---

**Sebelumnya:** [Bab 1 - Pengenalan Git](01-pengenalan-git.md) | **Selanjutnya:** [Bab 3 - Dasar-dasar Git](03-dasar-git.md)
