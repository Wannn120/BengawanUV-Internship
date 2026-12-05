# Bab 3: Anotasi Bounding Box

## Apa itu anotasi?

Anotasi adalah label ground truth yang memberi tahu model **objek apa** yang ada dan **di mana lokasinya**. Untuk object detection, anotasi yang umum adalah bounding box persegi panjang dan satu class untuk setiap objek.

![Contoh konsep bounding box](../web/assets/img/annotation-box.svg)

## Aturan anotasi yang konsisten

- Kotak mengurung objek target sedekat mungkin tanpa memotong bagian objek yang terlihat.
- Ikuti aturan yang sama untuk objek terpotong, tertutup, blur, atau sangat kecil.
- Satu objek mendapat satu kotak dan satu kelas, kecuali panduan project menyatakan lain.
- Jangan memberi label objek yang bukan kelas target.
- Jangan melewatkan target yang valid dalam gambar; objek yang tertinggal dianggap background saat training.
- Hindari kotak longgar berlebihan atau ukuran kotak berbeda-beda untuk kasus serupa.

Tuliskan panduan anotasi singkat beserta contoh kasus sulit sebelum mengerjakan banyak gambar. Untuk kelas warna pelampung, tetapkan aturan saat warna sulit dibedakan akibat pencahayaan atau video blur.

## Review kualitas

Periksa sampel seluruh kelas, split, dan kondisi. Cari:

- salah kelas;
- kotak tidak rapat/terpotong;
- objek target tidak diberi label;
- kotak pada objek yang bukan target;
- inkonsistensi antar annotator;
- gambar rusak atau duplikat.

Kesalahan sistematis pada label dapat dipelajari model. Menambah epoch tidak memperbaiki anotasi yang salah.

## Roboflow Annotate

Dalam Roboflow, buat project object detection, unggah gambar, tetapkan daftar kelas, lalu gunakan tool anotasi bounding box. Model-assisted/auto-label dapat mempercepat, tetapi prediksi otomatis harus tetap direview dan dikoreksi manusia. Jangan menganggap label otomatis pasti benar.

## Lisensi dan akses

Pastikan penggunaan anotator, project, penyimpanan, dan dataset sesuai aturan akun/organisasi. Jangan membagikan link export privat atau token API tanpa sengaja.

## Latihan

1. Anotasikan beberapa contoh dari setiap kelas.
2. Buat dua contoh kasus sulit dan aturan pelabelannya.
3. Minta orang lain mereview sebagian label lalu bandingkan konsistensi.

## Referensi

- [Roboflow: Annotate an Image](https://docs.roboflow.com/datasets/annotate/annotate/use-roboflow-annotate)

**Sebelumnya:** [Bab 2 - Merancang Dataset](02-merancang-dataset.md) | **Selanjutnya:** [Bab 4 - Workflow Roboflow](04-workflow-roboflow.md)
