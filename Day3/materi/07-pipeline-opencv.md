# Bab 7: Merangkai Pipeline OpenCV

## Dari langkah terpisah menjadi alur

`pipeline.py` menggabungkan threshold HSV, morphology, pencarian contour, estimasi bola, aturan garis batas, dan visualisasi dalam satu loop video.

```text
capture.read()
  → blur + BGR ke HSV
  → inRange
  → erode + dilate
  → findContours
  → pilih contour terbesar
  → minEnclosingCircle
  → decide_action
  → gambar hasil + tampilkan
```

## Antarmuka antar tahap

Dalam pipeline ini:

- `find_ball(frame)` mengembalikan `(x, y, radius)` atau `None`.
- `decide_action(ball, line_y)` mengembalikan string `"Lurus"` atau `"Stop"`.
- `draw_result(...)` mengubah frame untuk menampilkan garis, lingkaran, dan teks.

Pemisahan fungsi membantu setiap tahap diuji atau diganti tanpa menulis ulang seluruh loop kamera.

## Status hanya dicetak saat berubah

`last_action` menyimpan aksi frame sebelumnya. Program mencetak hanya saat status berubah agar terminal tidak dipenuhi baris yang sama:

```python
if action != last_action:
    print(f"Aksi: {action}")
    last_action = action
```

## Hal yang perlu disadari

- `pipeline.py` mengulang implementasi dari contoh mask/kontur agar menjadi satu demo mandiri.
- Nilai HSV, ukuran blur, kernel, iterasi, radius minimum, dan posisi garis merupakan parameter contoh.
- Deteksi hanya memilih contour terbesar; beberapa bola tidak otomatis dilacak terpisah.
- Tidak ada pengendalian motor. Output `Stop` adalah teks dan visualisasi.
- Aturan `None → Lurus` dapat tidak sesuai untuk perangkat nyata. Sistem keselamatan harus mendefinisikan perilaku gagal secara sengaja dan diuji.

## Jalankan

Dari root Repo1:

```powershell
python src/pipeline.py
```

Keluar dengan tombol `q`. Pastikan video dapat ditemukan relatif terhadap root proyek.

## Latihan pengembangan

1. Ekstrak `make_mask()` dan `find_ball()` menjadi modul agar tidak terjadi duplikasi.
2. Kembalikan semua contour yang lolos filter untuk mendeteksi beberapa bola.
3. Tambahkan validasi nilai parameter dan visualisasi mask debug.
4. Bandingkan hasil saat satu parameter diubah saja.

**Sebelumnya:** [Bab 6 - ROI, Keputusan, dan Jarak](06-roi-keputusan-jarak.md) | **Selanjutnya:** [Bab 8 - YOLO dengan Webcam](08-yolo-webcam.md)
