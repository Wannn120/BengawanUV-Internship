# Materi Day 4: Dataset, Training, dan YOLO

Materi Day 4 membahas alur membangun model object detection: mengumpulkan dan memberi anotasi gambar, menyiapkan dataset/version di Roboflow, mengekspor format Ultralytics YOLO, melatih dan mengevaluasi model, lalu menggunakan serta mengekspor bobot untuk deployment.

## Daftar Materi

| No | Bab | File | Topik |
|---|---|---|---|
| 1 | Peta Machine Learning & Object Detection | [01-peta-ml-object-detection.md](materi/01-peta-ml-object-detection.md) | Dataset, training, validation, inference, model |
| 2 | Mengumpulkan dan Merancang Dataset | [02-merancang-dataset.md](materi/02-merancang-dataset.md) | Kelas, variasi, representasi kondisi nyata, kebocoran data |
| 3 | Anotasi Bounding Box | [03-anotasi-bounding-box.md](materi/03-anotasi-bounding-box.md) | Label kelas, kotak, konsistensi, quality control |
| 4 | Workflow Roboflow | [04-workflow-roboflow.md](materi/04-workflow-roboflow.md) | Project, upload, annotate, review, dataset version, export |
| 5 | Split, Preprocessing, dan Augmentasi | [05-split-preprocessing-augmentasi.md](materi/05-split-preprocessing-augmentasi.md) | Train/valid/test, transformasi, data leakage |
| 6 | Format Dataset YOLO | [06-format-dataset-yolo.md](materi/06-format-dataset-yolo.md) | Struktur folder, label normalized, `data.yaml` |
| 7 | Training dengan Ultralytics | [07-training-ultralytics.md](materi/07-training-ultralytics.md) | Transfer learning, parameter training, checkpoint |
| 8 | Evaluasi dan Perbaikan Model | [08-evaluasi-model.md](materi/08-evaluasi-model.md) | Precision, recall, mAP, confusion matrix, overfitting |
| 9 | Bobot `.pt` dan Inferensi Video | [09-pt-inferensi-video.md](materi/09-pt-inferensi-video.md) | `best.pt`, `last.pt`, inference, penggunaan model Day4 |
| 10 | Faktor Akurasi dan Efisiensi | [10-akurasi-efisiensi.md](materi/10-akurasi-efisiensi.md) | Data, ukuran model, resolusi, GPU/CPU, frame skipping |
| 11 | Export dan Deployment Model | [11-export-deployment.md](materi/11-export-deployment.md) | ONNX, TensorRT, OpenVINO, quantization, pemilihan runtime |

## Web Statis

Buka [web/index.html](web/index.html) untuk portal materi Day 4. Portal utama pembelajaran ada di [../index.html](../index.html).

## Praktik yang Menjadi Acuan

- [Practice README](Practice/README.md) menjelaskan penggunaan `exp.pt` untuk inferensi pada `dataset.mp4`.
- Script [detect_video.py](Practice/detect_video.py) menyimpan anotasi video dan menyediakan opsi durasi, jumlah frame, ukuran inference, serta skip frame.

> Folder praktik yang tersedia berisi `exp.pt`, video input, dan script inferensi. File konfigurasi training, dataset anotasi, dan log training belum tampak di folder ini; contoh training di materi adalah alur umum yang perlu disesuaikan dengan dataset hasil export Roboflow.

## Referensi

- [Roboflow Annotate](https://docs.roboflow.com/datasets/annotate/annotate/use-roboflow-annotate)
- [Roboflow Dataset Versions](https://docs.roboflow.com/datasets/versions/dataset-versions)
- [Ultralytics Object Detection Datasets](https://docs.ultralytics.com/datasets/detect/)
- [Ultralytics Train Mode](https://docs.ultralytics.com/modes/train/)
- [Ultralytics Export Mode](https://docs.ultralytics.com/modes/export/)
