import cv2
import numpy as np
from fer import FER
import mediapipe as mp

# Inisialisasi detektor wajah Mediapipe
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# Inisialisasi detektor ekspresi FER (pakai model pre-trained FER2013)
emotion_detector = FER(mtcnn=True)

# Buka kamera
cap = cv2.VideoCapture(1)

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Konversi ke RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Deteksi wajah dengan Mediapipe
        results = face_detection.process(rgb_frame)

        if results.detections:
            for detection in results.detections:
                # Ambil bounding box
                bboxC = detection.location_data.relative_bounding_box
                h, w, c = frame.shape
                x, y, w_box, h_box = int(bboxC.xmin * w), int(bboxC.ymin * h), int(bboxC.width * w), int(bboxC.height * h)

                # Crop wajah
                face_roi = rgb_frame[y:y+h_box, x:x+w_box]

                if face_roi.size > 0:
                    # Prediksi emosi dengan FER
                    emotions = emotion_detector.detect_emotions(face_roi)

                    if emotions:
                        # Ambil dictionary confidence
                        emotion_conf = emotions[0]["emotions"]

                        # Ambil emosi dominan
                        top_emotion = max(emotion_conf, key=emotion_conf.get)
                        score = emotion_conf[top_emotion]

                        # Tampilkan hasil utama di wajah
                        cv2.putText(frame, f"{top_emotion} ({score:.2f})",
                                    (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9,
                                    (0, 255, 0), 2)

                        # Gambar grafik bar di samping wajah
                        bar_x = x + w_box + 10
                        bar_y = y
                        bar_h = 15
                        for idx, (emo, val) in enumerate(emotion_conf.items()):
                            emo_text = f"{emo}: {val:.2f}"
                            cv2.putText(frame, emo_text, (bar_x, bar_y + idx*20),
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

                            # Panjang bar sesuai confidence
                            bar_length = int(val * 100)
                            cv2.rectangle(frame, (bar_x+100, bar_y + idx*20 - 8),
                                          (bar_x+100 + bar_length, bar_y + idx*20 + 5),
                                          (0, 255, 0), -1)

                # Gambar bounding box wajah
                mp_drawing.draw_detection(frame, detection)

        cv2.imshow('Deteksi Ekspresi Wajah + Grafik', frame)

        if cv2.waitKey(5) & 0xFF == 27:  # Tekan ESC untuk keluar
            break

cap.release()
cv2.destroyAllWindows()
