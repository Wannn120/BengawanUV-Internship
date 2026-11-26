# Bab 2: Sintaks Dasar, Variabel, & Tipe Data

## Tujuan Pembelajaran
- Memahami sintaks dasar dan komentar Python
- Membuat dan menamai variabel dengan benar
- Mengenal tipe data dasar Python
- Melakukan pengecekan tipe dan konversi (casting)

---

## 1. Komentar

Komentar tidak dieksekusi oleh Python.

```python
# Ini komentar satu baris

x = 10  # komentar di akhir baris

"""
Ini docstring/multi-line string.
Sering dipakai sebagai dokumentasi fungsi/class/modul.
"""
```

---

## 2. Variabel

Variabel adalah nama yang merujuk ke suatu nilai.

```python
nama = "Alya"
umur = 20
tinggi = 165.5
aktif = True

print(nama)
print(umur)
```

### Aturan Penamaan Variabel

| Aturan | Valid | Tidak Valid |
|---|---|---|
| Harus diawali huruf atau `_` | `nama`, `_nilai` | `1nama` |
| Hanya huruf, angka, `_` | `nilai_2` | `nilai-2` |
| Case-sensitive | `umur` != `Umur` | - |
| Tidak boleh keyword Python | `total` | `class`, `for`, `if` |

Konvensi PEP 8: gunakan `snake_case` untuk variabel dan fungsi: `nama_lengkap`, `total_harga`.

### Assignment

```python
x = 5
x = 10          # nilai baru menimpa nilai lama

a, b, c = 1, 2, 3       # multiple assignment
x = y = z = 0            # satu nilai ke beberapa variabel
```

---

## 3. Tipe Data Dasar

| Tipe | Contoh | Keterangan |
|---|---|---|
| `int` | `10`, `-3`, `0` | Bilangan bulat |
| `float` | `3.14`, `-0.5`, `2.0` | Bilangan desimal |
| `str` | `"halo"`, `'Python'` | Teks/string |
| `bool` | `True`, `False` | Boolean |
| `NoneType` | `None` | Tidak ada nilai / kosong |

```python
umur = 21            # int
harga = 19.99        # float
nama = "Budi"        # str
lulus = True         # bool
alamat = None        # NoneType
```

### Cek Tipe Data

```python
print(type(umur))    # <class 'int'>
print(type(harga))   # <class 'float'>
print(type(nama))    # <class 'str'>
print(type(lulus))   # <class 'bool'>
print(type(alamat))  # <class 'NoneType'>
```

---

## 4. String Dasar

```python
s1 = 'Halo'
s2 = "Dunia"
s3 = """Teks
multi baris"""

print(s1 + " " + s2)     # Halo Dunia
print(s1 * 3)             # HaloHaloHalo
print(len(s2))            # 5
print(s2[0])              # D
print(s2[-1])             # a
print(s2[1:4])            # uni
```

String bersifat **immutable**: karakter di dalamnya tidak bisa diubah langsung.

```python
# s2[0] = 'd'  # Error: 'str' object does not support item assignment
s2 = "dunia"    # OK: buat string baru
```

---

## 5. Boolean dan Nilai Truthy/Falsy

`bool` hanya `True` atau `False` (huruf besar di awal).

Nilai yang dianggap **Falsy** di Python:
- `False`, `None`
- `0`, `0.0`, `0j`
- `""`, `[]`, `()`, `{}`, `set()`

Sisanya umumnya **Truthy**.

```python
print(bool(0))        # False
print(bool(1))        # True
print(bool(""))       # False
print(bool("hello"))  # True
print(bool([]))       # False
```

---

## 6. Type Casting (Konversi Tipe)

```python
# ke int
int("10")      # 10
int(3.9)       # 3 (dipotong, bukan dibulatkan)
int(True)      # 1

# ke float
float("3.14")  # 3.14
float(5)       # 5.0

# ke str
str(100)       # "100"
str(True)      # "True"

# ke bool
bool(1)        # True
bool(0)        # False
```

Hati-hati dengan konversi yang tidak valid:

```python
# int("abc")    # ValueError
# int("3.14")   # ValueError - konversi ke float dulu: int(float("3.14"))
```

---

## 7. Dynamic Typing

Python bersifat dynamically typed: variabel bisa menunjuk ke nilai bertipe berbeda.

```python
x = 10       # int
print(type(x))
x = "sepuluh"  # sekarang str
print(type(x))
```

Ini fleksibel, tapi butuh disiplin agar kode mudah dipahami.

---

## 8. None

`None` merepresentasikan "tidak ada nilai". Sering dipakai sebagai nilai default atau penanda.

```python
hasil = None

if hasil is None:
    print("Belum ada hasil")
```

Gunakan `is None` / `is not None`, bukan `== None`.

---

## 9. Contoh Program Kecil

```python
# data_mahasiswa.py
nama = "Sinta"
umur = 20
ipk = 3.75
aktif = True

print("Nama:", nama)
print("Tipe nama:", type(nama))
print("Umur:", umur, "| Tipe:", type(umur))
print("IPK:", ipk, "| Tipe:", type(ipk))
print("Aktif:", aktif, "| Tipe:", type(aktif))

# casting
umur_str = str(umur)
print("Umur sebagai string:", umur_str, type(umur_str))
```

---

## Ringkasan

- Variabel menyimpan referensi ke nilai; Python dynamically typed.
- Tipe dasar utama: `int`, `float`, `str`, `bool`, `NoneType`.
- Gunakan `type()` untuk cek tipe, dan `int()/float()/str()/bool()` untuk casting.
- Pahami truthy/falsy dan gunakan `is None` untuk pengecekan `None`.

## Latihan

1. Buat variabel untuk nama, umur, tinggi, dan status mahasiswa. Tampilkan nilai dan tipenya.
2. Coba konversi `"25"` ke `int`, `3.7` ke `int`, dan `0` ke `bool`.
3. Apa hasil `bool("")`, `bool("0")`, dan `bool([])`? Jelaskan.

---

**Sebelumnya:** [Bab 1 - Pengenalan Python](01-pengenalan-python.md) | **Selanjutnya:** [Bab 3 - Operator & Ekspresi](03-operator-ekspresi.md)
