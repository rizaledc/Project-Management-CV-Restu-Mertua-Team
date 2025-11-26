import cv2
import mediapipe as mp
import paho.mqtt.client as mqtt
import time


BROKER = "broker.hivemq.com"
TOPIC = "restumertua/automind/control/final_cv"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "AI_Hand_Controller")
print("Menghubungkan ke Cloud...")
try:
    client.connect(BROKER, 1883, 60)
    print("TERHUBUNG! Siap membaca tangan.")
except:
    print("Gagal koneksi internet.")

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

def list_available_cameras():
    """Cek kamera yang tersedia (index 0-3)."""
    available_cameras = []
    for i in range(4):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            available_cameras.append(i)
            cap.release()
    return available_cameras

# --- PILIH KAMERA ---
print("Mencari kamera...")
cameras = list_available_cameras()

if not cameras:
    print("Tidak ada kamera yang terdeteksi!")
    exit()

print(f"Kamera tersedia di index: {cameras}")
if len(cameras) == 1:
    cam_index = cameras[0]
    print(f"Menggunakan kamera default: {cam_index}")
else:
    try:
        cam_index = int(input("Pilih index kamera yang ingin digunakan: "))
    except ValueError:
        cam_index = 0
        print("Input tidak valid, menggunakan default 0.")

cap = cv2.VideoCapture(cam_index)
last_cmd = "STOP"

def kirim(cmd):
    global last_cmd
    # Kirim hanya jika perintah berubah (agar tidak spamming)
    if cmd != last_cmd:
        client.publish(TOPIC, cmd)
        print(f"Mengirim: {cmd}")
        last_cmd = cmd

print("\nINSTRUKSI GESTUR")
print("🖐  5 Jari (Buka)   = MAJU")
print("✊  Kepalan Tangan    = STOP")
print("☝️  1 Jari (Telunjuk) = KANAN")
print("✌️  2 Jari (Peace)    = KIRI")
print("🤟  3 Jari / Jempol+Kelingking = MUNDUR")
print("Tekan 'q' di jendela kamera untuk keluar.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("Kamera tidak terdeteksi.")
        continue

    # Flip horizontal agar seperti cermin (Natural)
    image = cv2.flip(image, 1)
    
    # Konversi BGR (OpenCV) ke RGB (MediaPipe)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image_rgb)

    command = "STOP" # Default jika tangan tidak ada

    if results.multi_hand_landmarks and results.multi_handedness:
        for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Label Tangan: "Left" atau "Right"
            # Note: MediaPipe sering terbalik jika kamera di-flip. 
            # Jika di-flip horizontal (mirror), "Right" di layar adalah tangan Kanan user.
            hand_label = handedness.classification[0].label 
            
            fingers = []
            
            # Titik ujung jari: [Jempol(4), Telunjuk(8), Tengah(12), Manis(16), Kelingking(20)]
            
            # 1. Cek Jempol (Logika X / Horizontal)
            # Logic tergantung tangan Kanan atau Kiri
            if hand_label == "Right":
                # Tangan Kanan: Jempol ada di sebelah KIRI jari lain (X lebih kecil)
                if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
                    fingers.append(1)
                else:
                    fingers.append(0)
            else:
                # Tangan Kiri: Jempol ada di sebelah KANAN jari lain (X lebih besar)
                if hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x:
                    fingers.append(1)
                else:
                    fingers.append(0)

            # Di layar, Y=0 itu paling atas. Jadi makin kecil Y, makin tinggi posisinya.
            tips = [8, 12, 16, 20]
            for tip in tips:
                if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip-2].y:
                    fingers.append(1)
                else:
                    fingers.append(0)

            total_fingers = fingers.count(1)

            
            if total_fingers == 5:
                command = "MAJU"
            elif total_fingers == 0:
                command = "STOP"
            elif fingers[1] == 1 and total_fingers == 1:
                command = "KANAN"
            elif fingers[1] == 1 and fingers[2] == 1 and total_fingers == 2:
                command = "KIRI"
            elif total_fingers == 3 or (fingers[0] == 1 and fingers[4] == 1):
                command = "MUNDUR" # 3 Jari atau Pose Telepon
            
            # Tampilkan teks di layar
            cv2.rectangle(image, (0,0), (250, 80), (0,0,0), -1)
            cv2.putText(image, f"{hand_label}: {total_fingers} Jari", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(image, command, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            kirim(command)

    cv2.imshow('AutoMind AI Vision', image)
    
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()