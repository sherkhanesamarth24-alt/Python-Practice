
import cv2

video_path = "sample_video.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Cannot open video.")
    exit()

success, frame = cap.read()

if not success:
    print("Error: Cannot read video.")
    cap.release()
    exit()

# Select the object to track
bbox = cv2.selectROI("Select Object", frame, False)

if bbox[2] == 0 or bbox[3] == 0:
    print("No object selected.")
    cap.release()
    cv2.destroyAllWindows()
    exit()

# Create tracker
if hasattr(cv2, "TrackerCSRT_create"):
    tracker = cv2.TrackerCSRT_create()
else:
    tracker = cv2.legacy.TrackerCSRT_create()

tracker.init(frame, bbox)

while True:
    success, frame = cap.read()

    if not success:
        break

    success, bbox = tracker.update(frame)

    if success:
        x, y, w, h = map(int, bbox)

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Object Tracking",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )
    else:
        cv2.putText(
            frame,
            "Tracking Lost",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    cv2.imshow("Object Tracker", frame)

    if cv2.waitKey(30) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

