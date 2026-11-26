# Bab 1: Peta Proyek dan Alur Image Processing

## Tujuan Pembelajaran

- Memahami perbedaan pendekatan berbasis warna dan object detection.
- Menjelaskan tahapan pemrosesan gambar dari input sampai hasil.
- Mengetahui file praktik yang mewakili tiap tahap.

## Dua pendekatan di Day 3

### 1. OpenCV dengan threshold warna

Proyek [magang-image-processing](../Repo1/magang-image-processing/README.md) mendeteksi bola berdasarkan rentang warna HSV. Alurnya dibuat bertahap agar konsepnya mudah dipelajari:

```text
Video/webcam
  → baca frame
  → blur opsional
  → BGR ke HSV
  → threshold HSV menjadi mask
  → bersihkan mask dengan erode/dilate
  → cari contour dan pilih contour terbesar
  → estimasi pusat dan radius
  → bandingkan posisi dengan garis batas
  → tampilkan hasil
```

![Diagram alur pipeline OpenCV](../web/assets/img/opencv-flow.svg)

### 2. YOLO untuk objek umum

Di [Practice](../Practice/README.md), Ultralytics YOLO menerima frame webcam dan menghasilkan kotak deteksi, label kelas, dan confidence. Model standar mengenali kelas-kelas yang dilatihkan (contoh model COCO); ini berbeda dari threshold warna yang hanya mencari piksel dalam rentang warna tertentu.

## Peta file Repo1

| File | Fokus |
|---|---|
| `src/kamera.py` | Membuka video/kamera dan menampilkan frame |
| `src/hsv.py` | Kalibrasi rentang HSV dengan trackbar |
| `src/mask.py` | Threshold, blur, erode, dilate, visualisasi mask |
| `src/kontur.py` | Menemukan contour dan memperkirakan bola |
| `src/roi.py` | Memotong region di bawah garis |
| `src/keputusan.py` | Mengubah posisi bola menjadi aksi demo |
| `src/pipeline.py` | Menggabungkan deteksi bola dan keputusan |

File-file ini adalah contoh/tahap pembelajaran yang berdiri sendiri; `pipeline.py` menggabungkan logikanya, bukan mengimpor semua file lainnya.

## Kapan memakai pendekatan yang mana?

- **Threshold warna:** cocok bila objek punya warna yang konsisten, latar cukup terkendali, dan ingin memahami langkah pemrosesan gambar.
- **YOLO:** cocok bila ingin mengenali banyak kategori umum berdasarkan bentuk/konteks; perlu model terlatih dan komputasi lebih besar.
- **Keduanya punya batas:** threshold mudah terganggu warna latar/cahaya; YOLO dapat gagal pada objek kecil, blur, tertutup, atau kelas yang tidak dikenali model.

## Latihan

1. Telusuri satu frame dari `kamera.py` sampai menjadi status aksi di `pipeline.py`.
2. Sebutkan bagian mana yang menentukan “warna bola” dan bagian mana yang menentukan “Stop”.
3. Bandingkan kapan threshold warna lebih sederhana daripada YOLO.

**Selanjutnya:** [Bab 2 - Kamera, Frame, dan Koordinat](02-kamera-frame-koordinat.md)
