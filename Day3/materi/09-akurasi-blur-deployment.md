# Bab 9: Akurasi, Kamera Blur, dan Format Model

## Mengapa deteksi bisa miss?

Deteksi dipengaruhi ukuran objek pada frame, fokus, gerakan kamera/objek, pencahayaan, oklusi, sudut pandang, resolusi, kelas model, serta confidence threshold. Model lebih besar atau input lebih besar dapat membantu pada sebagian kasus, tetapi tidak menjamin hasil selalu lebih baik dan memerlukan lebih banyak komputasi.

## Kamera blur

Opsi `--enhance` di Practice mencoba CLAHE untuk kontras lokal dan unsharp masking ringan. Ini eksperimen preprocessing, bukan pemulihan detail yang hilang:

- jika fokus kamera benar-benar meleset, software tidak bisa mengembalikan detail asli;
- penajaman dapat memperkuat noise/ringing;
- preprocessing bisa membantu satu kondisi tetapi memperburuk kondisi lain.

Perbaikan yang biasanya lebih mendasar: bersihkan lensa, tambah cahaya, kurangi gerakan, dekatkan kamera/objek, dan pastikan fokus. Uji hasil dengan dan tanpa enhancement.

## Tuning yang tertib

1. Simpan kondisi uji yang sama: objek, jarak, cahaya, kamera.
2. Pastikan model mendukung kategori objek.
3. Coba confidence lebih rendah untuk mencari objek yang terlewat; cek apakah false positive bertambah.
4. Coba `imgsz` lebih besar untuk objek kecil bila komputer sanggup.
5. Bandingkan model nano dan small dengan ukuran gambar sama.
6. Catat kecepatan serta hasil deteksi; jangan hanya memilih berdasarkan satu frame.

`--augment` melakukan test-time augmentation dan menambah waktu inferensi; ini juga bukan jaminan peningkatan.

## Memahami varian model

`yolo11n.pt` adalah varian nano yang lebih ringan; `yolo11s.pt` lebih besar dan biasanya membutuhkan lebih banyak sumber daya. Ukuran aktual file pada praktik lokal dapat dilihat di folder Practice. Varian lebih besar masih memiliki cakupan kelas yang sama jika memakai keluarga model/data latih yang sama.

## Format deployment selain `.pt`

`.pt` adalah format bobot PyTorch yang nyaman untuk eksperimen Ultralytics. Untuk deployment, model dapat diekspor ke runtime lain, tetapi format baru tidak otomatis mengurangi ukuran atau meningkatkan akurasi:

| Format | Kapan dipertimbangkan |
|---|---|
| ONNX (`.onnx`) | Pilihan portabel untuk berbagai runtime/provider, termasuk ONNX Runtime |
| TensorRT (`.engine`) | Perangkat NVIDIA yang sesuai; cepat tetapi sangat bergantung perangkat dan versi runtime |
| OpenVINO | CPU/iGPU Intel dan lingkungan deployment Intel |
| NCNN | Perangkat ARM/mobile tertentu |
| TFLite | Aplikasi/edge Android atau runtime yang mendukungnya |

Untuk mengurangi ukuran atau meningkatkan kecepatan, pertimbangkan model lebih kecil dan quantization (FP16/INT8). Quantization dapat menurunkan akurasi, jadi ukur sebelum dipakai. Pilih format setelah mengetahui hardware target.

## Rencana uji yang disarankan

```text
Baseline: yolo11n, imgsz 640, tanpa enhance
Uji A:    yolo11n, imgsz 960
Uji B:    yolo11n, imgsz 640, enhance
Uji C:    yolo11s, imgsz 640
```

Bandingkan dengan klip/frame yang sama: objek terdeteksi, deteksi salah, waktu per frame, dan kestabilan. Untuk kebutuhan objek khusus, gunakan dataset berlabel yang sesuai dan latih/fine-tune model, bukan hanya mengganti ekstensi file.

## Ringkasan Day 3

Day 3 menghubungkan dasar pemrosesan frame dengan dua strategi deteksi: aturan warna/contour OpenCV dan model object detection YOLO. Posisi hasil berbasis satu kamera hanya memberi koordinat gambar kecuali bidang dikalibrasi. Performa nyata perlu diuji dengan kamera, objek, dan perangkat sasaran.

**Sebelumnya:** [Bab 8 - YOLO dengan Webcam](08-yolo-webcam.md) | **Kembali ke Index:** [README Day 3](../README.md)
