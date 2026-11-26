# Bab 4: Input, Output, & String

## Tujuan Pembelajaran
- Menampilkan output dengan `print()`
- Menerima input dari user dengan `input()`
- Memformat string dengan f-string dan metode lain
- Memanipulasi string dengan method umum

---

## 1. Output dengan `print()`

```python
print("Halo")
print("Halo", "Dunia")          # default dipisah spasi
print("Halo", "Dunia", sep="-") # Halo-Dunia
print("Baris 1", end=" ")
print("Baris 2")                 # Baris 1 Baris 2
print()                          # baris kosong
```

Parameter penting:
- `sep`: pemisah antar argumen (default spasi)
- `end`: akhiran (default newline `\n`)

---

## 2. Input dengan `input()`

`input()` selalu mengembalikan **string**.

```python
nama = input("Masukkan nama: ")
print("Halo,", nama)
```

Konversi jika butuh angka:

```python
umur = input("Umur: ")        # "20" (string)
umur = int(umur)              # 20 (int)

# atau satu baris
harga = float(input("Harga: "))
```

Validasi sederhana:

```python
nilai_str = input("Nilai: ")
if nilai_str.isdigit():
    nilai = int(nilai_str)
    print("Nilai:", nilai)
else:
    print("Input harus angka bulat positif")
```

---

## 3. String Formatting

### F-string (Direkomendasikan, Python 3.6+)

```python
nama = "Alya"
umur = 20
ipk = 3.756

print(f"Nama: {nama}")
print(f"Umur: {umur} tahun")
print(f"IPK: {ipk:.2f}")          # 2 angka desimal
print(f"Total: {1000000:,}")      # pemisah ribuan: 1,000,000
print(f"{'kiri':<10}|")           # rata kiri
print(f"{'kanan':>10}|")          # rata kanan
print(f"{'tengah':^10}|")         # rata tengah
```

Ekspresi di dalam f-string:

```python
a, b = 5, 3
print(f"{a} + {b} = {a + b}")
```

### `str.format()`

```python
print("Nama: {}, Umur: {}".format("Budi", 21))
print("Nama: {n}, Umur: {u}".format(n="Budi", u=21))
print("Pi: {:.3f}".format(3.14159))
```

### % Formatting (Gaya Lama)

```python
print("Nama: %s, Umur: %d" % ("Budi", 21))
```

> Gunakan f-string untuk kode baru: lebih ringkas dan mudah dibaca.

---

## 4. Escape Characters

| Escape | Arti |
|---|---|
| `\n` | Newline |
| `\t` | Tab |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |

```python
print("Baris 1\nBaris 2")
print("Kol1\tKol2")
print("Path: C:\\Users\\Nama")  # Windows path
```

Raw string (berguna untuk regex/path pattern):

```python
print(r"C:\Users\Nama\folder")  # backslash tidak di-escape
```

---

## 5. Method String Umum

```python
s = "  Belajar Python  "

print(s.strip())        # "Belajar Python"
print(s.lower())        # "  belajar python  "
print(s.upper())        # "  BELAJAR PYTHON  "
print(s.replace("Python", "Git"))  # "  Belajar Git  "
print(s.split())        # ['Belajar', 'Python']
print("-".join(["a","b","c"]))     # "a-b-c"
print("python".startswith("py"))   # True
print("python".endswith("on"))     # True
print("python".find("th"))         # 2
print("python".find("x"))          # -1
print("python".count("o"))         # 1
```

### Cek Isi String

```python
print("123".isdigit())   # True
print("abc".isalpha())   # True
print("abc123".isalnum())# True
print("   ".isspace())   # True
```

---

## 6. Slicing dan Indexing

```python
teks = "Python"
#        P  y  t  h  o  n
#        0  1  2  3  4  5
#       -6 -5 -4 -3 -2 -1

print(teks[0])      # P
print(teks[-1])     # n
print(teks[0:2])    # Py
print(teks[2:])     # thon
print(teks[:4])     # Pyth
print(teks[::2])    # Pto
print(teks[::-1])   # nohtyP (reverse)
```

---

## 7. Contoh Program

```python
# biodata.py
nama = input("Nama: ").strip().title()
tahun_lahir = int(input("Tahun lahir: "))
tahun_ini = 2026
umur = tahun_ini - tahun_lahir

print(f"\nHalo, {nama}!")
print(f"Perkiraan umur kamu: {umur} tahun")

if nama.lower().startswith("a"):
    print("Nama kamu diawali huruf A.")
```

---

## Ringkasan

- `print()` menampilkan output; `input()` membaca input sebagai string.
- F-string adalah cara format modern dan paling nyaman.
- String punya banyak method: `strip`, `lower`, `upper`, `split`, `join`, `replace`, `find`.
- String immutable; slicing membuat string baru.

## Latihan

1. Minta nama dan dua angka dari user, tampilkan hasil penjumlahan dengan f-string.
2. Ambil string `"Belajar Python Dasar"`, tampilkan versi upper, lower, dan jumlah kata.
3. Format harga `1250000` menjadi `Rp 1,250,000`.

---

**Sebelumnya:** [Bab 3 - Operator & Ekspresi](03-operator-ekspresi.md) | **Selanjutnya:** [Bab 5 - Struktur Data Dasar](05-struktur-data.md)
