# Materi Day 3: Dasar Image Processing & Object Detection

Bagian dari repo **BengawanUV Learning Materials**. Materi ini merangkum praktik OpenCV di `Repo1`, percobaan YOLO webcam di `Practice`, dan diskusi tentang morfologi gambar, jarak objek, kamera blur, serta format model.

## Daftar Materi

| No | Bab | File | Topik |
|---|---|---|---|
| 1 | Peta Proyek & Alur Image Processing | [01-peta-proyek.md](materi/01-peta-proyek.md) | Alur dari kamera/video sampai deteksi dan keputusan |
| 2 | Kamera, Frame, dan Koordinat | [02-kamera-frame-koordinat.md](materi/02-kamera-frame-koordinat.md) | VideoCapture, frame BGR, ukuran, koordinat gambar |
| 3 | Warna HSV & Kalibrasi | [03-warna-hsv.md](materi/03-warna-hsv.md) | HSV, threshold, trackbar, rentang warna |
| 4 | Mask, Blur, Erode, dan Dilate | [04-mask-morfologi.md](materi/04-mask-morfologi.md) | Mask biner, noise, kernel, operasi morfologi |
| 5 | Kontur dan Deteksi Bola | [05-kontur-deteksi-bola.md](materi/05-kontur-deteksi-bola.md) | Contour, contour terbesar, pusat dan radius |
| 6 | ROI, Garis Batas, dan Jarak | [06-roi-keputusan-jarak.md](materi/06-roi-keputusan-jarak.md) | Region of interest, aturan Lurus/Stop, jarak piksel/nyata |
| 7 | Merangkai Pipeline OpenCV | [07-pipeline-opencv.md](materi/07-pipeline-opencv.md) | Menggabungkan pemrosesan, visualisasi, keterbatasan |
| 8 | YOLO dengan Webcam | [08-yolo-webcam.md](materi/08-yolo-webcam.md) | Ultralytics, COCO, YOLO-World, menjalankan Practice |
| 9 | Akurasi, Kamera Blur, dan Format Model | [09-akurasi-blur-deployment.md](materi/09-akurasi-blur-deployment.md) | Tuning deteksi, blur, varian model, ONNX/TensorRT |

## Web Statis

Buka [web/index.html](web/index.html) untuk versi web materi Day 3. Portal utama repo ada di [../index.html](../index.html).

## Praktik yang Menjadi Acuan

- [Repo1: magang-image-processing](Repo1/magang-image-processing/README.md) — eksperimen kamera, HSV, mask, kontur, ROI, keputusan, dan pipeline.
- [Practice: YOLO webcam](Practice/README.md) — contoh deteksi objek umum menggunakan Ultralytics.

> Contoh pada materi merujuk ke struktur file yang tersedia. Path video di program Repo1 relatif terhadap root `magang-image-processing`, jadi jalankan script dengan working directory tersebut.
