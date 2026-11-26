# Bab 6: ROI, Garis Batas, Keputusan, dan Jarak

## Region of Interest (ROI)

ROI adalah bagian gambar yang ingin diproses atau ditampilkan. Di `roi.py`, program mengambil area di bawah garis pada 50% tinggi frame:

```python
line_y = int(frame.shape[0] * 0.5)
area_below = frame[line_y:, :].copy()
```

Slicing `frame[y:, :]` mengambil baris mulai dari `y` sampai bawah dan seluruh kolom. `.copy()` membuat salinan agar hasil ROI tidak menjadi view yang berbagi buffer dengan frame asal.

ROI demonstrasi di `roi.py` belum digunakan dalam pipeline utama. Memotong ROI dapat mengurangi area yang dianalisis, tetapi koordinat deteksi di ROI perlu dikonversi kembali dengan offset jika ingin dibandingkan dengan koordinat frame penuh.

## Keputusan Lurus/Stop

`keputusan.py` dan `pipeline.py` membandingkan koordinat vertikal pusat bola dengan garis:

```python
return "Stop" if center_y > line_y else "Lurus"
```

Karena sumbu `y` gambar bertambah ke bawah, `center_y > line_y` berarti pusat bola sudah berada di bawah garis. Ini adalah aturan demo, bukan sistem keselamatan. Saat bola tidak terdeteksi (`None`), contoh saat ini mengembalikan `"Lurus"`.

## Jarak dua bola dalam piksel

Jika sudah memiliki titik tengah dua bola `(x1, y1)` dan `(x2, y2)`, jarak proyeksi pada frame:

```python
import math

distance_px = math.hypot(x2 - x1, y2 - y1)
```

Rumusnya adalah `sqrt((x2-x1)^2 + (y2-y1)^2)`. Namun kode Repo1 memilih contour terbesar saja; untuk menghitung jarak dua bola, detektor harus mengembalikan setidaknya dua kandidat yang benar.

## Mengubah piksel ke satuan nyata

Satu kamera biasa tidak dapat menentukan jarak nyata/depth dengan pasti dari satu gambar tanpa informasi tambahan. Jika kedua bola berada pada **bidang datar yang sama**, ukur atau pasang marker dengan ukuran diketahui, kalibrasikan bidang (misalnya homography), lalu petakan titik gambar ke koordinat bidang. Setelah itu jarak dapat dihitung dalam cm atau meter.

Jika objek berada pada kedalaman berbeda, skala piksel tidak sama; diperlukan informasi/model depth tambahan seperti kamera stereo, sensor depth, atau asumsi ukuran objek yang diketahui. Jangan menyebut jarak piksel sebagai jarak nyata.

## Latihan

1. Gambar garis batas di posisi 30%, 50%, dan 70% frame.
2. Buat fungsi jarak Euclidean dan uji dengan titik sederhana.
3. Jelaskan mengapa dua titik berjarak 100 piksel tidak selalu memiliki jarak nyata yang sama.

**Sebelumnya:** [Bab 5 - Kontur dan Deteksi Bola](05-kontur-deteksi-bola.md) | **Selanjutnya:** [Bab 7 - Pipeline OpenCV](07-pipeline-opencv.md)
