# Bab 1: Peta Machine Learning dan Object Detection

## Tujuan pembelajaran

- Memahami bagaimana data berlabel dipakai untuk melatih model.
- Membedakan training, validation, testing, dan inference.
- Mengikuti alur dari gambar mentah hingga model YOLO yang dapat dipakai.

## Istilah inti

- **Dataset:** kumpulan contoh (gambar) beserta label/anotasinya.
- **Model:** parameter terlatih yang memetakan gambar ke prediksi.
- **Training:** proses memperbarui parameter model agar prediksinya makin cocok dengan label training.
- **Validation:** data terpisah untuk memantau dan membandingkan model selama eksperimen.
- **Test:** data yang disimpan untuk evaluasi akhir yang tidak dipakai memilih model/parameter.
- **Inference:** menggunakan model yang sudah dilatih untuk membuat prediksi pada gambar/video baru.

## Object detection

Object detection memprediksi beberapa objek pada satu gambar. Setiap deteksi biasanya berisi:

1. **bounding box** (kotak lokasi objek),
2. **class** (kategori objek),
3. **confidence** (skor keyakinan model).

Contoh proyek Day 4 mengenali `greenBuoy` dan `redBuoy`. Jika model hanya dilatih dengan dua kelas itu, ia tidak otomatis bisa mengenali kelas umum lain.

## Alur kerja end-to-end

![Alur dari dataset ke model](../web/assets/img/training-flow.svg)

```text
Definisikan tujuan dan kelas
  → kumpulkan gambar yang mewakili kondisi nyata
  → anotasi bounding box dan label
  → review kualitas anotasi
  → split train / validation / test
  → buat dataset version dan export YOLO
  → training Ultralytics
  → evaluasi dan analisis kesalahan
  → pilih checkpoint
  → inference / export untuk deployment
```

Roboflow membantu mengelola project, anotasi, versi dataset, preprocessing/augmentation, dan export. Ultralytics menggunakan dataset hasil export untuk training atau inference.

## Bedakan dari pemrosesan warna

Di Day 3, threshold HSV menentukan kandidat dari nilai warna piksel. Model object detection belajar fitur visual dari banyak gambar berlabel. Model dapat belajar variasi bentuk dan konteks, tetapi tetap dibatasi kualitas data, label, kelas, dan kondisi training.

## Latihan

1. Jelaskan perbedaan dataset, model, training, dan inference.
2. Sebutkan output minimal sebuah object detector.
3. Buat diagram kerja proyek dari pengambilan gambar sampai video hasil.

## Referensi

- [Ultralytics: Train Mode](https://docs.ultralytics.com/modes/train/)
- [Ultralytics: Object Detection Dataset](https://docs.ultralytics.com/datasets/detect/)

**Selanjutnya:** [Bab 2 - Merancang Dataset](02-merancang-dataset.md)
