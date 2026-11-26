# Bab 3: Operator & Ekspresi

## Tujuan Pembelajaran
- Menggunakan operator aritmatika, perbandingan, logika, dan assignment
- Memahami operator membership dan identity
- Memahami urutan evaluasi (operator precedence)

---

## 1. Operator Aritmatika

| Operator | Nama | Contoh | Hasil |
|---|---|---|---|
| `+` | Penjumlahan | `5 + 2` | `7` |
| `-` | Pengurangan | `5 - 2` | `3` |
| `*` | Perkalian | `5 * 2` | `10` |
| `/` | Pembagian | `5 / 2` | `2.5` |
| `//` | Floor division | `5 // 2` | `2` |
| `%` | Modulus (sisa) | `5 % 2` | `1` |
| `**` | Pangkat | `5 ** 2` | `25` |

```python
a = 17
b = 3
print(a + b)   # 20
print(a / b)   # 5.666...
print(a // b)  # 5
print(a % b)   # 2
print(a ** b)  # 4913
```

> `/` selalu menghasilkan `float` di Python 3.

---

## 2. Operator Perbandingan

Menghasilkan `True` atau `False`.

| Operator | Arti | Contoh | Hasil |
|---|---|---|---|
| `==` | Sama dengan | `5 == 5` | `True` |
| `!=` | Tidak sama | `5 != 3` | `True` |
| `>` | Lebih besar | `5 > 3` | `True` |
| `<` | Lebih kecil | `5 < 3` | `False` |
| `>=` | Lebih besar/sama | `5 >= 5` | `True` |
| `<=` | Lebih kecil/sama | `3 <= 5` | `True` |

```python
x = 10
print(x == 10)  # True
print(x != 5)   # True
print(x > 20)   # False
```

Bisa juga untuk string (berdasarkan urutan leksikografis/Unicode):

```python
print("apel" < "jeruk")  # True
print("A" < "a")         # True
```

---

## 3. Operator Logika

| Operator | Arti | Contoh | Hasil |
|---|---|---|---|
| `and` | True jika keduanya True | `True and False` | `False` |
| `or` | True jika salah satu True | `True or False` | `True` |
| `not` | Membalik nilai | `not True` | `False` |

```python
umur = 20
punya_sim = True

print(umur >= 17 and punya_sim)  # True
print(umur < 17 or punya_sim)    # True
print(not punya_sim)             # False
```

### Short-circuit

- `and`: jika kiri `False`, kanan tidak dievaluasi.
- `or`: jika kiri `True`, kanan tidak dievaluasi.

```python
user = None
# Aman karena short-circuit:
print(user is not None and user.name == "Alya")
```

---

## 4. Operator Assignment

| Operator | Contoh | Ekuivalen |
|---|---|---|
| `=` | `x = 5` | - |
| `+=` | `x += 2` | `x = x + 2` |
| `-=` | `x -= 2` | `x = x - 2` |
| `*=` | `x *= 2` | `x = x * 2` |
| `/=` | `x /= 2` | `x = x / 2` |
| `//=` | `x //= 2` | `x = x // 2` |
| `%=` | `x %= 2` | `x = x % 2` |
| `**=` | `x **= 2` | `x = x ** 2` |

```python
x = 10
x += 5   # 15
x *= 2   # 30
x -= 10  # 20
print(x)
```

---

## 5. Operator Identity

Mengecek apakah dua variabel merujuk ke objek yang sama di memori.

| Operator | Arti |
|---|---|
| `is` | Objek sama |
| `is not` | Objek berbeda |

```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a == c)   # True  (nilainya sama)
print(a is c)   # False (objek berbeda)
print(a is b)   # True  (objek sama)
print(a is not c) # True
```

> Gunakan `==` untuk membandingkan nilai. Gunakan `is` terutama untuk `None`.

---

## 6. Operator Membership

Mengecek apakah elemen ada dalam sequence/collection.

| Operator | Arti |
|---|---|
| `in` | Ada di dalam |
| `not in` | Tidak ada di dalam |

```python
buah = ["apel", "jeruk", "mangga"]
print("apel" in buah)      # True
print("pisang" not in buah) # True

teks = "python"
print("py" in teks)        # True
```

---

## 7. Operator Bitwise (Sekilas)

Jarang dipakai pemula, tapi penting diketahui.

| Operator | Arti | Contoh |
|---|---|---|
| `&` | AND | `5 & 3` = `1` |
| `|` | OR | `5 | 3` = `7` |
| `^` | XOR | `5 ^ 3` = `6` |
| `~` | NOT | `~5` = `-6` |
| `<<` | Shift kiri | `5 << 1` = `10` |
| `>>` | Shift kanan | `5 >> 1` = `2` |

---

## 8. Operator Precedence (Urutan Prioritas)

Python mengevaluasi operator dengan urutan prioritas. Gunakan tanda kurung `()` untuk kejelasan.

| Prioritas (tinggi -> rendah) | Operator |
|---|---|
| 1 | `()` |
| 2 | `**` |
| 3 | `+x`, `-x`, `~x` (unary) |
| 4 | `*`, `/`, `//`, `%` |
| 5 | `+`, `-` |
| 6 | `<<`, `>>` |
| 7 | `&` |
| 8 | `^` |
| 9 | `|` |
| 10 | `==`, `!=`, `>`, `<`, `>=`, `<=`, `is`, `in` |
| 11 | `not` |
| 12 | `and` |
| 13 | `or` |

```python
print(2 + 3 * 4)      # 14, bukan 20
print((2 + 3) * 4)    # 20
print(2 ** 3 ** 2)    # 512, ** right-associative: 2 ** (3**2)
```

---

## 9. Contoh Program

```python
# kalkulator_sederhana.py
harga = 50000
qty = 3
diskon_persen = 10

subtotal = harga * qty
diskon = subtotal * diskon_persen / 100
total = subtotal - diskon

print("Subtotal:", subtotal)
print("Diskon:", diskon)
print("Total:", total)

punya_member = True
gratis_ongkir = total >= 100000 and punya_member
print("Gratis ongkir:", gratis_ongkir)
```

---

## Ringkasan

- Aritmatika: `+ - * / // % **`.
- Perbandingan menghasilkan bool; logika `and/or/not` mendukung short-circuit.
- Gunakan `==` untuk nilai, `is` untuk identitas/`None`, `in` untuk keanggotaan.
- Gunakan `()` untuk memperjelas precedence.

## Latihan

1. Hitung luas dan keliling lingkaran dengan `r = 7` dan `pi = 3.14159`.
2. Cek apakah angka `n` genap dan lebih besar dari 10.
3. Diberi `a = [1,2]`, `b = a`, `c = [1,2]`, jelaskan hasil `a == c`, `a is c`, `a is b`.

---

**Sebelumnya:** [Bab 2 - Sintaks, Variabel, Tipe Data](02-sintaks-variabel-tipe-data.md) | **Selanjutnya:** [Bab 4 - Input, Output, & String](04-input-output-string.md)
