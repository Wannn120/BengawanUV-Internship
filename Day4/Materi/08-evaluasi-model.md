# Bab 8: Evaluasi dan Perbaikan Model

## Jangan menilai dari training loss saja

Model dapat tampak bagus pada data training tetapi gagal pada gambar baru. Nilai validation/test dan inspeksi visual perlu dipakai bersama.

Metrik yang umum:

- **Precision:** dari semua prediksi positif, berapa banyak yang benar.
- **Recall:** dari semua objek sebenarnya, berapa banyak yang berhasil ditemukan.
- **mAP:** ringkasan kualitas deteksi dengan mempertimbangkan precision/recall pada ambang IoU tertentu; Ultralytics melaporkan varian mAP.
- **IoU:** ukuran tumpang tindih prediksi box dengan ground truth.

Untuk konteks buoy: precision rendah berarti banyak deteksi keliru; recall rendah berarti banyak buoy terlewat. Pilihan tradeoff bergantung tujuan aplikasi.

## Confusion matrix dan inspeksi kasus

Periksa confusion matrix, kurva metrik, dan contoh prediksi. Kelompokkan kesalahan:

- salah kelas;
- objek terlewat;
- box terlalu besar/kecil;
- latar mirip objek;
- objek kecil, blur, tertutup, atau kondisi cahaya tertentu.

Cari pola penyebab, bukan hanya menambah epoch.

## Overfitting dan underfitting

- **Overfitting:** model sangat cocok pada train tetapi lebih buruk pada validation/test; dapat disebabkan dataset kecil/sempit, label noise, leakage, atau training berlebih.
- **Underfitting:** performa buruk pada train dan validation; model/fitur/data mungkin belum cukup atau konfigurasi belum sesuai.

Langkah perbaikan:

1. audit label dan class mapping;
2. tambah contoh yang mewakili kondisi gagal;
3. perbaiki split agar bebas leakage;
4. evaluasi augmentasi;
5. baru uji ukuran model, resolusi, atau parameter training secara terkontrol.

## Evaluasi penggunaan video

Jalankan model pada video yang tidak dipakai training. Ukur deteksi benar/salah per kondisi, bukan hanya FPS. Video hasil Practice dapat ditinjau untuk memeriksa false positive, objek terlewat, dan kestabilan antarframe.

## Latihan

1. Pilih beberapa false positive dan false negative lalu cari penyebabnya.
2. Bandingkan precision/recall sebelum dan sesudah perubahan dataset.
3. Pastikan video evaluasi berasal dari sesi yang tidak masuk training.

**Sebelumnya:** [Bab 7 - Training Ultralytics](07-training-ultralytics.md) | **Selanjutnya:** [Bab 9 - Bobot `.pt` dan Inferensi](09-pt-inferensi-video.md)
