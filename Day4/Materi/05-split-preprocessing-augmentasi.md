# Bab 5: Split, Preprocessing, dan Augmentasi

## Train, validation, dan test

- **Train:** gambar yang dipakai untuk memperbarui parameter model.
- **Validation:** gambar untuk memantau performa selama eksperimen dan membantu memilih konfigurasi/checkpoint.
- **Test:** gambar independen yang disimpan untuk penilaian akhir.

Rasio seperti 70/20/10 atau 80/10/10 hanyalah titik awal, bukan aturan universal. Pilih berdasarkan jumlah data, variasi sumber, dan kebutuhan evaluasi. Pastikan setiap split mencakup kelas/keadaan penting dan pisahkan video/sesi sumber untuk menghindari leakage.

## Preprocessing

Preprocessing membuat input memenuhi kebutuhan model, misalnya resize/letterbox dan normalisasi yang dilakukan pipeline model. Perubahan data seperti crop, rotasi, atau perubahan warna perlu dipilih dengan tujuan: representasikan variasi yang mungkin terjadi saat deployment tanpa merusak label atau membuat contoh tidak realistis.

Catat transformasi yang dipakai; jangan melakukan transformasi berbeda tanpa sadar antara training dan inference.

## Augmentasi

Augmentasi membuat variasi buatan dari gambar training, misalnya flip, scale/translate, perubahan brightness/saturation, atau mosaic (bergantung implementasi dan konfigurasi). Augmentasi dapat membantu generalisasi ketika variasinya realistis, tetapi terlalu agresif bisa menghasilkan data yang tidak masuk akal atau mengubah arti kelas.

Untuk deteksi warna seperti `greenBuoy`/`redBuoy`, augmentasi hue yang terlalu kuat berisiko mengubah warna visual sehingga kelas/karakteristiknya jadi tidak konsisten. Periksa contoh hasil augmentasi sebelum menggunakannya secara luas.

## Prinsip eksperimen

- Ubah satu kelompok parameter pada satu waktu.
- Simpan hasil sebagai dataset version/konfigurasi tersendiri.
- Jangan augment validation/test dengan transformasi training secara acak.
- Evaluasi pada sumber video/kondisi yang belum dipakai saat training.

## Latihan

1. Rancang split berdasarkan sesi perekaman.
2. Bandingkan sampel asli dengan hasil augmentasi.
3. Jelaskan augmentasi mana yang realistis untuk kamera deployment.

**Sebelumnya:** [Bab 4 - Workflow Roboflow](04-workflow-roboflow.md) | **Selanjutnya:** [Bab 6 - Format Dataset YOLO](06-format-dataset-yolo.md)
