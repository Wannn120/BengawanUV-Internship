# Bab 6: Percabangan & Perulangan

## Tujuan Pembelajaran
- Mengontrol alur program dengan `if`, `elif`, `else`
- Menggunakan perulangan `for` dan `while`
- Mengendalikan loop dengan `break`, `continue`, `pass`
- Memahami `range()` dan pola iterasi umum

---

## 1. Percabangan `if / elif / else`

```python
nilai = 85

if nilai >= 90:
    print("A")
elif nilai >= 80:
    print("B")
elif nilai >= 70:
    print("C")
else:
    print("Perlu belajar lagi")
```

Aturan:
- Kondisi dievaluasi dari atas ke bawah.
- Blok yang kondisi-nya `True` pertama akan dijalankan.
- `elif` dan `else` opsional.
- Indentasi menentukan blok.

### Kondisi dengan Operator Logika

```python
umur = 20
punya_ktp = True

if umur >= 17 and punya_ktp:
    print("Boleh daftar")
else:
    print("Belum memenuhi syarat")
```

### Nested If

```python
username = "admin"
password = "1234"

if username == "admin":
    if password == "1234":
        print("Login berhasil")
    else:
        print("Password salah")
else:
    print("User tidak ditemukan")
```

> Terlalu banyak nested if membuat kode sulit dibaca. Pertimbangkan guard clause atau refactor.

### Ternary Expression

```python
umur = 18
status = "dewasa" if umur >= 18 else "belum dewasa"
print(status)
```

---

## 2. Perulangan `for`

`for` digunakan untuk iterasi atas sequence/iterable.

```python
buah = ["apel", "jeruk", "mangga"]
for item in buah:
    print(item)
```

### Iterasi String

```python
for ch in "Python":
    print(ch)
```

### Iterasi Dict

```python
mhs = {"nama": "Alya", "umur": 20}
for key, value in mhs.items():
    print(key, "=", value)
```

---

## 3. `range()`

`range()` menghasilkan urutan angka (lazy, bukan list).

```python
range(stop)             # 0 .. stop-1
range(start, stop)      # start .. stop-1
range(start, stop, step)
```

```python
for i in range(5):
    print(i)            # 0 1 2 3 4

for i in range(2, 6):
    print(i)            # 2 3 4 5

for i in range(0, 10, 2):
    print(i)            # 0 2 4 6 8

for i in range(5, 0, -1):
    print(i)            # 5 4 3 2 1
```

### `enumerate()`

Butuh index dan value sekaligus:

```python
nama = ["Alya", "Budi", "Citra"]
for i, n in enumerate(nama, start=1):
    print(i, n)
```

### `zip()`

Iterasi beberapa sequence bersamaan:

```python
nama = ["Alya", "Budi"]
nilai = [90, 85]
for n, v in zip(nama, nilai):
    print(n, v)
```

---

## 4. Perulangan `while`

`while` berjalan selama kondisi `True`.

```python
i = 1
while i <= 5:
    print(i)
    i += 1
```

> Pastikan ada perubahan kondisi agar tidak infinite loop.

### Contoh Input Loop

```python
while True:
    jawaban = input("Ketik 'q' untuk keluar: ")
    if jawaban.lower() == 'q':
        print("Bye!")
        break
    print("Kamu mengetik:", jawaban)
```

---

## 5. `break`, `continue`, `pass`

| Keyword | Fungsi |
|---|---|
| `break` | Keluar dari loop saat ini |
| `continue` | Lewati sisa iterasi, lanjut ke iterasi berikutnya |
| `pass` | Placeholder, tidak melakukan apa-apa |

```python
# break
for i in range(10):
    if i == 5:
        break
    print(i)  # 0-4

# continue
for i in range(5):
    if i == 2:
        continue
    print(i)  # 0,1,3,4

# pass
for i in range(3):
    if i == 1:
        pass  # nanti diisi
    print(i)
```

### `else` pada Loop

Blok `else` di loop dijalankan jika loop selesai **tanpa** `break`.

```python
for n in [2, 4, 6, 8]:
    if n % 2 == 1:
        print("Ada ganjil")
        break
else:
    print("Semua genap")  # ini dieksekusi
```

---

## 6. Pola Umum

### Akumulasi

```python
total = 0
for n in [10, 20, 30]:
    total += n
print(total)  # 60
```

### Mencari Nilai

```python
angka = [4, 7, 2, 9, 1]
maks = angka[0]
for n in angka:
    if n > maks:
        maks = n
print(maks)  # 9
```

### Filtering

```python
angka = [1, 2, 3, 4, 5, 6]
genap = []
for n in angka:
    if n % 2 == 0:
        genap.append(n)
print(genap)
```

### Nested Loop

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="  ")
    print()
```

---

## 7. Contoh Program

```python
# tebak_angka.py
rahasia = 7
percobaan = 0

while True:
    tebakan = int(input("Tebak angka 1-10: "))
    percobaan += 1

    if tebakan == rahasia:
        print(f"Benar! Kamu butuh {percobaan} percobaan.")
        break
    elif tebakan < rahasia:
        print("Terlalu kecil")
    else:
        print("Terlalu besar")
```

---

## Ringkasan

- `if/elif/else` untuk percabangan; kondisi dievaluasi berurutan.
- `for` untuk iterasi iterable; `while` untuk loop berbasis kondisi.
- `break` keluar loop, `continue` lewati iterasi, `pass` placeholder.
- Gunakan `range`, `enumerate`, `zip` untuk pola iterasi yang bersih.

## Latihan

1. Cetak angka 1-100, tapi untuk kelipatan 3 cetak "Fizz", kelipatan 5 "Buzz", kelipatan keduanya "FizzBuzz".
2. Minta daftar angka dari user (dipisah spasi), hitung total, rata-rata, min, max.
3. Buat program login sederhana dengan maksimal 3 percobaan.

---

**Sebelumnya:** [Bab 5 - Struktur Data Dasar](05-struktur-data.md) | **Selanjutnya:** [Bab 7 - Fungsi & Prosedur](07-fungsi-prosedur.md)
