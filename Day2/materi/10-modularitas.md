# Bab 10: Program Modular (Modularity)

## Tujuan Pembelajaran
- Memahami konsep modularitas dan manfaatnya
- Membuat dan mengimpor modul Python
- Memahami berbagai bentuk `import`
- Menggunakan `__name__ == "__main__"` dengan benar
- Mengenal package, `__init__.py`, dan struktur proyek sederhana

---

## 1. Apa itu Modularitas?

**Modularitas** adalah pendekatan memecah program besar menjadi bagian-bagian kecil yang mandiri, bernama **modul**. Setiap modul memiliki tanggung jawab yang jelas.

### Manfaat

| Manfaat | Penjelasan |
|---|---|
| **Mudah dibaca** | Kode lebih pendek dan fokus per file |
| **Mudah dirawat** | Perubahan terisolasi di modul terkait |
| **Reusable** | Modul bisa dipakai ulang di proyek lain |
| **Kolaborasi** | Tim bisa mengerjakan modul berbeda |
| **Testing** | Modul mudah diuji secara terpisah |
| **Namespace** | Mengurangi konflik nama |

### Analogi

Bayangkan aplikasi seperti lemari dengan laci: satu laci untuk alat tulis, satu untuk dokumen. Program modular menaruh fungsi terkait di "laci" (modul) yang tepat.

---

## 2. Modul di Python

**Modul** adalah file Python (`.py`) yang berisi variabel, fungsi, class, atau kode yang bisa diimpor.

### Contoh: Membuat Modul

Buat file `matematika.py`:

```python
# matematika.py
"""Modul utilitas matematika sederhana."""

PI = 3.14159

def tambah(a, b):
    """Mengembalikan a + b."""
    return a + b

def kurang(a, b):
    """Mengembalikan a - b."""
    return a - b

def luas_lingkaran(r):
    """Mengembalikan luas lingkaran dengan jari-jari r."""
    return PI * r * r
```

Buat file `main.py` di folder yang sama:

```python
# main.py
import matematika

print(matematika.tambah(3, 4))        # 7
print(matematika.PI)                  # 3.14159
print(matematika.luas_lingkaran(7))   # 153.93791
```

Jalankan:

```bash
python main.py
```

---

## 3. Cara Import

### 3.1 `import module`

```python
import math

print(math.sqrt(16))   # 4.0
print(math.pi)         # 3.141592653589793
```

Akses dengan prefix `module.nama`.

### 3.2 `import module as alias`

```python
import matematika as m

print(m.tambah(1, 2))
```

Alias berguna untuk nama modul panjang atau konvensi umum (`import numpy as np`).

### 3.3 `from module import name`

```python
from matematika import tambah, PI

print(tambah(5, 6))
print(PI)
```

Nama diimpor langsung ke namespace saat ini. Hati-hati konflik nama.

### 3.4 `from module import *`

```python
from matematika import *
```

> **Hindari** di kode produksi. Sulit melacak asal nama dan bisa menimpa variabel.

### 3.5 Import Bersarang/Spesifik

```python
from collections import deque
from datetime import datetime, date
```

### Ringkasan Bentuk Import

| Bentuk | Contoh | Kapan dipakai |
|---|---|---|
| `import m` | `import math` | Umum, jelas asal nama |
| `import m as a` | `import pandas as pd` | Alias konvensi/nama panjang |
| `from m import x` | `from math import sqrt` | Butuh sedikit nama, jelas |
| `from m import x as y` | `from math import sqrt as akar` | Hindari konflik nama |
| `from m import *` | - | Hindari, kecuali kasus khusus |

---

## 4. `__name__ == "__main__"`

Setiap modul Python punya variabel bawaan `__name__`.
- Jika file dijalankan langsung: `__name__ == "__main__"`
- Jika file diimpor sebagai modul: `__name__ == "nama_modul"`

### Pola Umum

```python
# matematika.py
def tambah(a, b):
    return a + b

def main():
    # kode demo/testing modul
    print("Tes tambah:", tambah(2, 3))

if __name__ == "__main__":
    main()
```

Manfaat:
- File bisa dijalankan sendiri untuk demo/test.
- Saat diimpor, kode demo tidak ikut berjalan.

```bash
python matematika.py   # menjalankan main()
```

```python
import matematika      # main() tidak berjalan
```

---

## 5. Lokasi Modul dan `sys.path`

Saat `import`, Python mencari modul di:
1. Direktori script yang dijalankan (atau direktori kerja saat ini)
2. `PYTHONPATH` (jika diset)
3. Direktori instalasi/library standar

```python
import sys
print(sys.path)
```

> Untuk proyek nyata, atur struktur package dengan benar daripada memanipulasi `sys.path` secara manual.

---

## 6. Package

**Package** adalah folder yang berisi modul-modul Python. Secara tradisional memiliki file `__init__.py`.

### Struktur Contoh

```text
my_app/
├── main.py
└── utils/
    ├── __init__.py
    ├── string_utils.py
    └── math_utils.py
```

`utils/string_utils.py`:

```python
def kapital(teks):
    return teks.title()
```

`utils/math_utils.py`:

```python
def rata_rata(angka):
    return sum(angka) / len(angka) if angka else 0
```

`utils/__init__.py` (bisa kosong, atau mengekspor API):

```python
# utils/__init__.py
from .string_utils import kapital
from .math_utils import rata_rata
```

`main.py`:

```python
from utils import kapital, rata_rata
# atau:
# from utils.string_utils import kapital

print(kapital("belajar python modular"))
print(rata_rata([10, 20, 30]))
```

### Catatan `__init__.py`

- Menandai folder sebagai package (wajib di Python lama; tetap praktik baik).
- Bisa berisi inisialisasi package atau ekspor nama.
- Bisa dibiarkan kosong.

---

## 7. Prinsip Desain Modular

### Separation of Concerns

Pisahkan tanggung jawab: input/output, logika bisnis, utilitas, konfigurasi.

```text
app/
├── main.py          # entry point
├── config.py        # konstanta/konfigurasi
├── validators.py    # validasi input
├── services.py      # logika bisnis
└── formatters.py    # format output
```

### High Cohesion, Low Coupling

- **High cohesion**: isi modul saling terkait erat.
- **Low coupling**: modul tidak terlalu bergantung pada detail internal modul lain.

### API Modul yang Jelas

Ekspor fungsi/konstanta yang dibutuhkan, beri docstring, dan hindari efek samping saat import.

```python
# Buruk: efek samping saat import
print("Modul dimuat!")  # berjalan saat import

# Baik: efek samping di bawah guard
if __name__ == "__main__":
    print("Modul dijalankan langsung")
```

---

## 8. Contoh Kecil Program Modular

### Struktur

```text
kalkulator_app/
├── main.py
└── operasi.py
```

### `operasi.py`

```python
"""Modul operasi aritmatika."""


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return None
    return a / b
```

### `main.py`

```python
"""Entry point aplikasi kalkulator."""

from operasi import tambah, kurang, kali, bagi


def main():
    print("1+2 =", tambah(1, 2))
    print("5-3 =", kurang(5, 3))
    print("4*3 =", kali(4, 3))
    hasil = bagi(10, 2)
    print("10/2 =", hasil)


if __name__ == "__main__":
    main()
```

---

## 9. Standard Library sebagai Modul

Python sudah menyediakan banyak modul bawaan. Gunakan sebelum menulis ulang.

```python
import math
import random
import datetime
import json
import os
from collections import deque, Counter
from pathlib import Path
```

Contoh:

```python
import random
from collections import Counter

angka = [random.randint(1, 5) for _ in range(10)]
print(angka)
print(Counter(angka))
```

---

## 10. Best Practices Modularitas

- Satu modul = satu tanggung jawab utama.
- Beri nama modul jelas, `snake_case`, hindari nama sama dengan stdlib (mis. jangan buat `random.py`).
- Gunakan `if __name__ == "__main__":` untuk entry point/demo.
- Hindari `from module import *`.
- Dokumentasikan fungsi publik dengan docstring.
- Kelompokkan import: stdlib, third-party, lokal (dipisah baris kosong).
- Jangan jalankan kode berat/efek samping saat import.

```python
# Urutan import
import os
import sys

import requests  # third-party (contoh)

from utils.math_utils import rata_rata  # lokal
```

---

## Ringkasan

- Modularitas memecah program menjadi modul kecil dengan tanggung jawab jelas.
- Modul adalah file `.py`; package adalah folder modul (biasanya dengan `__init__.py`).
- Gunakan `import` yang eksplisit; hindari `import *`.
- `if __name__ == "__main__":` membedakan eksekusi langsung vs import.
- Desain modul yang baik: kohesif, coupling rendah, API jelas, tanpa efek samping saat import.

## Latihan

1. Buat modul `konversi.py` berisi fungsi `c_to_f`, `f_to_c`, lalu pakai dari `main.py`.
2. Buat package `texttools` dengan modul `clean.py` dan `count.py`.
3. Tambahkan `if __name__ == "__main__":` untuk demo di setiap modul.
4. Refactor satu script panjang menjadi 2-3 modul berdasarkan tanggung jawab.

---

**Sebelumnya:** [Bab 9 - Stack & Queue](09-stack-queue.md) | **Kembali ke Index:** [README](../README.md)
