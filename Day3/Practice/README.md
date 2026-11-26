# YOLO Object Detection dengan Webcam

Contoh deteksi objek dari webcam dengan Ultralytics YOLO. Default memakai `yolo11n.pt` (varian nano yang lebih ringan) dan ukuran inferensi 960 untuk membantu objek yang tampak kecil/jauh.

## Instalasi

Buka terminal di folder `Day3/Practice`, lalu jalankan:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Jika PowerShell tidak mengizinkan aktivasi environment, jalankan interpreter virtualenv secara langsung:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Menjalankan

```powershell
python detect_camera.py
```

Secara default program membuka kamera indeks `0`, meminta resolusi 1280×720, dan memakai model `yolo11n.pt`. File ini sudah tersedia di folder Practice (sekitar 5.6 MB), sedangkan `yolo11s.pt` yang pernah digunakan berukuran sekitar 19.3 MB di folder ini. Kamera mungkin tidak mendukung resolusi yang diminta; program mencetak resolusi aktual yang dibacanya. Jika file model belum ada, Ultralytics akan mengunduhnya saat pertama dijalankan.

Tekan **Q** pada jendela video untuk keluar.

## Mencari lebih banyak jenis objek

Model standar seperti `yolo11n.pt` dilatih pada kelas COCO (80 kategori). Model `yolo11s.pt` lebih besar dan bisa memberi akurasi lebih baik dengan biaya proses lebih tinggi, tetapi **tidak menambah daftar kelas**.

Untuk mencoba label yang tidak terbatas pada daftar COCO, gunakan mode YOLO-World dan berikan label yang ingin dicari:

```powershell
python detect_camera.py --world-classes person "coffee mug" laptop "water bottle"
```

YOLO-World adalah open-vocabulary detector: label teksnya dapat lebih fleksibel, tetapi hasilnya tetap bergantung pada prompt, model, kamera, dan kondisi objek. Mode ini juga dapat lebih berat. Gunakan label yang jelas dan spesifik.

## Menyetel deteksi

```powershell
# Lebih detail untuk objek kecil, tetapi bisa lebih lambat
python detect_camera.py --imgsz 1280

# Mengurangi ukuran input agar lebih ringan diproses (dapat menurunkan deteksi objek kecil)
python detect_camera.py --imgsz 640

# Pilih model small jika ingin mencoba akurasi lebih tinggi dan perangkat cukup kuat
python detect_camera.py --model yolo11s.pt

# Uji peningkatan kontras dan penajaman ringan pada kamera blur
python detect_camera.py --enhance

# Uji inferensi multi-skala; proses lebih lambat
python detect_camera.py --augment
```

Opsi `--enhance` tidak dapat mengembalikan detail yang memang hilang karena blur; penajaman juga dapat memperkuat noise. Bandingkan hasil dengan dan tanpa opsi tersebut.

Pilih kamera lain jika perangkat yang digunakan bukan indeks 0:

```powershell
python detect_camera.py --camera 1
```

Ambang confidence lebih rendah dapat menampilkan lebih banyak kandidat sekaligus menambah false positive. Naikkan perlahan jika terlalu banyak deteksi keliru:

```powershell
python detect_camera.py --confidence 0.15
python detect_camera.py --confidence 0.35
```

## Batasan kamera blur

Resolusi inferensi yang lebih besar membantu jika objek masih memiliki detail pada frame, tetapi tidak bisa menciptakan detail yang tidak tertangkap sensor. Untuk hasil terbaik, tambah pencahayaan, bersihkan lensa, stabilkan kamera, dan dekatkan objek. Pastikan juga aplikasi lain tidak sedang memakai kamera dan izinkan akses kamera untuk terminal/Python.
