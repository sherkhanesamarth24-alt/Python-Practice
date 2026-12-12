
import cv2
from ultralytics import YOLO


class ObjectDetector:

    def __init__(self, model_path="yolo26n.pt"):
        self.model = YOLO(model_path)

    def detect_objects(self, frame):

        results = self.model(frame, verbose=False)

        for result in results:

            for box in result.boxes:

                x1, y1, x2, y2 = map(
                    int, box.xyxy[0].tolist()
                )

                confidence = float(box.conf[0])

                class_id = int(box.cls[0])

                label = self.model.names[class_id]

                if confidence > 0.5:

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

                    text = f"{label}: {confidence:.2f}"

                    cv2.putText(
                        frame,
                        text,
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2
                    )

        return frame


def main():

    detector = ObjectDetector()

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Camera not found!")
        return

    print("Object Detection Started!")
    print("Press Q to exit.")

    try:
        while True:

            success, frame = camera.read()

            if not success:
                break

            output = detector.detect_objects(frame)

            cv2.imshow(
                "AI Object Detection",
                output
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
