import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
from scipy.spatial.distance import cosine
from datetime import datetime

# Streamlit setup
st.set_page_config(page_title="Intruder Detection", layout="wide")
st.title("🔒 Intruder Detection with Face Mesh")

# State setup
if "known_meshes" not in st.session_state:
    st.session_state.known_meshes = {}  # name → flattened mesh
if "running" not in st.session_state:
    st.session_state.running = False

# Sidebar: Enroll known faces
with st.sidebar:
    st.header("🧑‍💼 Enroll Known Face")
    photo = st.camera_input("Capture your face")
    name = st.text_input("Name", key="enroll_name")
    if photo and st.button("➕ Enroll Face"):
        if not name.strip():
            st.error("Please provide a name")
        else:
            img = cv2.imdecode(np.frombuffer(photo.getvalue(), np.uint8), cv2.IMREAD_COLOR)
            rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            with mp.solutions.face_mesh.FaceMesh(
                static_image_mode=True,
                max_num_faces=1,
                refine_landmarks=True,
                min_detection_confidence=0.8
            ) as mesh:
                res = mesh.process(rgb)

            if not res.multi_face_landmarks:
                st.error("No face detected—try again")
            else:
                lm = res.multi_face_landmarks[0].landmark
                coords = [(p.x, p.y, p.z) for p in lm]
                flat = np.array(coords).flatten()
                st.session_state.known_meshes[name.strip()] = flat
                st.success(f"Enrolled mesh for '{name.strip()}'")

# Show known faces
if st.session_state.known_meshes:
    st.sidebar.header("Known faces:")
    for nm in st.session_state.known_meshes:
        st.sidebar.write(f"• {nm}")

# Sidebar: Control panel
with st.sidebar:
    threshold = st.slider("Similarity threshold", 0.80, 1.0, 0.98, 0.01)
    min_detection_confidence = st.slider("Min Detection Confidence", 0.50, 1.0, 0.7, 0.01)
    if st.button("▶️ Start Detection"):
        st.session_state.running = True
    if st.button("⏹️ Stop Detection"):
        st.session_state.running = False

# MediaPipe drawing setup
mp_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils
landmark_spec = mp_drawing.DrawingSpec(color=(0,255,0), thickness=0, circle_radius=0)
conn_spec = mp_drawing.DrawingSpec(color=(0,128,255), thickness=1)

# Display areas
frame_slot = st.empty()
label_slot = st.empty()
ALERT_COOLDOWN = 10
last_alert = datetime.now()

# Detection loop
if st.session_state.running:
    if not st.session_state.known_meshes:
        st.error("No known faces enrolled—please enroll at least one.")
    else:
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            st.error("❌ Could not open webcam.")
            st.stop()

        st.success("🟢 Detection running...")

        with mp_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=5,
            refine_landmarks=True,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=0.5
        ) as mesh:
            while cap.isOpened() and st.session_state.running:
                ret, frame = cap.read()
                if not ret:
                    st.error("⚠️ Could not read from webcam.")
                    break

                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                res = mesh.process(rgb)

                alerts = []
                if res.multi_face_landmarks:
                    for face_mesh in res.multi_face_landmarks:
                        # Draw fewer points (only contours)
                        mp_drawing.draw_landmarks(
                            image=frame,
                            landmark_list=face_mesh,
                            connections=mp_mesh.FACEMESH_CONTOURS,
                            landmark_drawing_spec=landmark_spec,
                            connection_drawing_spec=conn_spec
                        )

                        # Flatten mesh
                        flat = np.array([(p.x, p.y, p.z) for p in face_mesh.landmark]).flatten()

                        # Compare with known meshes
                        best_name, best_sim = "Unknown", 0.0
                        for nm, ref in st.session_state.known_meshes.items():
                            s = 1 - cosine(flat, ref)
                            if s > best_sim:
                                best_name, best_sim = nm, s

                        if best_sim < threshold:
                            label = f"Intruder (similarity: {best_sim:.2f})"
                            if (datetime.now() - last_alert).total_seconds() > ALERT_COOLDOWN:
                                last_alert = datetime.now()
                                alerts.append(f"Intruder detected at {last_alert.strftime('%H:%M:%S')}")
                        else:
                            label = f"{best_name} (similarity: {best_sim:.2f})"

                        # Draw label
                        cv2.putText(frame, label, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1,
                                    (0, 255, 0) if best_sim >= threshold else (0, 0, 255), 2)

                # Always update frame and label
                frame_slot.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), channels="RGB", use_container_width=True)
                if alerts:
                    for a in alerts:
                        st.warning(a)
                elif res.multi_face_landmarks:
                    label_slot.info("Faces detected and processed.")
                else:
                    label_slot.info("No face detected.")

        cap.release()
        st.success("🛑 Detection stopped.")