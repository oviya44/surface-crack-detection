from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# 🔥 FORCE CAMERA FORMAT (MAIN FIX)
cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("Camera open aagala ❌")
    exit()

while True:
    ret, frame = cap.read()

    if not ret or frame is None:
        print("Frame issue ❌")
        continue

    frame = cv2.flip(frame, 1)

    results = model(frame)
    frame = results[0].plot()

    cv2.imshow("AI Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()