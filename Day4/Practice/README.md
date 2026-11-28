# Deteksi Objek pada Video

Skrip ini menjalankan model YOLO hasil training `exp.pt` pada video dan menyimpan video baru yang dilengkapi bounding box serta label kelas. Model yang tersedia mendeteksi kelas `greenBuoy` dan `redBuoy`.

## Instalasi

Buka terminal di folder `Day4/Practice`, lalu instal dependensi:

```bash
python -m pip install -r requirements.txt
```

## Menjalankan

Dengan file default `dataset.mp4` dan `exp.pt` di folder ini, program hanya memproses 30 detik pertama:

```bash
python detect_video.py
```

Video hasil tersimpan di `output/dataset_detected.mp4`. File input tidak diubah.

Untuk melihat preview saat deteksi berjalan, tambahkan `--show`. Tekan **Q** pada jendela preview untuk berhenti lebih awal; hasil sampai frame tersebut tetap disimpan:

```bash
python detect_video.py --show --skip-frames 2
```

Secara default hanya 30 detik awal video yang diproses. Ubah durasinya, atau gunakan `--duration 0` untuk memproses seluruh video:

```bash
python detect_video.py --show --duration 60
python detect_video.py --show --duration 0
```

`--skip-frames 2` menjalankan deteksi pada satu dari setiap tiga frame sehingga inferensi lebih cepat. Video hasil tetap berisi semua frame dari bagian yang diproses, tetapi frame yang dilewati tidak memiliki bounding box. Progress dan perkiraan sisa waktu ditampilkan setiap 100 frame.

Gunakan video atau model lain dengan memberikan path:

```bash
python detect_video.py --source video_lain.mp4 --model exp.pt --output output/hasil.mp4
```

Atur ambang confidence atau ukuran inferensi bila diperlukan:

```bash
python detect_video.py --confidence 0.4 --imgsz 960
```

Confidence yang lebih tinggi mengurangi deteksi dengan keyakinan rendah, sedangkan ukuran inferensi yang lebih besar dapat membantu objek kecil tetapi membutuhkan waktu komputasi lebih lama.
