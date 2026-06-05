from ultralytics import YOLO
import cv2
from collections import deque

# load model
model = YOLO("runs/detect/train4/weights/best.pt")

# camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# store last 30 frames result
history = deque(maxlen=30)

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    # prediction
    results = model(frame, conf=0.3)

    # default
    detected = "NON-DEFECT"

    for r in results:
        if len(r.boxes) > 0:
            detected = "DEFECT"

    # store result
    history.append(detected)

    # count
    defect_count = history.count("DEFECT")
    non_defect_count = history.count("NON-DEFECT")

    # final decision
    if defect_count > non_defect_count:
        final_text = "DEFECT HIGH ❌"
        color = (0, 0, 255)
    else:
        final_text = "NO DEFECT HIGH ✅"
        color = (0, 255, 0)

    # draw detection boxes
    frame = results[0].plot()

    # show poll counts
    cv2.putText(frame, f"DEFECT: {defect_count}", (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    cv2.putText(frame, f"NON-DEFECT: {non_defect_count}", (30, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    # show final result
    cv2.putText(frame, final_text, (30, 140),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3)

    cv2.imshow("AI Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()