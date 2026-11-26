# Bab 8: Object Detection YOLO dengan Webcam

## Threshold warna dibanding YOLO

Di `Repo1`, threshold HSV mencari piksel berdasarkan warna dan pipeline menduga bola dari contour. Di `Practice/detect_camera.py`, Ultralytics YOLO memproses frame dan memprediksi kotak, nama kelas, serta confidence.

Model standar pretrained hanya mengenali kelas yang tercakup dalam data latihnya (contoh umum: kelas COCO). Mengganti model nano ke model lebih besar dapat mengubah kemampuan/biaya komputasi, tetapi tidak otomatis menambahkan kategori baru.

![Diagram alur deteksi YOLO](../web/assets/img/yolo-flow.svg)

## Persiapan praktik

Folder [Practice](../Practice/README.md) memiliki script webcam dan daftar dependency. Dari folder `Day3/Practice`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python detect_camera.py
```

Program default membuka kamera indeks 0, meminta resolusi 1280×720, memakai `yolo11n.pt`, input inference ukuran 960, dan confidence 0.2. Kamera dapat mengabaikan resolusi yang diminta. Tekan `q` pada window untuk keluar.

Jika perangkat lain memakai kamera, coba indeks lain:

```powershell
python detect_camera.py --camera 1
```

Pada penggunaan pertama, model dapat diunduh oleh Ultralytics jika file belum tersedia. Model lokal `yolo11n.pt` dan `yolo11s.pt` mungkin sudah ada di folder Practice.

## Parameter yang dapat dicoba

```powershell
# Model nano lebih ringan
python detect_camera.py --model yolo11n.pt --imgsz 640

# Input lebih besar dapat membantu objek kecil, dengan biaya proses lebih tinggi
python detect_camera.py --imgsz 1280

# Kurangi confidence untuk menampilkan lebih banyak kandidat (false positive bisa naik)
python detect_camera.py --confidence 0.15

# Peningkatan kontras/penajaman ringan, bandingkan dengan hasil asli
python detect_camera.py --enhance
```

## Label yang lebih fleksibel dengan YOLO-World

Script juga menyediakan mode `--world-classes`:

```powershell
python detect_camera.py --world-classes person laptop "coffee mug"
```

YOLO-World mendukung label teks yang lebih fleksibel, tetapi hasilnya tetap bergantung pada model, prompt, dan gambar, dan biasanya lebih berat daripada model nano standar. Beri prompt nama objek yang jelas. Ini bukan jaminan semua benda akan selalu dikenali.

## Latihan

1. Bandingkan `yolo11n.pt` dan `yolo11s.pt` pada perangkat yang sama.
2. Catat latency dan deteksi benar/salah pada kondisi kamera yang sama.
3. Ubah satu parameter setiap pengujian: model, `imgsz`, atau confidence.
4. Coba label YOLO-World yang relevan dan perhatikan false positive.

**Sebelumnya:** [Bab 7 - Pipeline OpenCV](07-pipeline-opencv.md) | **Selanjutnya:** [Bab 9 - Akurasi, Blur, dan Format Model](09-akurasi-blur-deployment.md)
