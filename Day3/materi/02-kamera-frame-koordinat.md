# Bab 2: Kamera, Frame, dan Koordinat

## Membuka sumber video

OpenCV menyediakan `cv2.VideoCapture` untuk membaca video atau kamera. Di Repo1, variabel `SOURCE` menunjuk file MP4:

```python
SOURCE = "assets/video_20260905_163428.mp4"
cap = cv2.VideoCapture(SOURCE)
```

Untuk mencoba webcam, sumber dapat diganti dengan indeks kamera, misalnya `0`. Periksa `cap.isOpened()` sebelum membaca frame. Setiap panggilan `cap.read()` mengembalikan status berhasil dan frame:

```python
ok, frame = cap.read()
if not ok:
    break
```

Video biasanya berhenti saat frame habis. Webcam berjalan terus sampai tombol keluar ditekan atau pembacaan gagal. Script `hsv.py` mengulang video dengan mengatur posisi frame kembali ke awal.

## Apa itu frame?

Frame adalah satu gambar dari video. OpenCV umumnya menyimpan gambar warna dalam urutan kanal **BGR**, bukan RGB. NumPy array frame memiliki bentuk:

```text
(tinggi, lebar, kanal)
```

Dalam `kamera.py`, `frame.shape` dipakai untuk mencetak tinggi, lebar, dan jumlah kanal. Untuk gambar warna, jumlah kanal biasanya 3.

## Sistem koordinat gambar

- Titik `(0, 0)` berada di pojok kiri atas.
- Nilai `x` bertambah ke arah kanan.
- Nilai `y` bertambah ke arah bawah.
- `frame.shape[0]` adalah tinggi dan `frame.shape[1]` adalah lebar.

Contoh mengambil ukuran:

```python
height, width = frame.shape[:2]
center_x = width // 2
center_y = height // 2
```

Koordinat ini adalah koordinat piksel di gambar, bukan koordinat dunia nyata.

## Menampilkan dan membersihkan sumber

`cv2.imshow()` menampilkan frame, sementara `cv2.waitKey()` memberi waktu bagi jendela GUI untuk memproses input keyboard. Pola Repo1 keluar saat tombol `q` ditekan:

```python
cv2.imshow("Kamera", frame)
if cv2.waitKey(1) & 0xFF == ord("q"):
    break

cap.release()
cv2.destroyAllWindows()
```

Selalu lepaskan sumber kamera dan tutup jendela saat selesai.

## Jalankan praktik

Dari folder root proyek `Day3/Repo1/magang-image-processing`, jalankan:

```powershell
python src/kamera.py
```

Path `assets/video_20260905_163428.mp4` bersifat relatif terhadap working directory. Jika script dijalankan dari folder lain, file video mungkin tidak ditemukan.

## Latihan

1. Cetak `frame.shape` dan jelaskan arti setiap dimensinya.
2. Gambar titik pada koordinat tengah frame menggunakan `cv2.circle`.
3. Ubah input dari file video ke kamera indeks `0`.

**Sebelumnya:** [Bab 1 - Peta Proyek](01-peta-proyek.md) | **Selanjutnya:** [Bab 3 - Warna HSV](03-warna-hsv.md)
