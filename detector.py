from ultralytics import YOLO
from pathlib import Path
import cv2

MODEL_PATH = Path(__file__).parent / "best.pt"

model = YOLO(str(MODEL_PATH))


def detect_image(image_path, confidence=0.25):
    results = model.predict(
        source=image_path,
        conf=confidence,
        verbose=False
    )

    result = results[0]
    annotated_image = result.plot()

    detections = []

    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence_score = float(box.conf[0])

        detections.append({
            "class": model.names[class_id],
            "confidence": round(confidence_score * 100, 2),
            "class_id": class_id
        })

    return annotated_image, detections


def detect_video(video_path, confidence=0.25):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Unable to open video file.")

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    output_path = str(
        Path(video_path).with_name("detected_video.mp4")
    )

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    out = cv2.VideoWriter(
        output_path,
        fourcc,
        fps if fps > 0 else 25,
        (width, height)
    )

    total_detections = 0
    fire_count = 0
    smoke_count = 0
    confidence_scores = []

    try:
        while cap.isOpened():
            success, frame = cap.read()

            if not success:
                break

            results = model.predict(
                source=frame,
                conf=confidence,
                verbose=False
            )

            result = results[0]
            annotated_frame = result.plot()

            for box in result.boxes:
                class_id = int(box.cls[0])
                class_name = model.names[class_id].lower()

                confidence_score = float(box.conf[0]) * 100
                confidence_scores.append(confidence_score)

                total_detections += 1

                if class_name == "fire":
                    fire_count += 1

                elif class_name == "smoke":
                    smoke_count += 1

            out.write(annotated_frame)

    finally:
        cap.release()
        out.release()

    average_confidence = (
        round(sum(confidence_scores) / len(confidence_scores), 2)
        if confidence_scores else 0
    )

    return (
        output_path,
        total_detections,
        fire_count,
        smoke_count,
        average_confidence
    )
