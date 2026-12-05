# Bab 9: Bobot `.pt` dan Inferensi Video

## Apa itu `.pt`?

`.pt` biasanya menyimpan checkpoint PyTorch, termasuk parameter model dan kadang informasi tambahan dari training. Itu bukan dataset dan bukan program lengkap; untuk menjalankannya dibutuhkan model architecture/runtime yang kompatibel serta preprocessing yang sesuai.

- `best.pt`: checkpoint terbaik menurut metrik/kriteria validasi run.
- `last.pt`: checkpoint epoch terakhir, berguna untuk melanjutkan training.
- Nama file dapat diubah, misalnya menjadi `exp.pt`, tetapi nama saja tidak menjelaskan asal, performa, atau kelasnya.

## Gunakan bobot khusus yang sudah dilatih

Contoh inferensi Ultralytics:

```python
from ultralytics import YOLO

model = YOLO("best.pt")
results = model.predict("video.mp4", conf=0.25, imgsz=640)
```

Model yang dilatih khusus buoy akan menggunakan kelas yang dipelajari pada training itu, bukan otomatis semua kelas COCO.

## Menggunakan `Day4/Practice`

Script `Practice/detect_video.py` menggunakan default:

- input `dataset.mp4`;
- checkpoint `exp.pt`;
- output `output/dataset_detected.mp4`;
- durasi default 30 detik;
- inferensi setiap frame kecuali opsi skip dipakai.

Jalankan dari terminal:

```powershell
python detect_video.py
```

Opsi yang tersedia:

```powershell
# Uji pada sejumlah kecil frame
python detect_video.py --max-frames 150

# Proses seluruh video
python detect_video.py --duration 0

# Inferensi satu dari setiap tiga frame
python detect_video.py --skip-frames 2

# Resolusi inference lebih kecil untuk mempercepat
python detect_video.py --imgsz 416
```

Dengan frame skipping, semua frame input tetap dibaca/disimpan tetapi frame yang dilewati tidak mendapat bounding box (script saat ini tidak melakukan tracking/interpolasi). Ini dapat membuat hasil anotasi tampak terputus-putus.

## Simpan metadata

Catat model family/version, kelas dan urutannya, dataset version, YAML, training command, metrik, library version, dan hash/path checkpoint. Ini menghindari kebingungan antara beberapa file bernama `best.pt` atau `exp.pt`.

## Latihan

1. Jalankan `--max-frames 30` sebagai smoke test.
2. Periksa kelas yang dilaporkan dan cocokkan dengan hasil training.
3. Bandingkan output tanpa skip dan `--skip-frames 2`.

**Sebelumnya:** [Bab 8 - Evaluasi Model](08-evaluasi-model.md) | **Selanjutnya:** [Bab 10 - Akurasi dan Efisiensi](10-akurasi-efisiensi.md)
