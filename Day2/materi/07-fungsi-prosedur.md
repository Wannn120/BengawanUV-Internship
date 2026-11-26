# Bab 7: Fungsi & Prosedur

## Tujuan Pembelajaran
- Memahami apa itu fungsi dan prosedur
- Mendefinisikan fungsi dengan `def`
- Menggunakan parameter, argumen, dan `return`
- Memahami scope, default value, `*args`, `**kwargs`
- Mengenal lambda dan docstring

---

## 1. Kenapa Fungsi?

Fungsi membantu:
- **Reusability**: tulis sekali, pakai berkali-kali.
- **Abstraksi**: sembunyikan detail, panggil dengan nama jelas.
- **Organisasi**: pecah program besar menjadi bagian kecil.
- **Testing**: lebih mudah diuji per unit.

Tanpa fungsi, kode sering terduplikasi dan sulit dirawat.

---

## 2. Mendefinisikan Fungsi dengan `def`

Sintaks dasar:

```python
def nama_fungsi(parameter):
    # blok kode
    return nilai
```

Contoh:

```python
def sapa():
    print("Halo!")

sapa()  # memanggil fungsi
sapa()
```

---

## 3. Fungsi vs Prosedur

Di Python, **tidak ada kata kunci `procedure`** seperti Pascal. Keduanya dibuat dengan `def`.

| Istilah | Pengertian | Di Python |
|---|---|---|
| **Fungsi** | Mengembalikan nilai | `def ... return nilai` |
| **Prosedur** | Melakukan aksi, tidak mengembalikan nilai bermakna | `def ...` tanpa `return`, atau `return None` |

### Contoh Fungsi (Mengembalikan Nilai)

```python
def tambah(a, b):
    return a + b

hasil = tambah(3, 4)
print(hasil)      # 7
print(tambah(10, 5))  # 15
```

### Contoh Prosedur (Aksi saja)

```python
def cetak_garis():
    print("=" * 30)

def sapa_nama(nama):
    print(f"Halo, {nama}!")

cetak_garis()
sapa_nama("Alya")
cetak_garis()
```

Fungsi tanpa `return` eksplisit akan mengembalikan `None`:

```python
def halo():
    print("Halo")

nilai = halo()
print(nilai)        # None
print(type(nilai))  # <class 'NoneType'>
```

---

## 4. Parameter dan Argumen

- **Parameter**: variabel di definisi fungsi.
- **Argumen**: nilai yang dikirim saat memanggil fungsi.

```python
def sapa(nama, waktu):   # nama, waktu = parameter
    print(f"Selamat {waktu}, {nama}!")

sapa("Budi", "pagi")     # "Budi", "pagi" = argumen
```

### Positional Arguments

Urutan penting.

```python
def kurang(a, b):
    return a - b

print(kurang(10, 3))  # 7
print(kurang(3, 10))  # -7
```

### Keyword Arguments

Memanggil dengan nama parameter, urutan bebas.

```python
def profil(nama, umur, kota):
    print(f"{nama}, {umur} tahun, dari {kota}")

profil(umur=20, nama="Alya", kota="Bandung")
```

### Campuran

Positional harus sebelum keyword.

```python
profil("Alya", kota="Bandung", umur=20)  # OK
# profil(nama="Alya", 20, "Bandung")     # SyntaxError
```

---

## 5. Default Parameter Value

Parameter bisa punya nilai default.

```python
def sapa(nama, sapaan="Halo"):
    print(f"{sapaan}, {nama}!")

sapa("Alya")              # Halo, Alya!
sapa("Budi", "Selamat pagi")  # Selamat pagi, Budi!
```

> Parameter dengan default harus diletakkan setelah parameter tanpa default.

```python
# def salah(a=1, b):  # SyntaxError
def benar(a, b=1):     # OK
    return a + b
```

### Hati-hati: Default Mutable

Jangan gunakan list/dict sebagai default value secara langsung.

```python
# Bermasalah
def tambah_item(item, items=[]):
    items.append(item)
    return items

print(tambah_item("a"))  # ['a']
print(tambah_item("b"))  # ['a', 'b'] - tidak terduga!

# Benar
def tambah_item_aman(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

---

## 6. `return`

`return` mengembalikan nilai ke pemanggil dan menghentikan fungsi.

```python
def kuadrat(x):
    return x * x

print(kuadrat(5))  # 25
```

### Return Banyak Nilai

Python mengembalikan tuple.

```python
def statistik(angka):
    return min(angka), max(angka), sum(angka) / len(angka)

mn, mx, avg = statistik([10, 20, 30, 40])
print(mn, mx, avg)  # 10 40 25.0
```

### Return Awal (Guard Clause)

```python
def bagi(a, b):
    if b == 0:
        return None
    return a / b

print(bagi(10, 2))  # 5.0
print(bagi(10, 0))  # None
```

### Tanpa Return

```python
def log_pesan(pesan):
    print(f"[LOG] {pesan}")
    # return None implisit
```

---

## 7. `*args` dan `**kwargs`

### `*args` - Argumen Posisional Variabel

```python
def jumlahkan(*args):
    total = 0
    for n in args:
        total += n
    return total

print(jumlahkan(1, 2, 3))       # 6
print(jumlahkan(5, 10, 15, 20)) # 50
```

`args` berupa tuple.

### `**kwargs` - Argumen Keyword Variabel

```python
def cetak_profil(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")

cetak_profil(nama="Alya", umur=20, kota="Bandung")
```

`kwargs` berupa dict.

### Kombinasi

Urutan: positional, `*args`, keyword-only, `**kwargs`.

```python
def demo(a, b, *args, opsi="default", **kwargs):
    print(a, b)
    print(args)
    print(opsi)
    print(kwargs)

demo(1, 2, 3, 4, opsi="X", mode="test")
```

---

## 8. Scope Variabel

Scope menentukan di mana variabel bisa diakses.

| Scope | Keterangan |
|---|---|
| **Local** | Di dalam fungsi |
| **Enclosing** | Di fungsi luar (nested function) |
| **Global** | Di level modul/file |
| **Built-in** | Nama bawaan Python (`print`, `len`, dll) |

```python
x = "global"  # global

def fungsi():
    x = "local"  # local, tidak mengubah global
    print("di fungsi:", x)

fungsi()
print("di luar:", x)
```

Output:

```text
di fungsi: local
di luar: global
```

### `global` dan `nonlocal`

```python
counter = 0

def tambah_counter():
    global counter
    counter += 1

tambah_counter()
print(counter)  # 1
```

> Gunakan `global` seperlunya. Terlalu banyak state global membuat kode sulit dilacak.

---

## 9. Docstring

Docstring mendokumentasikan fungsi. Ditulis sebagai string di baris pertama fungsi.

```python
def luas_persegi(sisi):
    """Menghitung luas persegi.

    Args:
        sisi: Panjang sisi persegi.

    Returns:
        Luas persegi (sisi * sisi).
    """
    return sisi * sisi

print(luas_persegi(4))  # 16
print(luas_persegi.__doc__)
help(luas_persegi)
```

---

## 10. Lambda (Fungsi Anonim)

Lambda adalah fungsi kecil satu ekspresi.

```python
kuadrat = lambda x: x * x
print(kuadrat(5))  # 25

tambah = lambda a, b: a + b
print(tambah(2, 3))  # 5
```

Sering dipakai dengan `sorted`, `map`, `filter`:

```python
data = ["apel", "Jeruk", "mangga"]
print(sorted(data, key=lambda s: s.lower()))

angka = [1, 2, 3, 4, 5]
genap = list(filter(lambda x: x % 2 == 0, angka))
kuadrat = list(map(lambda x: x**2, angka))
```

> Gunakan lambda untuk fungsi sederhana. Jika logika kompleks, gunakan `def`.

---

## 11. Fungsi sebagai Nilai (First-Class Function)

Fungsi bisa disimpan di variabel, dikirim sebagai argumen, dan dikembalikan.

```python
def sapa(nama):
    return f"Halo, {nama}"

def jalankan(fungsi, nilai):
    return fungsi(nilai)

print(jalankan(sapa, "Alya"))
```

---

## 12. Contoh Program Lengkap

```python
# kalkulator_fungsi.py

def tambah(a, b):
    """Mengembalikan hasil penjumlahan."""
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    """Mengembalikan hasil bagi, atau None jika b == 0."""
    if b == 0:
        return None
    return a / b

def tampilkan_menu():
    """Prosedur: menampilkan menu."""
    print("\n=== Kalkulator ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Keluar")

while True:
    tampilkan_menu()
    pilihan = input("Pilih: ").strip()

    if pilihan == "5":
        print("Sampai jumpa!")
        break

    if pilihan not in {"1", "2", "3", "4"}:
        print("Pilihan tidak valid")
        continue

    a = float(input("Angka pertama: "))
    b = float(input("Angka kedua: "))

    operasi = {
        "1": ("+", tambah),
        "2": ("-", kurang),
        "3": ("*", kali),
        "4": ("/", bagi),
    }

    simbol, fungsi = operasi[pilihan]
    hasil = fungsi(a, b)

    if hasil is None:
        print("Error: tidak bisa membagi dengan nol")
    else:
        print(f"Hasil: {a} {simbol} {b} = {hasil}")
```

---

## Ringkasan

- `def` mendefinisikan fungsi/prosedur. Prosedur di Python = fungsi yang tidak mengembalikan nilai bermakna (`None`).
- `return` mengirim nilai kembali dan mengakhiri fungsi.
- Parameter bisa positional, keyword, default, `*args`, `**kwargs`.
- Pahami scope (local/global) dan hindari default mutable.
- Docstring mendokumentasikan fungsi; lambda untuk fungsi kecil satu ekspresi.

## Latihan

1. Buat fungsi `is_genap(n)` yang mengembalikan `True/False`.
2. Buat fungsi `hitung_rata_rata(*angka)` yang mengembalikan rata-rata.
3. Buat prosedur `cetak_tabel_perkalian(n)` yang mencetak tabel perkalian 1..n.
4. Buat fungsi `konversi_suhu(nilai, dari, ke)` yang mendukung C/F/K.

---

**Sebelumnya:** [Bab 6 - Percabangan & Perulangan](06-percabangan-perulangan.md) | **Selanjutnya:** [Bab 8 - Best Practices & Cheatsheet](08-best-practices-cheatsheet.md)
