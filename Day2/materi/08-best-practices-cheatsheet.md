# Bab 8: Best Practices & Cheatsheet Python Dasar

## Tujuan Pembelajaran
- Menerapkan praktik baik dalam menulis kode Python
- Menghindari error umum pemula
- Memiliki referensi cepat sintaks dan fungsi dasar

---

## 1. Best Practices

### Gaya Kode (PEP 8)
- Gunakan **4 spasi** untuk indentasi.
- Nama variabel/fungsi: `snake_case`. Nama class: `PascalCase`. Konstanta: `UPPER_CASE`.
- Satu baris idealnya <= 79-88 karakter.
- Beri spasi di sekitar operator: `x = a + b`.
- Tambahkan docstring untuk fungsi publik.

```python
# Baik
def hitung_luas(panjang, lebar):
    """Mengembalikan luas persegi panjang."""
    return panjang * lebar

# Kurang baik
def HitungLuas(p,l): return p*l
```

### Penamaan

| Jenis | Konvensi | Contoh |
|---|---|---|
| Variabel | `snake_case` | `total_harga` |
| Fungsi | `snake_case` | `hitung_total()` |
| Konstanta | `UPPER_CASE` | `MAX_RETRY = 3` |
| Class | `PascalCase` | `UserAccount` |
| Private/internal | `_prefix` | `_helper()` |

### Praktik Umum
- **DRY**: Don't Repeat Yourself - ekstrak kode berulang ke fungsi.
- **KISS**: Keep It Simple - jangan over-engineer.
- **Validasi input**: jangan percaya input user mentah-mentah.
- **Gunakan fungsi bawaan**: `sum()`, `len()`, `min()`, `max()`, `sorted()`, `enumerate()`.
- **Hindari mutable default argument**: gunakan `None`.
- **Tangani error**: gunakan `try/except` untuk operasi yang bisa gagal.

```python
try:
    angka = int(input("Angka: "))
except ValueError:
    print("Input bukan angka valid")
```

---

## 2. Error Umum Pemula

| Error | Penyebab | Contoh |
|---|---|---|
| `SyntaxError` | Salah sintaks | lupa `:`, tanda kurung |
| `IndentationError` | Indentasi tidak konsisten | campur tab/spasi |
| `NameError` | Variabel belum didefinisikan | typo nama variabel |
| `TypeError` | Operasi tipe tidak cocok | `"2" + 2` |
| `ValueError` | Nilai tidak sesuai | `int("abc")` |
| `IndexError` | Index list di luar range | `a[10]` pada list 3 elemen |
| `KeyError` | Key dict tidak ada | `d["missing"]` |
| `ZeroDivisionError` | Bagi dengan nol | `10 / 0` |
| `AttributeError` | Atribut/method tidak ada | `"a".append("b")` |

### Tips Debugging

```python
# 1. Baca traceback dari bawah ke atas
# 2. Print nilai untuk cek state
print(f"DEBUG: x={x}, type={type(x)}")

# 3. Cek asumsi
assert isinstance(x, int), "x harus int"

# 4. Gunakan repr untuk melihat bentuk asli
print(repr(" halo "))  # ' halo '
```

---

## 3. Cheatsheet Sintaks

### Variabel & Tipe

```python
x = 10              # int
pi = 3.14           # float
nama = "Alya"       # str
aktif = True        # bool
kosong = None       # NoneType

type(x)             # cek tipe
int("5")            # casting
isinstance(x, int)  # True
```

### String

```python
s = "Python"
len(s)              # 6
s[0], s[-1]         # 'P', 'n'
s[1:4]              # 'yth'
s.lower(), s.upper()
s.strip(), s.split()
f"Halo {s}"         # f-string
```

### List

```python
a = [1, 2, 3]
a.append(4)
a.insert(0, 0)
a.remove(2)
a.pop()
a.sort()
len(a), sum(a), min(a), max(a)
[x*2 for x in a]
```

### Tuple / Set / Dict

```python
t = (1, 2, 3)
s = {1, 2, 3}; s.add(4)
d = {"k": "v"}; d["k2"] = 2
d.get("x", 0)
d.keys(), d.values(), d.items()
```

### Stack & Queue

```python
# Stack (LIFO) - list
stack = []; stack.append(1); stack.pop()

# Queue (FIFO) - deque (disarankan)
from collections import deque
q = deque(); q.append(1); q.popleft()

# Thread-safe queue
from queue import Queue
qt = Queue(); qt.put(1); qt.get()
```

### Operator

```python
+ - * / // % **          # aritmatika
== != > < >= <=          # perbandingan
and or not               # logika
in, not in               # membership
is, is not               # identity
```

### Control Flow

```python
if cond:
    ...
elif other:
    ...
else:
    ...

for x in iterable:
    ...
while cond:
    ...

break       # keluar loop
continue    # skip iterasi
pass        # placeholder
```

### Fungsi

```python
def nama(param, default=10):
    """Docstring."""
    return param + default

def prosedur(msg):
    print(msg)      # return None implisit

def multi():
    return 1, 2     # tuple

def fleksibel(*args, **kwargs):
    pass

f = lambda x: x * 2
```

---

## 4. Fungsi Bawaan yang Sering Dipakai

| Fungsi | Kegunaan | Contoh |
|---|---|---|
| `print()` | Tampilkan output | `print("hi")` |
| `input()` | Baca input string | `input("Nama: ")` |
| `len()` | Panjang | `len([1,2,3])` |
| `type()` | Tipe objek | `type(1)` |
| `range()` | Urutan angka | `range(5)` |
| `int/float/str/bool()` | Casting | `int("5")` |
| `sum()` | Jumlah | `sum([1,2,3])` |
| `min()/max()` | Nilai min/max | `max([1,5,2])` |
| `sorted()` | Urutkan (baru) | `sorted([3,1,2])` |
| `enumerate()` | Index + value | `enumerate(lst)` |
| `zip()` | Gabung iterable | `zip(a,b)` |
| `map()` | Terapkan fungsi | `map(str, [1,2])` |
| `filter()` | Saring | `filter(fn, lst)` |
| `any()/all()` | Cek boolean | `any([0,1,0])` |
| `abs()` | Nilai absolut | `abs(-5)` |
| `round()` | Pembulatan | `round(3.14, 1)` |
| `help()` | Bantuan | `help(len)` |

---

## 5. Template Program Kecil

```python
# template.py

def main():
    """Fungsi utama program."""
    nama = input("Nama: ").strip()
    if not nama:
        print("Nama tidak boleh kosong")
        return

    print(f"Halo, {nama}!")


if __name__ == "__main__":
    main()
```

Pola `if __name__ == "__main__":` memastikan `main()` hanya jalan saat file dieksekusi langsung, bukan saat di-import.

---

## 6. Checklist Belajar Selanjutnya

Setelah dasar ini, lanjutkan ke:
- Error handling lebih dalam: `try/except/else/finally`, custom exception
- File I/O: baca/tulis file
- Module dan package
- Virtual environment (`venv`) dan `pip`
- OOP: class, object, inheritance
- Comprehension lanjutan, generator
- Testing dengan `pytest`

---

## Ringkasan

- Ikuti PEP 8: indentasi 4 spasi, `snake_case`, docstring.
- Pahami error umum dan baca traceback.
- Kuasai built-in function dan pola dasar: loop, fungsi, struktur data.
- Gunakan `if __name__ == "__main__":` untuk script yang rapi.

---

**Sebelumnya:** [Bab 7 - Fungsi & Prosedur](07-fungsi-prosedur.md) | **Selanjutnya:** [Bab 9 - Stack & Queue](09-stack-queue.md) | **Kembali ke Index:** [README](../README.md)
