# Bab 6: Format Dataset YOLO

## Struktur umum

Satu struktur yang umum untuk dataset detection Ultralytics:

```text
dataset/
├── data.yaml
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
└── test/
    ├── images/
    └── labels/
```

Nama folder dapat berbeda dan `test` opsional untuk training, tetapi path di YAML harus menunjuk lokasi sebenarnya.

## Baris label

Satu file `.txt` berpasangan dengan satu gambar. Setiap baris biasanya berisi:

```text
class_id x_center y_center width height
```

Koordinat dan ukuran kotak dinormalisasi terhadap lebar/tinggi gambar menjadi nilai relatif 0 sampai 1. `class_id` berupa indeks mulai dari 0. Contoh dua kelas:

```text
0 0.50 0.42 0.18 0.30
1 0.74 0.55 0.12 0.22
```

Jangan menebak ID kelas dari abjad atau nama file; cocokkan urutan dengan `names` pada YAML. Salah urutan kelas menyebabkan label ditafsirkan sebagai kategori berbeda.

## Contoh `data.yaml`

```yaml
path: C:/datasets/buoys
train: train/images
val: valid/images
test: test/images

names:
  0: greenBuoy
  1: redBuoy
```

Jika format export memberi YAML dengan `names` dalam bentuk list, gunakan urutan tersebut dan pastikan label class ID mengikuti urutan yang sama. Path `path`, `train`, `val`, dan `test` harus cocok dengan struktur aktual di mesin.

## Pemeriksaan sebelum training

- Setiap gambar memiliki label yang benar atau file label kosong bila memang tidak ada objek.
- Jumlah kolom per anotasi sesuai format detection.
- Class ID valid dan tidak melebihi daftar nama kelas.
- Nilai koordinat ternormalisasi berada dalam rentang yang semestinya.
- Path train/val/test ditemukan.
- Visualisasikan sampel label untuk memeriksa kotak dan kelas.

Roboflow export dapat menghasilkan `data.yaml` dan susunan folder sesuai format yang dipilih. Gunakan berkas export sebagai sumber path aktual; jangan mengganti path secara asal.

## Referensi

- [Ultralytics: Object Detection Dataset](https://docs.ultralytics.com/datasets/detect/)

## Latihan

1. Buka `data.yaml` hasil export Roboflow dan identifikasi path serta nama kelas.
2. Cocokkan satu label `.txt` dengan bounding box yang terlihat pada gambar.
3. Temukan kesalahan yang akan terjadi jika urutan `names` tertukar.

**Sebelumnya:** [Bab 5 - Split dan Augmentasi](05-split-preprocessing-augmentasi.md) | **Selanjutnya:** [Bab 7 - Training Ultralytics](07-training-ultralytics.md)
