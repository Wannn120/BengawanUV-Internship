import argparse
import math
from pathlib import Path
from time import monotonic

import cv2
from ultralytics import YOLO


PRACTICE_DIR = Path(__file__).resolve().parent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deteksi objek pada video menggunakan model YOLO yang sudah dilatih."
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=PRACTICE_DIR / "dataset.mp4",
        help="Path video input (default: dataset.mp4 di folder Practice).",
    )
    parser.add_argument(
        "--model",
        type=Path,
        default=PRACTICE_DIR / "exp.pt",
        help="Path file model YOLO (default: exp.pt di folder Practice).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=PRACTICE_DIR / "output" / "dataset_detected.mp4",
        help="Path video hasil deteksi.",
    )
    parser.add_argument(
        "--confidence",
        type=float,
        default=0.25,
        help="Ambang confidence antara 0 dan 1 (default: 0.25).",
    )
    parser.add_argument(
        "--imgsz",
        type=int,
        default=640,
        help="Ukuran gambar input model (default: 640).",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Tampilkan preview deteksi selama video diproses; tekan Q untuk berhenti.",
    )
    parser.add_argument(
        "--max-frames",
        type=int,
        default=0,
        help="Batas frame yang diproses untuk uji coba (0 = seluruh video).",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=30,
        help="Durasi awal video yang diproses dalam detik (default: 30; 0 = seluruh video).",
    )
    parser.add_argument(
        "--skip-frames",
        type=int,
        default=0,
        help="Lewati inferensi pada sejumlah frame di antara deteksi (default: 0).",
    )
    args = parser.parse_args()

    if not 0 < args.confidence <= 1:
        parser.error("--confidence harus lebih dari 0 dan maksimal 1.")
    if args.imgsz <= 0:
        parser.error("--imgsz harus lebih dari 0.")
    if args.max_frames < 0:
        parser.error("--max-frames tidak boleh negatif.")
    if not math.isfinite(args.duration) or args.duration < 0:
        parser.error("--duration harus berupa angka non-negatif.")
    if args.skip_frames < 0:
        parser.error("--skip-frames tidak boleh negatif.")

    return args


def main() -> None:
    args = parse_args()
    source = args.source.expanduser().resolve()
    model_path = args.model.expanduser().resolve()
    output = args.output.expanduser().resolve()

    if not source.is_file():
        raise FileNotFoundError(f"Video input tidak ditemukan: {source}")
    if not model_path.is_file():
        raise FileNotFoundError(f"File model tidak ditemukan: {model_path}")
    if source == output:
        raise ValueError("Path output tidak boleh sama dengan video input.")

    output.parent.mkdir(parents=True, exist_ok=True)
    print(f"Memuat model: {model_path}", flush=True)
    model = YOLO(str(model_path))
    capture = cv2.VideoCapture(str(source))
    if not capture.isOpened():
        capture.release()
        raise RuntimeError(f"Video tidak dapat dibuka: {source}")

    writer = None
    frame_count = 0
    inference_count = 0
    stopped_early = False
    limit_reached = False
    total_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
    target_frames = 0
    fps = 0.0
    progress_interval = 100
    started_at = monotonic()
    try:
        fps = capture.get(cv2.CAP_PROP_FPS)
        if not math.isfinite(fps) or fps <= 0:
            raise RuntimeError(f"FPS video tidak valid: {fps}")

        frame_limits = [
            limit
            for limit in (
                total_frames,
                int(args.duration * fps) if args.duration > 0 else 0,
                args.max_frames,
            )
            if limit > 0
        ]
        target_frames = min(frame_limits, default=0)

        print(f"Memulai deteksi video: {source}", flush=True)
        while True:
            if target_frames > 0 and frame_count >= target_frames:
                limit_reached = total_frames <= 0 or frame_count < total_frames
                break

            success, frame = capture.read()
            if not success:
                break

            if frame_count % (args.skip_frames + 1) == 0:
                result = model.predict(
                    source=frame,
                    conf=args.confidence,
                    imgsz=args.imgsz,
                    verbose=False,
                )[0]
                annotated_frame = result.plot()
                inference_count += 1
            else:
                annotated_frame = frame

            if writer is None:
                height, width = annotated_frame.shape[:2]
                fourcc = cv2.VideoWriter_fourcc(*"mp4v")
                writer = cv2.VideoWriter(
                    str(output), fourcc, fps, (width, height)
                )
                if not writer.isOpened():
                    raise RuntimeError(f"Video hasil tidak dapat dibuat: {output}")

            writer.write(annotated_frame)
            frame_count += 1
            if frame_count % progress_interval == 0:
                elapsed = monotonic() - started_at
                if target_frames > 0:
                    percentage = frame_count / target_frames * 100
                    remaining = max(target_frames - frame_count, 0)
                    eta = elapsed / frame_count * remaining
                    progress = (
                        f"{frame_count}/{target_frames} frame "
                        f"({percentage:.1f}%), {inference_count} inferensi, "
                        f"perkiraan sisa {eta / 60:.1f} menit"
                    )
                else:
                    progress = (
                        f"{frame_count} frame diproses, {inference_count} inferensi"
                    )
                print(progress, flush=True)

            if args.show:
                cv2.imshow("Hasil Deteksi", annotated_frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    stopped_early = True
                    break
    finally:
        capture.release()
        if writer is not None:
            writer.release()
        if args.show:
            cv2.destroyAllWindows()

    if frame_count == 0:
        raise RuntimeError(f"Tidak ada frame yang dapat dibaca dari video: {source}")

    status = "dihentikan" if stopped_early else "selesai"
    if limit_reached:
        status = "batas durasi/frame tercapai"
    print(
        f"Deteksi {status}: {frame_count} frame "
        f"({frame_count / fps:.1f} detik) diproses, "
        f"{inference_count} inferensi.",
        flush=True,
    )
    print(f"Video hasil disimpan di: {output}", flush=True)


if __name__ == "__main__":
    main()
