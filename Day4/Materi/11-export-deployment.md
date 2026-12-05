# Bab 11: Export dan Deployment Model

## Apakah ada yang lebih baik dari `.pt`?

Tidak ada format terbaik untuk semua hardware. `.pt` nyaman dalam ekosistem PyTorch/Ultralytics untuk eksperimen dan fine-tuning. Format lain ditujukan untuk runtime atau perangkat deployment tertentu.

| Format | Pertimbangkan saat |
|---|---|
| `.pt` / PyTorch | Eksperimen, training lanjutan, atau runtime PyTorch |
| ONNX | Perlu format pertukaran yang didukung banyak runtime/provider |
| TensorRT `.engine` | Target NVIDIA yang cocok; kinerja dapat tinggi tetapi artifact khusus perangkat/versi |
| OpenVINO | Target CPU/iGPU Intel dan runtime Intel |
| NCNN | Target ARM/mobile yang didukung |

Kompatibilitas operator, versi Ultralytics, arsitektur model, OS, dan perangkat perlu diuji. File hasil export tidak otomatis lebih akurat atau portable.

## Contoh export Ultralytics

API/format yang tersedia bergantung versi model dan library terpasang. Contoh umum:

```python
from ultralytics import YOLO

model = YOLO("best.pt")
model.export(format="onnx", imgsz=640)
```

Untuk NVIDIA dengan environment TensorRT yang sesuai, Ultralytics juga mendukung export TensorRT pada kombinasi model/perangkat yang kompatibel. Ikuti dokumentasi versi terpasang; jangan salin command GPU-specific ke mesin CPU saja.

## Quantization dan ukuran

- **FP16** mengurangi presisi numerik dan sering mengurangi ukuran/meningkatkan throughput pada hardware yang mendukung.
- **INT8** dapat lebih hemat ukuran/memori dan mempercepat inference pada perangkat yang mendukung, tetapi biasanya memerlukan calibration data dan validasi akurasi.
- Memilih model nano lebih kecil berbeda dari hanya mengganti ekstensi file.

Ukur ukuran artifact, latency, throughput, konsumsi memori, dan precision/recall setelah export. Jangan mengasumsikan akurasi tetap identik tanpa evaluasi.

## Checklist deployment

1. Catat versi model, library, export options, dan perangkat.
2. Uji satu gambar dan video yang representatif.
3. Bandingkan hasil exported model dengan `.pt`.
4. Ukur latency end-to-end, termasuk decode/preprocessing/postprocessing.
5. Pastikan lisensi model/library sesuai cara penggunaan.
6. Simpan checkpoint asli dan metadata training yang diperlukan untuk reproduksi.

Periksa juga lisensi dan ketentuan penggunaan model, Ultralytics, Roboflow, dan dataset untuk konteks penggunaan Anda; aturan dapat berbeda menurut komponen, versi, dan penggunaan komersial/non-komersial.

## Referensi

- [Ultralytics: Export Mode](https://docs.ultralytics.com/modes/export/)
- [Ultralytics: Train Mode](https://docs.ultralytics.com/modes/train/)

## Ringkasan Day 4

Kualitas model berawal dari tujuan kelas dan dataset yang representatif, anotasi yang konsisten, split yang bebas leakage, serta konfigurasi training yang tercatat. Roboflow membantu menyusun dan mengekspor dataset; Ultralytics melatih model dan menghasilkan checkpoint. Evaluasi pada data independen menentukan apakah model layak, sedangkan format deployment dipilih sesuai hardware dan selalu diuji ulang.

**Sebelumnya:** [Bab 10 - Akurasi dan Efisiensi](10-akurasi-efisiensi.md) | **Kembali ke Index:** [README Day 4](../README.md)
