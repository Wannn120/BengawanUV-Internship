# Bab 10: Faktor Akurasi dan Efisiensi

## Faktor yang memengaruhi kualitas prediksi

1. **Kualitas/kuantitas data:** variasi nyata, cakupan tiap kelas, gambar yang jelas.
2. **Kualitas label:** kotak rapi dan class ID konsisten.
3. **Split:** validation/test independen dan bebas kebocoran frame serupa.
4. **Ukuran dan skala objek:** objek kecil pada frame lebih sulit.
5. **Kamera dan kondisi:** blur, fokus, pencahayaan, kompresi, oklusi, sudut pandang.
6. **Model dan training:** keluarga/ukuran model, checkpoint awal, epoch, batch, augmentation.
7. **Inference:** confidence, IoU/NMS, ukuran input, device, preprocessing.

Parameter berbeda memengaruhi jenis metrik berbeda. Menurunkan confidence dapat menaikkan recall sekaligus false positive; menaikkan `imgsz` bisa membantu detail kecil tetapi menambah latensi/VRAM.

## Faktor yang memengaruhi waktu proses

- ukuran/kompleksitas model;
- resolusi inference;
- jumlah frame yang diinferensikan;
- CPU vs GPU dan versi runtime;
- membaca/decode video dan menulis/encode output;
- preview GUI, disk, workers, batch, serta overhead awal memuat model.

Pada script Practice, `--skip-frames` menurunkan jumlah inferensi; `--imgsz` mengubah ukuran inference; `--duration` dan `--max-frames` membatasi pekerjaan. Pipeline tetap membaca frame dan menulis video output, jadi pengurangan inferensi tidak menghilangkan seluruh biaya proses.

## Strategi pengukuran

- Jalankan benchmark pada klip/frame tetap.
- Catat waktu total, jumlah frame, jumlah inferensi, FPS, perangkat, serta akurasi.
- Pisahkan waktu load model dari waktu inferensi steady-state.
- Ubah satu variabel setiap perbandingan.
- Jangan memilih opsi tercepat jika recall/precision tidak memenuhi kebutuhan.

## Praktik cepat

Mulai dengan model dan input size kecil, pastikan output benar, lalu naikkan ukuran input atau checkpoint hanya jika metrik menunjukkan perlu. Jika objek hilang di frame yang dilewati, kurangi skip atau gunakan tracking yang dirancang dan dievaluasi terpisah.

## Latihan

1. Ukur baseline dan variasi `--imgsz 416`, `640`.
2. Bandingkan `--skip-frames 0`, `1`, `2`.
3. Catat tradeoff kecepatan dan jumlah miss/false detection.

**Sebelumnya:** [Bab 9 - Bobot `.pt` dan Inferensi](09-pt-inferensi-video.md) | **Selanjutnya:** [Bab 11 - Export dan Deployment](11-export-deployment.md)
