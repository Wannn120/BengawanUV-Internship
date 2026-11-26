# Bab 9: Stack & Queue

## Tujuan Pembelajaran
- Memahami konsep struktur data Stack (LIFO) dan Queue (FIFO)
- Mengimplementasikan Stack di Python dengan `list` dan `collections.deque`
- Mengimplementasikan Queue di Python dengan `collections.deque` dan `queue.Queue`
- Memilih struktur data yang tepat berdasarkan kebutuhan

---

## 1. Konsep Stack dan Queue

**Stack** dan **Queue** adalah struktur data linear yang mengatur urutan masuk/keluar data.

| Aspek | Stack | Queue |
|---|---|---|
| **Prinsip** | LIFO (Last In, First Out) | FIFO (First In, First Out) |
| **Masuk** | Push (ke atas/top) | Enqueue (ke belakang/rear) |
| **Keluar** | Pop (dari atas/top) | Dequeue (dari depan/front) |
| **Lihat elemen teratas/terdepan** | Peek/Top | Front/Peek |
| **Analogi** | Tumpukan piring, tombol Undo | Antrian loket, printer queue |

```text
STACK (LIFO)                    QUEUE (FIFO)

   push -> [ D ] <- pop         enqueue -> [ D ][ C ][ B ][ A ] -> dequeue
           [ C ]                           rear              front
           [ B ]
           [ A ]
          bottom
```

---

## 2. Stack

### 2.1 Stack dengan `list`

`list` Python mendukung operasi stack secara efisien di ujung kanan dengan `append()` dan `pop()`.

```python
stack = []

# Push
stack.append("A")
stack.append("B")
stack.append("C")
print(stack)        # ['A', 'B', 'C']

# Peek (lihat top)
top = stack[-1]
print(top)          # C

# Pop
item = stack.pop()
print(item)         # C
print(stack)        # ['A', 'B']

# Cek kosong
print(len(stack) == 0)   # False
print(not stack)         # False (idiom Python)
```

> **Penting:** Gunakan `append()`/`pop()` di ujung **kanan**. Hindari `insert(0, x)`/`pop(0)` untuk stack karena itu operasi O(n).

### 2.2 Stack dengan `collections.deque`

`deque` (double-ended queue) juga efisien untuk stack dan secara eksplisit thread-safe untuk operasi tertentu.

```python
from collections import deque

stack = deque()
stack.append("halaman-1")
stack.append("halaman-2")
stack.append("halaman-3")

print(stack.pop())    # halaman-3
print(stack[-1])      # halaman-2
```

### 2.3 Contoh Stack: Validasi Kurung

```python
def kurung_seimbang(teks):
    """Mengembalikan True jika kurung (), {}, [] seimbang."""
    pasangan = {')': '(', '}': '{', ']': '['}
    stack = []

    for ch in teks:
        if ch in '({[':
            stack.append(ch)        # push
        elif ch in ')}]':
            if not stack or stack[-1] != pasangan[ch]:
                return False
            stack.pop()             # pop pasangan yang cocok

    return len(stack) == 0

print(kurung_seimbang("{[()]}"))   # True
print(kurung_seimbang("{[(])}"))   # False
print(kurung_seimbang("((()))"))   # True
print(kurung_seimbang("(()"))      # False
```

### 2.4 Contoh Stack: Undo Sederhana

```python
aksi = []
aksi.append("ketik: Halo")
aksi.append("ketik: Dunia")
aksi.append("hapus: Dunia")

print("Aksi terakhir:", aksi.pop())  # undo
print("Sisa aksi:", aksi)
```

---

## 3. Queue

### 3.1 Queue dengan `collections.deque` (Direkomendasikan)

`deque` dioptimalkan untuk append/pop di kedua ujung dengan kompleksitas O(1).

```python
from collections import deque

queue = deque()

# Enqueue (masuk ke belakang)
queue.append("Antrian-1")
queue.append("Antrian-2")
queue.append("Antrian-3")
print(queue)            # deque(['Antrian-1', 'Antrian-2', 'Antrian-3'])

# Peek front
print(queue[0])         # Antrian-1

# Dequeue (keluar dari depan)
item = queue.popleft()
print(item)             # Antrian-1
print(queue)            # deque(['Antrian-2', 'Antrian-3'])

# Cek kosong
print(len(queue) == 0)
```

> **Penting:** Jangan gunakan `list.pop(0)` untuk queue besar karena menggeser semua elemen (O(n)). Gunakan `deque.popleft()` (O(1)).

### 3.2 Kenapa `list` Kurang Ideal untuk Queue?

```python
# Kurang efisien untuk queue:
queue = ["A", "B", "C"]
queue.append("D")   # O(1) - OK
queue.pop(0)        # O(n) - harus geser B, C, D ke kiri

# Lebih efisien:
from collections import deque
queue = deque(["A", "B", "C"])
queue.append("D")   # O(1)
queue.popleft()     # O(1)
```

### 3.3 Queue dengan `queue.Queue`

`queue.Queue` dirancang untuk komunikasi aman antar thread (thread-safe). Cocok untuk producer-consumer.

```python
from queue import Queue

q = Queue()

# Enqueue
q.put("tugas-1")
q.put("tugas-2")
q.put("tugas-3")

print(q.qsize())      # 3
print(q.empty())      # False

# Dequeue
print(q.get())        # tugas-1
print(q.get())        # tugas-2
print(q.qsize())      # 1
```

Catatan: `q.get()` secara default **blocking** jika queue kosong. Untuk non-blocking, gunakan `q.get_nowait()` atau `q.get(timeout=...)` dan tangani exception.

```python
from queue import Queue, Empty

q = Queue()
try:
    item = q.get_nowait()
except Empty:
    print("Queue kosong")
```

### 3.4 Contoh Queue: Simulasi Antrian

```python
from collections import deque

antrian = deque()

def datang(nama):
    antrian.append(nama)
    print(f"{nama} masuk antrian. Antrian: {list(antrian)}")

def layani():
    if not antrian:
        print("Antrian kosong")
        return
    nama = antrian.popleft()
    print(f"Melayani {nama}. Sisa: {list(antrian)}")

datang("Alya")
datang("Budi")
datang("Citra")
layani()
datang("Dina")
layani()
layani()
layani()
```

---

## 4. Variasi: Deque (Double-Ended Queue)

`deque` bisa menambah/hapus dari kedua ujung.

```python
from collections import deque

d = deque([2, 3, 4])
d.appendleft(1)    # tambah di kiri
d.append(5)        # tambah di kanan
print(d)           # deque([1, 2, 3, 4, 5])

d.popleft()        # hapus kiri
d.pop()            # hapus kanan
print(d)           # deque([2, 3, 4])
```

Deque juga mendukung `maxlen`:

```python
from collections import deque

riwayat = deque(maxlen=3)
for i in range(5):
    riwayat.append(i)
    print(list(riwayat))

# [0]
# [0, 1]
# [0, 1, 2]
# [1, 2, 3]  <- 0 terbuang otomatis
# [2, 3, 4]  <- 1 terbuang otomatis
```

---

## 5. Perbandingan dan Kapan Dipakai

| Kebutuhan | Pilihan | Alasan |
|---|---|---|
| Stack sederhana | `list` + `append/pop` | Bawaan, cepat di ujung kanan |
| Stack/Queue umum | `collections.deque` | O(1) di kedua ujung |
| Queue antar thread | `queue.Queue` | Thread-safe, blocking get/put |
| Queue prioritas | `queue.PriorityQueue` / `heapq` | Item dengan prioritas tertinggi keluar dulu |
| Riwayat N terakhir | `deque(maxlen=N)` | Otomatis buang data lama |

### Kompleksitas

| Operasi | `list` (akhir) | `list` (awal) | `deque` (ujung) |
|---|---|---|---|
| Append/Push | O(1) amortized | O(n) | O(1) |
| Pop | O(1) | O(n) | O(1) |
| Peek | O(1) | O(1) | O(1) |

---

## 6. Contoh: Queue Prioritas Sederhana

```python
import heapq

pq = []
heapq.heappush(pq, (2, "tugas-normal"))
heapq.heappush(pq, (1, "tugas-urgent"))
heapq.heappush(pq, (3, "tugas-rendah"))

while pq:
    prioritas, tugas = heapq.heappop(pq)
    print(prioritas, tugas)

# 1 tugas-urgent
# 2 tugas-normal
# 3 tugas-rendah
```

> Angka lebih kecil = prioritas lebih tinggi (min-heap).

---

## Ringkasan

- **Stack = LIFO**: terakhir masuk, pertama keluar. Gunakan `list.append()` dan `list.pop()`.
- **Queue = FIFO**: pertama masuk, pertama keluar. Gunakan `collections.deque.append()` dan `deque.popleft()`.
- Hindari `list.pop(0)` untuk queue karena O(n).
- `queue.Queue` cocok untuk skenario multi-thread.
- Pilih struktur data berdasarkan pola akses, bukan kebiasaan.

## Latihan

1. Implementasikan fungsi `balik_kata(kata)` menggunakan stack.
2. Simulasikan antrian printer: 5 dokumen masuk, proses 2 dokumen, tambah 2 dokumen, proses semua.
3. Buat program cek kurung seimbang yang juga menampilkan posisi error pertama.
4. Gunakan `deque(maxlen=5)` untuk menyimpan 10 input terakhir user, lalu tampilkan isinya setiap input.

---

**Sebelumnya:** [Bab 8 - Best Practices & Cheatsheet](08-best-practices-cheatsheet.md) | **Selanjutnya:** [Bab 10 - Program Modular](10-modularitas.md) | **Kembali ke Index:** [README](../README.md)
