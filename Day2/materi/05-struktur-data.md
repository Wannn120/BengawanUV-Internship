# Bab 5: Struktur Data Dasar

## Tujuan Pembelajaran
- Memahami dan menggunakan `list`, `tuple`, `set`, dan `dict`
- Mengetahui perbedaan mutable vs immutable
- Melakukan operasi umum: akses, tambah, hapus, iterasi

---

## 1. Ringkasan Struktur Data

| Tipe | Literal | Ordered | Mutable | Duplikat | Contoh |
|---|---|---|---|---|---|
| **List** | `[1, 2]` | Ya | Ya | Ya | Daftar item |
| **Tuple** | `(1, 2)` | Ya | Tidak | Ya | Data tetap/koordinat |
| **Set** | `{1, 2}` | Tidak | Ya | Tidak | Anggota unik |
| **Dict** | `{"a": 1}` | Ya (insertion order) | Ya | Key tidak | Mapping key-value |

---

## 2. List

List adalah koleksi terurut dan mutable.

```python
buah = ["apel", "jeruk", "mangga"]
angka = [1, 2, 3, 4, 5]
campur = [1, "dua", 3.0, True]
kosong = []
```

### Akses dan Slicing

```python
buah = ["apel", "jeruk", "mangga", "pisang"]
print(buah[0])     # apel
print(buah[-1])    # pisang
print(buah[1:3])   # ['jeruk', 'mangga']
```

### Ubah, Tambah, Hapus

```python
buah = ["apel", "jeruk"]
buah[1] = "mangga"          # ubah
buah.append("pisang")       # tambah di akhir
buah.insert(1, "anggur")    # tambah di index
buah.extend(["melon", "semangka"]) # tambah banyak

buah.remove("apel")         # hapus by value
item = buah.pop()           # hapus & return terakhir
item2 = buah.pop(0)         # hapus & return index 0
# del buah[0]               # hapus by index
# buah.clear()              # kosongkan list
```

### Operasi Berguna

```python
angka = [3, 1, 4, 1, 5]
print(len(angka))          # 5
print(angka.count(1))      # 2
print(angka.index(4))      # 2
print(sorted(angka))       # [1, 1, 3, 4, 5] (baru)
angka.sort()               # urutkan in-place
angka.reverse()            # balik in-place
print(1 in angka)          # True
```

### List Comprehension

```python
kuadrat = [x**2 for x in range(5)]      # [0, 1, 4, 9, 16]
genap = [x for x in range(10) if x % 2 == 0]  # [0,2,4,6,8]
```

---

## 3. Tuple

Tuple mirip list, tapi **immutable** (tidak bisa diubah setelah dibuat).

```python
koordinat = (10, 20)
warna = ("merah", "hijau", "biru")
satu = (42,)        # tuple satu elemen, koma penting
kosong = ()
```

```python
print(koordinat[0])  # 10
x, y = koordinat     # unpacking
print(x, y)
```

Kenapa tuple?
- Data tidak boleh berubah (aman).
- Bisa jadi key dict (jika isinya immutable).
- Lebih ringan dari list untuk data tetap.

```python
# koordinat[0] = 99  # TypeError: tuple tidak bisa diubah
```

---

## 4. Set

Set adalah koleksi **unik** dan **tidak berurutan**.

```python
angka = {1, 2, 3, 3, 2}
print(angka)        # {1, 2, 3}

kosong = set()      # bukan {}, karena {} adalah dict kosong
```

### Operasi Set

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)        # union: {1,2,3,4,5,6}
print(a & b)        # intersection: {3,4}
print(a - b)        # difference: {1,2}
print(a ^ b)        # symmetric difference: {1,2,5,6}
```

### Modifikasi Set

```python
s = {1, 2}
s.add(3)
s.update([4, 5])
s.remove(2)     # error jika tidak ada
s.discard(99)   # aman jika tidak ada
print(s)
```

Kegunaan umum: menghilangkan duplikat.

```python
nama = ["a", "b", "a", "c", "b"]
unik = list(set(nama))
```

---

## 5. Dictionary (Dict)

Dict menyimpan pasangan **key: value**.

```python
mahasiswa = {
    "nama": "Alya",
    "umur": 20,
    "aktif": True
}
```

### Akses

```python
print(mahasiswa["nama"])          # Alya
print(mahasiswa.get("ipk"))       # None (aman jika key tidak ada)
print(mahasiswa.get("ipk", 0.0))  # default 0.0
```

### Tambah/Ubah/Hapus

```python
mahasiswa["ipk"] = 3.75           # tambah key baru
mahasiswa["umur"] = 21             # ubah nilai
del mahasiswa["aktif"]             # hapus key
nilai = mahasiswa.pop("ipk", None) # hapus dan return
```

### Iterasi

```python
m = {"a": 1, "b": 2, "c": 3}
for k in m:
    print(k, m[k])

for k, v in m.items():
    print(k, v)

print(list(m.keys()))    # ['a','b','c']
print(list(m.values()))  # [1,2,3]
```

### Dict Comprehension

```python
kuadrat = {x: x**2 for x in range(1, 6)}
# {1:1, 2:4, 3:9, 4:16, 5:25}
```

---

## 6. Nested Structure

Struktur data bisa bersarang.

```python
kelas = [
    {"nama": "Alya", "nilai": [80, 90, 85]},
    {"nama": "Budi", "nilai": [75, 88, 92]},
]

print(kelas[0]["nama"])       # Alya
print(kelas[1]["nilai"][2])   # 92
```

---

## 7. Mutable vs Immutable

| Mutable (bisa diubah) | Immutable (tidak bisa diubah) |
|---|---|
| `list`, `dict`, `set` | `int`, `float`, `str`, `bool`, `tuple`, `None` |

```python
# Mutable: objek sama berubah
a = [1, 2]
b = a
b.append(3)
print(a)  # [1, 2, 3]

# Immutable: nama menunjuk ke objek baru
x = "halo"
y = x
x = x + " dunia"
print(y)  # "halo"
```

---

## 8. Contoh Program

```python
# daftar_belanja.py
belanja = ["beras", "telur", "susu"]
belanja.append("roti")
belanja.remove("telur")

print("Daftar belanja:")
for i, item in enumerate(belanja, start=1):
    print(f"{i}. {item}")

harga = {"beras": 15000, "susu": 20000, "roti": 12000}
total = sum(harga.get(item, 0) for item in belanja)
print(f"Total perkiraan: Rp {total:,}")
```

---

## Ringkasan

- **List**: urut, mutable, bisa duplikat - paling umum.
- **Tuple**: urut, immutable - untuk data tetap.
- **Set**: unik, tidak berurutan - untuk keanggotaan/deduplikasi.
- **Dict**: key-value mapping - untuk lookup cepat berdasarkan key.
- Pahami mutable vs immutable agar tidak terkena bug referensi.

## Latihan

1. Buat list 5 angka, tambahkan satu angka, hapus angka pertama, urutkan.
2. Buat dict biodata diri, lalu tambah key `hobi` berupa list.
3. Diberi list dengan duplikat, buat versi uniknya menggunakan set.
4. Buat list of dict untuk 3 produk (nama, harga), lalu hitung total harga.

---

**Sebelumnya:** [Bab 4 - Input, Output, & String](04-input-output-string.md) | **Selanjutnya:** [Bab 6 - Percabangan & Perulangan](06-percabangan-perulangan.md)
