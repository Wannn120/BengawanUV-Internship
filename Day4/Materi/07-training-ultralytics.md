# Bab 7: Training dengan Ultralytics

## Transfer learning

Untuk dataset khusus, praktik umum adalah memulai dari checkpoint pretrained yang kompatibel dengan task dan versi model, lalu fine-tune pada dataset sendiri. Ini biasanya membutuhkan data/komputasi lebih sedikit dibanding melatih semua bobot dari awal.

Pilih ukuran model sesuai target:

- varian nano/small biasanya lebih ringan;
- model lebih besar dapat belajar lebih banyak kapasitas dengan biaya memori/waktu lebih tinggi;
- performa aktual tetap harus diuji pada dataset dan hardware sasaran.

Gunakan base checkpoint yang sesuai arsitektur/task; jangan menganggap sembarang `.pt` dapat saling menggantikan.

## CLI contoh

Setelah dataset diekspor dan YAML diperiksa:

```powershell
yolo detect train model=yolo11n.pt data="C:/datasets/buoys/data.yaml" epochs=100 imgsz=640 batch=16
```

Perintah ini contoh untuk instalasi/versi Ultralytics yang mendukung keluarga model tersebut. Jika versi yang dipakai menggunakan nama model lain, pilih checkpoint pretrained yang cocok dengan versi API terpasang.

Parameter umum:

- `model`: checkpoint awal/pretrained atau bobot model lain yang kompatibel.
- `data`: path dataset YAML.
- `epochs`: jumlah siklus training atas dataset; nilai lebih banyak tidak selalu lebih baik.
- `imgsz`: ukuran input; lebih besar dapat membantu objek kecil, tetapi menambah komputasi.
- `batch`: jumlah gambar per langkah; dibatasi RAM/VRAM.
- `device`: perangkat seperti GPU CUDA tertentu atau CPU; ketersediaan tergantung instalasi.
- `workers`: jumlah proses pemuat data; atur sesuai CPU/OS.

## Contoh Python

```python
from ultralytics import YOLO

model = YOLO("yolo11n.pt")
results = model.train(
    data="C:/datasets/buoys/data.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    project="runs/buoy",
    name="baseline",
)
```

Sesuaikan checkpoint, path YAML, batch, dan device dengan versi library serta komputer. Mulai dari eksperimen kecil untuk memastikan format dan path benar sebelum training panjang.

## Hasil run

Ultralytics biasanya menulis hasil eksperimen ke direktori run, termasuk metrik, grafik, konfigurasi, dan checkpoint. `best.pt` adalah checkpoint terbaik menurut kriteria validasi run, sedangkan `last.pt` adalah checkpoint dari epoch terakhir. Path persis ditampilkan oleh log output dan bergantung pada `project`/`name`.

File `Day4/Practice/exp.pt` adalah bobot yang dipakai script inference Practice. Dari file yang saat ini tersedia saja, konfigurasi dataset, epoch, dan log pembuatannya tidak dapat disimpulkan; simpan log training dan dataset version agar asal bobot dapat dilacak.

## Referensi

- [Ultralytics: Train Mode](https://docs.ultralytics.com/modes/train/)

## Latihan

1. Jalankan training singkat pada dataset kecil untuk memvalidasi konfigurasi.
2. Simpan command, versi Ultralytics, YAML, dan nama dataset version.
3. Temukan lokasi `best.pt` dan `last.pt` dari log run.

**Sebelumnya:** [Bab 6 - Format Dataset YOLO](06-format-dataset-yolo.md) | **Selanjutnya:** [Bab 8 - Evaluasi Model](08-evaluasi-model.md)
