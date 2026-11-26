# Bab 4: Mask, Blur, Erode, dan Dilate

## Mask adalah peta area kandidat

Hasil threshold HSV biasanya berupa gambar satu kanal: putih menandai piksel yang cocok dengan rentang warna dan hitam menandai piksel lain. Mask yang ideal berisi objek sebagai area putih yang utuh, tetapi noise, pantulan, dan warna latar dapat menghasilkan bintik atau lubang.

## Blur

Repo1 memakai Gaussian blur sebelum threshold untuk meredam variasi/noise kecil:

```python
blurred = cv2.GaussianBlur(frame, (11, 11), 0)
```

Ukuran kernel Gaussian harus ganjil. Blur dapat membantu menstabilkan threshold, tetapi terlalu besar dapat mengaburkan batas objek dan detail.

## Erode

`cv2.erode()` mengikis atau mengecilkan area putih pada mask. Ini dapat menghapus bintik putih kecil dan memisahkan area yang tersambung tipis. Jika terlalu kuat, objek kecil juga ikut hilang.

## Dilate

`cv2.dilate()` memperbesar area putih. Ini dapat mengisi celah kecil atau mengembalikan ukuran area setelah erode, tetapi dapat menyambungkan objek yang seharusnya terpisah.

Repo1 menjalankan erode lalu dilate:

```python
kernel = np.ones((5, 5), np.uint8)
mask = cv2.erode(mask, kernel, iterations=2)
mask = cv2.dilate(mask, kernel, iterations=2)
```

Urutan ini mirip operasi **opening**: membantu menyingkirkan noise putih kecil, lalu memperbesar kembali area yang tersisa. Hasilnya bergantung pada ukuran kernel, jumlah iterasi, ukuran objek, serta kualitas mask awal.

## Kernel dan iterasi

- **Kernel** menentukan lingkungan piksel yang dipakai dalam operasi morfologi.
- **Iterasi** menentukan berapa kali operasi diterapkan.
- Kernel/iterasi lebih besar memberi efek lebih kuat dan dapat menghapus atau menggabungkan objek.

Jangan berasumsi bahwa erode/dilate selalu harus digunakan. Jika threshold sudah bersih, operasinya bisa tidak diperlukan. Bandingkan mask sebelum dan sesudah.

## Bedakan dari blur

Blur meratakan nilai piksel pada gambar. Erode dan dilate mengubah bentuk area foreground di mask biner berdasarkan kernel.

## Pola lengkap Repo1

```python
blurred = cv2.GaussianBlur(frame, (11, 11), 0)
hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, lower, upper)
mask = cv2.erode(mask, kernel, iterations=2)
mask = cv2.dilate(mask, kernel, iterations=2)
```

## Latihan

1. Tampilkan mask mentah dan mask setelah morphology berdampingan.
2. Coba kernel `3×3`, `5×5`, dan jumlah iterasi berbeda.
3. Catat kapan bintik hilang, kapan bola mulai mengecil/hilang, atau kapan dua benda menyatu.

**Sebelumnya:** [Bab 3 - Warna HSV](03-warna-hsv.md) | **Selanjutnya:** [Bab 5 - Kontur dan Deteksi Bola](05-kontur-deteksi-bola.md)
