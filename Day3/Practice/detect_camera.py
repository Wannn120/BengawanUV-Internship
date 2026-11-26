import argparse

import cv2
from ultralytics import YOLO, YOLOWorld


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deteksi objek umum dari webcam menggunakan Ultralytics YOLO."
    )
    parser.add_argument(
        "--camera",
        type=int,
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
