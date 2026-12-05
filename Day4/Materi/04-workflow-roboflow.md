# Bab 4: Workflow Roboflow

## Tahapan project

1. Buat workspace/project dengan tipe **Object Detection**.
2. Tetapkan nama dan definisi kelas sebelum memberi label.
3. Unggah gambar/video yang telah diambil dengan hak penggunaan yang sesuai.
4. Anotasikan bounding box dan kelas.
5. Review gambar serta label; koreksi kesalahan dan label yang terlewat.
6. Pilih pembagian train/validation/test berdasarkan sumber yang tidak bocor.
7. Buat **dataset version** sebagai snapshot.
8. Pilih preprocessing/augmentation yang dibutuhkan dan generate version.
9. Export/download dalam format **Ultralytics YOLO**.
10. Periksa file lokal dan konfigurasi YAML sebelum training.

![Alur dataset Roboflow](../web/assets/img/roboflow-flow.svg)

## Dataset version sebagai snapshot

Version mencatat keadaan dataset serta pilihan preprocessing/augmentation pada saat itu. Jika data atau konfigurasi berubah, buat version baru agar eksperimen dapat dibandingkan dan diulang. Simpan catatan version, kelas, split, ukuran gambar, dan setting augmentation bersama hasil eksperimen.

## Export

Saat memilih format, pilih format yang kompatibel dengan task/model Ultralytics yang digunakan. Export biasanya berisi gambar, label YOLO, dan file dataset YAML. Nama folder/path hasil download dapat berbeda menurut pilihan export dan versi platform; selalu periksa struktur aktualnya.

Setelah export:

- pastikan gambar dan label train/validation ada;
- buka YAML dan cek path serta urutan nama kelas;
- cocokkan indeks class pada label dengan `names`;
- cari file kosong/korup dan sampel label secara visual;
- jangan upload API key ke source code atau commit dataset privat tanpa izin.

## Roboflow tidak menggantikan evaluasi

Fitur auto-annotation, preprocessing, atau augmentation mempercepat alur kerja, tetapi tidak menjamin kualitas. Human review, pengujian pada kondisi baru, dan evaluasi model tetap dibutuhkan.

## Referensi

- [Roboflow: Annotate an Image](https://docs.roboflow.com/datasets/annotate/annotate/use-roboflow-annotate)
- [Roboflow: Dataset Versions](https://docs.roboflow.com/datasets/versions/dataset-versions)

## Latihan

1. Buat project percobaan dengan minimal dua kelas.
2. Buat version dan export dalam format Ultralytics YOLO.
3. Catat nama version, split, transformasi, dan struktur hasil export.

**Sebelumnya:** [Bab 3 - Anotasi](03-anotasi-bounding-box.md) | **Selanjutnya:** [Bab 5 - Split, Preprocessing, dan Augmentasi](05-split-preprocessing-augmentasi.md)
