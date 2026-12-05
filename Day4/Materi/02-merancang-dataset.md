# Bab 2: Mengumpulkan dan Merancang Dataset

## Mulai dari tujuan, bukan jumlah gambar

Tentukan dahulu:

- objek apa yang akan dikenali;
- daftar kelas yang jelas dan tidak tumpang tindih;
- objek mana yang harus dideteksi dan mana yang dianggap latar;
- lokasi, pencahayaan, jarak, sudut, dan kamera saat model digunakan;
- kondisi sulit yang mungkin terjadi: blur, occlusion, ukuran kecil, refleksi, dan objek serupa.

Untuk praktik pelampung, definisi kelas seperti `greenBuoy` dan `redBuoy` harus konsisten. Tentukan bagaimana menangani warna ambigu atau objek yang hanya terlihat sebagian.

## Variasi yang representatif

Dataset harus mencerminkan input yang akan ditemui saat digunakan. Kumpulkan variasi:

- jarak dekat dan jauh;
- sudut pandang dan posisi objek berbeda;
- perubahan cahaya/cuaca dan latar;
- beberapa kamera atau resolusi, bila memang akan dipakai;
- objek tunggal, banyak objek, tertutup sebagian, serta gambar tanpa objek target.

Lebih banyak gambar tidak otomatis lebih baik bila isinya duplikat atau hanya mencakup kondisi yang sama. Untuk video, mengambil banyak frame berurutan sering menghasilkan gambar hampir identik.

## Keseimbangan kelas dan contoh negatif

Jika satu kelas jauh lebih sering muncul, model bisa lebih jarang belajar kelas minoritas. Tinjau jumlah gambar dan instance per kelas; jangan hanya menghitung jumlah file, karena satu gambar dapat berisi banyak objek.

Gambar tanpa objek target dapat berguna sebagai contoh background, asalkan label kosong didukung format/tool yang dipakai. Pastikan gambar tersebut tidak berisi target yang lupa dianotasi.

## Cegah data leakage

Jangan membagi frame video yang berdekatan secara acak ke train dan validation/test. Model dapat melihat hampir gambar yang sama di dua split sehingga metrik terlihat tinggi, tetapi generalisasi sebenarnya buruk.

Pisahkan berdasarkan sumber yang independen, misalnya:

- sesi perekaman yang berbeda;
- video atau lokasi berbeda;
- hari/kondisi cahaya berbeda;
- kamera atau deployment environment berbeda.

Simpan test set final dan jangan menggunakannya berulang kali untuk tuning.

## Privasi dan hak data

Gunakan gambar/video yang boleh dipakai untuk training. Perhatikan wajah, plat nomor, lokasi sensitif, izin pemilik data, serta lisensi gambar. Simpan dataset privat bila berisi data internal. Jangan masukkan API key Roboflow atau kredensial ke repository.

## Latihan

1. Tulis definisi kelas dan contoh kasus ambigu.
2. Buat checklist variasi kondisi yang harus direkam.
3. Rancang split berdasarkan video/sesi, bukan frame acak.

**Sebelumnya:** [Bab 1 - Peta ML](01-peta-ml-object-detection.md) | **Selanjutnya:** [Bab 3 - Anotasi Bounding Box](03-anotasi-bounding-box.md)
