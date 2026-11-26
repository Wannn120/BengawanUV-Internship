# Bab 5: Kontur dan Deteksi Bola

## Apa itu contour?

Contour adalah kurva batas yang mengelilingi area foreground pada gambar, biasanya mask biner. OpenCV dapat menemukannya dengan `cv2.findContours()`:

```python
contours, hierarchy = cv2.findContours(
    mask,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE,
)
```

`RETR_EXTERNAL` mengambil contour terluar. `CHAIN_APPROX_SIMPLE` mengurangi titik-titik berulang pada garis batas.

## Memilih kandidat terbesar

Di `kontur.py` dan `pipeline.py`, kode memilih contour dengan luas terbesar:

```python
largest = max(contours, key=cv2.contourArea)
```

Ini sederhana bila hanya ada satu bola yang terlihat. Tetapi objek lain dengan warna yang sama dapat menjadi contour terbesar dan salah dianggap bola.

## Menghitung pusat dan radius

`cv2.minEnclosingCircle()` mencari lingkaran terkecil yang membungkus contour:

```python
(x, y), radius = cv2.minEnclosingCircle(largest)
if radius >= MIN_RADIUS:
    ball = (int(x), int(y), int(radius))
```

Program Repo1 memakai radius minimum `10` piksel untuk menolak kandidat kecil yang mungkin noise. Ambang ini harus disesuaikan dengan resolusi kamera dan ukuran objek di gambar.

Hasil `(x, y, radius)` adalah estimasi posisi dan ukuran dalam piksel. Ini belum mengidentifikasi objek dengan pemahaman kelas seperti “bola”; aturan warna dan bentuklah yang membuat kandidat dianggap bola.

## Tidak ada kandidat

Jika daftar contour kosong, fungsi mengembalikan `None`. Memeriksa kondisi ini penting agar kode tidak memanggil `max()` pada daftar kosong.

## Menampilkan hasil

```python
cv2.drawContours(frame, contours, -1, (0, 255, 0), 2)
cv2.circle(frame, (x, y), radius, (0, 255, 255), 3)
cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)
```

## Keterbatasan

- Memilih satu contour terbesar berarti script saat ini hanya mengembalikan satu kandidat.
- Warna latar yang cocok dapat memunculkan false positive.
- Pantulan, bayangan, oklusi, dan mask yang buruk memengaruhi bentuk contour.
- Lingkaran pembungkus bukan pengukuran geometri bola yang presisi.

## Latihan

1. Gambar luas setiap contour dan bandingkan ukurannya.
2. Ubah pemilihan kandidat agar mengabaikan radius di bawah nilai tertentu.
3. Coba beberapa benda berwarna sama dan amati dampak memilih contour terbesar.

**Sebelumnya:** [Bab 4 - Mask dan Morfologi](04-mask-morfologi.md) | **Selanjutnya:** [Bab 6 - ROI, Keputusan, dan Jarak](06-roi-keputusan-jarak.md)
