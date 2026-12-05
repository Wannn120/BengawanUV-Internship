import argparse

import cv2
from ultralytics import YOLO, YOLOWorld


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deteksi objek umum dari webcam menggunakan Ultralytics YOLO."
    )
    parser.add_argument(
        "--camera",
        type=int,RW
￼
RIDWANs Workspace
Core Plan · 1 Member
Your role: Admin
￼
Upgrade
￼
￼
My Account
￼
Expand
Roboflow Home
Translation check
RIDWANS WORKSPACE
Object Detection
Roboboat
￼
￼
DATA
Upload Data
Annotate
Dataset
17
Versions
Analytics
Classes & Tags
￼
MODELS
Train
Models
NAS
Test
￼
DEPLOY
Deployments
Active Learning
￼
Missing project description
Unassigned
0
￼
￼
No unassigned media
￼
Upload
Annotating
1
￼
Uploaded on 11/27/26 at 7:41 pm
1,614
8
1,606
￼
An hour ago
￼
Assigned to You
￼
Annotate
Dataset
17
￼
￼
￼
Uploaded on 11/27/26 at 7:41 pm: Job 18
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 17
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 16
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 15
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 14
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 13
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 12
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 11
1
￼
A few seconds ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 10
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 9
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 8
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 7
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 6
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 5
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 4
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 3
1
￼
A minute ago
￼
Uploaded on 11/27/26 at 7:41 pm: Job 2
1
￼
A minute ago
￼
￼
Annotate
￼
Uploaded on 11/27/26 at 7:41 pm
￼
Start Annotating
￼
Submit for Review
￼
Unannotated
1,631
￼
Annotated
0
￼
￼
Sort By
Newest
dataset_mp4-0037.jpg

dataset_mp4-0034.jpg

dataset_mp4-0029.jpg

dataset_mp4-0025.jpg

dataset_mp4-0033.jpg

dataset_mp4-0026.jpg

dataset_mp4-0030.jpg

dataset_mp4-0028.jpg

dataset_mp4-0036.jpg

dataset_mp4-0027.jpg

dataset_mp4-0015.jpg

dataset_mp4-0002.jpg

dataset_mp4-0009.jpg

dataset_mp4-0018.jpg

dataset_mp4-0013.jpg

dataset_mp4-0000.jpg

dataset_mp4-0019.jpg

dataset_mp4-0001.jpg

dataset_mp4-0004.jpg

dataset_mp4-0014.jpg

dataset_mp4-0017.jpg

dataset_mp4-0023.jpg

dataset_mp4-0011.jpg

dataset_mp4-0016.jpg

dataset_mp4-0020.jpg

dataset_mp4-0024.jpg

dataset_mp4-0022.jpg

dataset_mp4-0003.jpg

dataset_mp4-0007.jpg

dataset_mp4-0021.jpg

dataset_mp4-0010.jpg

dataset_mp4-0006.jpg

dataset_mp4-0012.jpg

dataset_mp4-0008.jpg

dataset_mp4-0005.jpg

dataset_mp4-0097.jpg

dataset_mp4-0108.jpg

dataset_mp4-0109.jpg

dataset_mp4-0105.jpg

dataset_mp4-0114.jpg

dataset_mp4-0106.jpg

dataset_mp4-0100.jpg

dataset_mp4-0099.jpg

dataset_mp4-0098.jpg

dataset_mp4-0103.jpg

dataset_mp4-0102.jpg

dataset_mp4-0107.jpg

dataset_mp4-0101.jpg

dataset_mp4-0113.jpg

dataset_mp4-0093.jpg

Per page:
￼50
1 - 50
of 1,631
￼
￼1
￼2
...
￼33
￼
Details
￼
Progress
1631 items
0
1,631
Instructions
￼Edit
No instructions
Assignment
￼Reassign
￼
ridwansuryapamuji@gmail.com
Labeler
Timeline
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1614 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1615 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1616 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1617 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1618 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1619 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1620 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1621 image(s) remain in this job.
A few seconds ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1622 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1623 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1624 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1625 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1626 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1627 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1628 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1629 image(s) remain in this job.
A minute ago
￼
SHVyQZxgNpdLKM0dGhH5f7GzMPq2 added 1 image(s) to the dataset. 1630 image(s) remain in this job.
A minute ago
￼
Job created and assigned to ridwansuryapamuji@gmail.com.
An hour ago
Image added to dataset
￼
Image added to dataset
￼
￼
￼
Back to Roboboat
￼
dataset_mp4-0001.jpg
Labels
Attributes
Comments
History
Raw Data
Job Details
Annotations
16
￼
Group:
Roboboat
Classes

Layers

 
greenBuoy
4
 
redBuoy
12
￼
Find Objects with AI
Tags
No Tags Applied
Type and select tags below to add them to the image.
￼￼
Add
More Actions
￼
￼Hide Image List
 Annotation Editor

￼
Delete
Save (Enter)

Approve Prediction
Convert to Negative
Convert to Smart Polygon
Convert to Box
Convert Individually
Merge Same Classes
Convert to Smart Mask
Convert to Mask
Convert to Mask
Convert to Box
Convert to Polygon
Bring to Front
Send to Back
Bring Forward
Send Backward
Duplicate Object
Delete
￼
50%
￼
￼
￼
RESET
￼
￼
Uploaded on 11/27/26 at 7:41 pm
￼
1 / 1614
￼
￼
Add to Dataset
￼
Send to Unannotated
￼
￼
dataset_mp4-0001.jpg
￼
￼
dataset_mp4-0004.jpg
￼
￼
dataset_mp4-0014.jpg
￼
￼
dataset_mp4-0017.jpg
￼
￼
dataset_mp4-0023.jpg
￼
￼
dataset_mp4-0011.jpg
￼
￼
dataset_mp4-0016.jpg

        default=0,
        help="Indeks kamera yang digunakan (default: 0).",
    )
    parser.add_argument(
        "--model",
        default="yolo11n.pt",
        help="File model YOLO (default: yolo11n.pt; varian nano yang lebih ringan).",
    )
    parser.add_argument(
        "--confidence",
        type=float,
        default=0.2,
        help="Ambang confidence antara 0 dan 1 (default: 0.2).",
    )
    parser.add_argument(
        "--imgsz",
        type=int,
        default=960,
        help="Ukuran gambar input model (default: 960; lebih besar lebih detail dan lambat).",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=1280,
        help="Resolusi kamera yang diminta (default: 1280). Kamera boleh mengabaikannya.",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=720,
        help="Resolusi kamera yang diminta (default: 720). Kamera boleh mengabaikannya.",
    )
    parser.add_argument(
        "--world-classes",
        nargs="+",
        metavar="LABEL",
        help=(
            "Aktifkan YOLO-World dan tentukan label bebas, contoh: "
            '--world-classes person "coffee mug" laptop'
        ),
    )
    parser.add_argument(
        "--enhance",
        action="store_true",
        help="Coba peningkatan kontras dan penajaman ringan; hasilnya tergantung kondisi kamera.",
    )
    parser.add_argument(
        "--augment",
        action="store_true",
        help="Gunakan test-time augmentation (lebih lambat, tidak selalu lebih akurat).",
    )
    args = parser.parse_args()

    if not 0 < args.confidence <= 1:
        parser.error("--confidence harus lebih dari 0 dan maksimal 1.")
    if args.imgsz <= 0:
        parser.error("--imgsz harus lebih dari 0.")
    if args.width <= 0 or args.height <= 0:
        parser.error("--width dan --height harus lebih dari 0.")

    return args


def enhance_frame(frame):
    """Increase local contrast and edge sharpness for an optional inference trial."""
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
    lightness, channel_a, channel_b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=1.5, tileGridSize=(8, 8))
    lightness = clahe.apply(lightness)
    contrast_frame = cv2.cvtColor(
        cv2.merge((lightness, channel_a, channel_b)), cv2.COLOR_LAB2BGR
    )
    blurred = cv2.GaussianBlur(contrast_frame, (0, 0), sigmaX=1.0)
    return cv2.addWeighted(contrast_frame, 1.25, blurred, -0.25, 0)


def main() -> None:
    args = parse_args()
    camera = cv2.VideoCapture(args.camera)

    if not camera.isOpened():
        print(
            f"Kamera indeks {args.camera} tidak dapat dibuka. "
            "Coba indeks lain dengan opsi --camera."
        )
        return

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)
    actual_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
    actual_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"Resolusi kamera: {actual_width}x{actual_height}")

    try:
        if args.world_classes:
            model = YOLOWorld("yolov8s-worldv2.pt")
            model.set_classes(args.world_classes)
            print(f"Mode YOLO-World. Label yang dicari: {', '.join(args.world_classes)}")
        else:
            model = YOLO(args.model)

        print("Deteksi berjalan. Tekan Q pada jendela kamera untuk keluar.")

        while True:
            success, frame = camera.read()
            if not success:
                print("Frame dari kamera tidak dapat dibaca.")
                break

            inference_frame = enhance_frame(frame) if args.enhance else frame
            results = model.predict(
                source=inference_frame,
                conf=args.confidence,
                imgsz=args.imgsz,
                augment=args.augment,
                verbose=False,
            )
            annotated_frame = results[0].plot(img=frame.copy())
            cv2.imshow("YOLO - Deteksi Objek Umum", annotated_frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
