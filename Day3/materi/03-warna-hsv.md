# Bab 3: Warna HSV dan Kalibrasi

## Mengapa memakai HSV?

HSV memisahkan informasi warna dan intensitas:

- **H (Hue):** jenis warna.
- **S (Saturation):** tingkat kejenuhan warna.
- **V (Value):** tingkat terang.

Pada OpenCV, Hue umumnya berada pada rentang `0–179`, sedangkan Saturation dan Value `0–255`. Pemisahan ini sering memudahkan threshold warna dibanding menebak nilai BGR langsung. Namun perubahan pencahayaan tetap dapat memengaruhi hasil.

## Mengubah BGR ke HSV

Frame kamera OpenCV adalah BGR. Konversi dilakukan sebelum threshold:

```python
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
```

## Membuat mask warna

`cv2.inRange()` membuat mask biner. Piksel di antara batas bawah dan atas menjadi putih (255), sisanya hitam (0):

```python
lower = np.array((90, 90, 80))
upper = np.array((120, 255, 255))
mask = cv2.inRange(hsv, lower, upper)
```

Rentang di atas adalah nilai contoh dari Repo1 untuk mencari bola berwarna tertentu; nilainya tidak universal dan perlu dikalibrasi pada kamera, objek, serta pencahayaan yang digunakan.

## Kalibrasi interaktif di `hsv.py`

Script `src/hsv.py` menyediakan trackbar H min/max, S min/max, dan V min/max. Ubah trackbar sambil melihat tiga jendela:

1. frame kamera/video;
2. mask hitam-putih;
3. bagian frame yang lolos mask.

Cari rentang yang mempertahankan bola sebagai area putih dan menekan area latar. Saat keluar, script mencetak nilai batas untuk disalin ke script lain.

## Tips menyetel rentang

- Mulai dari rentang sempit yang benar-benar menangkap warna bola, lalu perluas seperlunya.
- Periksa mask, bukan hanya tampilan warna asli.
- Uji dalam kondisi cahaya yang akan dipakai.
- Jika Hue melintasi titik awal/akhir skala merah, satu interval sederhana mungkin tidak cukup; gunakan dua mask lalu gabungkan.
- Hindari rentang terlalu lebar karena benda lain dengan warna serupa ikut terdeteksi.

## Visualisasi piksel yang lolos

```python
ball_only = cv2.bitwise_and(frame, frame, mask=mask)
cv2.imshow("Mask", mask)
cv2.imshow("Hanya warna terpilih", ball_only)
```

## Latihan

1. Jalankan `python src/hsv.py` dari root Repo1.
2. Cari rentang HSV objek dan catat nilai akhirnya.
3. Uji perubahan cahaya dan amati bagian mask yang berubah.

**Sebelumnya:** [Bab 2 - Kamera, Frame, dan Koordinat](02-kamera-frame-koordinat.md) | **Selanjutnya:** [Bab 4 - Mask dan Morfologi](04-mask-morfologi.md)
