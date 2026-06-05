import streamlit as st
import cv2
import time
from ultralytics import YOLO

st.set_page_config(page_title="Defect Detection", layout="wide")

st.title("🔍 AI Real-Time Defect Detection")

# Load model
model = YOLO("runs/detect/train4/weights/best.pt")

st.sidebar.title("Controls")
st.sidebar.write("Click button to capture and analyze")

run = st.button("📸 Capture & Analyze")

FRAME_WINDOW = st.image([])

if run:

    # ✅ FIXED CAMERA (no CAP_DSHOW)
    cap = cv2.VideoCapture(0)

    # check camera
    if not cap.isOpened():
        st.error("❌ Camera not opening")
        st.stop()

    defect_count = 0
    non_defect_count = 0

    # capture frames
    for i in range(30):
        ret, frame = cap.read()

        if not ret:
            st.error("❌ Camera error")
            break

        # YOLO prediction
        results = model(frame, conf=0.3)

        detected = "NON-DEFECT"

        for r in results:
            if len(r.boxes) > 0:
                detected = "DEFECT"

        if detected == "DEFECT":
            defect_count += 1
        else:
            non_defect_count += 1

        # show live frame
        frame = results[0].plot()
        FRAME_WINDOW.image(frame, channels="BGR")

        # small delay (prevents crash)
        time.sleep(0.05)

    cap.release()

    # calculate result
    total = defect_count + non_defect_count

    if total > 0:
        defect_percent = (defect_count / total) * 100
        non_defect_percent = (non_defect_count / total) * 100
    else:
        defect_percent = 0
        non_defect_percent = 0

    # FINAL OUTPUT
    st.markdown("## 📊 Final Result")

    st.write(f"🔴 Defect: {defect_percent:.2f}%")
    st.write(f"🟢 Non-Defect: {non_defect_percent:.2f}%")

    if defect_percent > non_defect_percent:
        st.error("❌ DEFECT DETECTED")
    else:
        st.success("✅ NO DEFECT")