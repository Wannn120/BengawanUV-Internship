# Bab 1: Pengenalan Python & Setup

## Tujuan Pembelajaran
- Memahami apa itu Python dan keunggulannya
- Menginstal Python dan memverifikasi instalasi
- Menjalankan Python melalui REPL, script, dan IDE/editor
- Menulis program Python pertama

---

## 1. Apa itu Python?

**Python** adalah bahasa pemrograman tingkat tinggi, interpreted, general-purpose, dengan sintaks yang mudah dibaca. Dibuat oleh **Guido van Rossum** dan pertama kali dirilis tahun 1991.

### Karakteristik Utama

| Karakteristik | Penjelasan |
|---|---|
| **Mudah dibaca** | Sintaks mirip bahasa Inggris, menggunakan indentasi |
| **Interpreted** | Kode dijalankan baris demi baris oleh interpreter |
| **Dynamically typed** | Tipe variabel ditentukan saat runtime |
| **Multi-paradigm** | Mendukung prosedural, OOP, fungsional |
| **Batteries included** | Standard library kaya |
| **Cross-platform** | Jalan di Windows, macOS, Linux |

### Python Dipakai Untuk Apa?

- Web development (Django, Flask, FastAPI)
- Data science & machine learning (NumPy, Pandas, scikit-learn)
- Automation/scripting
- DevOps & tooling
- Testing
- Desktop apps, game prototyping, dsb.

---

## 2. Instalasi Python

### Windows

1. Unduh dari [python.org/downloads](https://www.python.org/downloads/).
2. Jalankan installer.
3. **Centang "Add python.exe to PATH"** sebelum klik Install.
4. Verifikasi:

```powershell
python --version
# atau
py --version
```

### macOS

```bash
brew install python
python3 --version
```

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip -y
python3 --version
```

> Di beberapa sistem, perintahnya `python3` dan `pip3`, bukan `python`/`pip`.

---

## 3. Cara Menjalankan Python

### A. REPL / Interactive Mode

REPL (Read-Eval-Print Loop) berguna untuk eksperimen cepat.

```bash
python
```

```python
>>> print("Hello, Python!")
Hello, Python!
>>> 2 + 3
5
>>> exit()
```

### B. Script File `.py`

Buat file `hello.py`:

```python
print("Hello, Python!")
print("Ini dijalankan dari file script.")
```

Jalankan:

```bash
python hello.py
```

### C. IDE / Editor

| Tool | Keterangan |
|---|---|
| **VS Code** | Ringan, extensible, Python extension sangat bagus |
| **PyCharm** | IDE penuh untuk Python |
| **Jupyter Notebook** | Interaktif, cocok untuk data/exploration |
| **IDLE** | Editor bawaan Python, sederhana |

---

## 4. Program Pertama

```python
# hello.py
# Ini komentar: tidak dieksekusi

nama = "Dunia"
print("Halo,", nama)
print("Selamat belajar Python!")
```

Output:

```text
Halo, Dunia
Selamat belajar Python!
```

### Bedah Program

- `# ...` : komentar.
- `nama = "Dunia"` : variabel `nama` menyimpan string.
- `print(...)` : fungsi bawaan untuk menampilkan output.

---

## 5. Aturan Dasar Sintaks Python

| Aturan | Contoh |
|---|---|
| **Case-sensitive** | `nama`, `Nama`, `NAMA` berbeda |
| **Indentasi penting** | Blok kode ditentukan oleh spasi/indentasi |
| **Tidak perlu titik koma** | Akhir baris biasanya cukup |
| **Komentar pakai `#`** | `# ini komentar` |
| **String pakai kutip** | `'teks'` atau `"teks"` |

### Indentasi

```python
if True:
    print("Baris ini di dalam blok if")
    print("Indentasi biasanya 4 spasi")
print("Baris ini di luar blok if")
```

> Gunakan 4 spasi, bukan tab campur spasi. PEP 8 merekomendasikan 4 spasi.

---

## 6. Mengecek Python dan pip

```bash
python --version
pip --version
python -m pip --version
```

Menginstal package (contoh):

```bash
pip install requests
```

> Untuk proyek nyata, gunakan virtual environment (`venv`) agar dependency terisolasi.

---

## Ringkasan

- Python adalah bahasa interpreted, dynamically typed, mudah dibaca, dan serbaguna.
- Jalankan Python via REPL untuk eksperimen, atau file `.py` untuk program.
- Indentasi adalah bagian dari sintaks Python.
- Pastikan Python dan pip terpasang dengan benar.

## Latihan

1. Install Python dan cek `python --version`.
2. Buka REPL, hitung `15 * 4 + 2`.
3. Buat file `hello.py` yang menampilkan nama dan hobi Anda.
4. Coba buat error indentasi, baca pesan errornya, lalu perbaiki.

---

**Selanjutnya:** [Bab 2 - Sintaks Dasar, Variabel, & Tipe Data](02-sintaks-variabel-tipe-data.md)
