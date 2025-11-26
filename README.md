# AutoMind Simulation CV

Proyek ini adalah simulasi pengendalian mobil virtual menggunakan Computer Vision (Hand Gesture Recognition). Sistem ini menggunakan kamera untuk mendeteksi gestur tangan dan mengirimkan perintah ke simulasi mobil melalui protokol MQTT.

## Fitur
- **Deteksi Gestur Tangan**: Menggunakan MediaPipe untuk mendeteksi jari dan gestur.
- **Komunikasi MQTT**: Mengirim perintah dari controller ke simulasi secara real-time.
- **Simulasi Mobil**: Visualisasi mobil sederhana menggunakan Pygame.

## Prasyarat
- Python 3.10
- Webcam

## Instalasi

1.  Clone repository ini (jika belum):
    ```bash
    git clone https://github.com/rizaledc/Project-Management-CV-Restu-Mertua-Team.git
    cd Project-Management-CV-Restu-Mertua-Team
    ```

2.  Buat virtual environment (opsional tapi disarankan):
    ```bash
    python -m venv .venv
    .\.venv\Scripts\activate
    ```

3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Cara Penggunaan

1.  **Jalankan Simulasi Mobil (Receiver)**:
    Buka terminal baru dan jalankan:
    ```bash
    python mobil_simulasi.py
    ```
    Jendela simulasi mobil akan muncul.

2.  **Jalankan Controller (Sender)**:
    Buka terminal lain dan jalankan:
    ```bash
    python cv_controller.py
    ```
    Kamera akan menyala. Arahkan tangan Anda ke kamera untuk mengendalikan mobil.

## Panduan Gestur

Berikut adalah daftar gestur tangan untuk mengendalikan mobil:

| Gestur | Perintah | Deskripsi |
| :--- | :--- | :--- |
| **5 Jari (Terbuka)** | **MAJU** | Mobil bergerak maju |
| **Kepalan Tangan** | **STOP** | Mobil berhenti |
| **1 Jari (Telunjuk)** | **KANAN** | Mobil belok kanan |
| **2 Jari (Peace)** | **KIRI** | Mobil belok kiri |
| **3 Jari** *atau* **Jempol + Kelingking** | **MUNDUR** | Mobil bergerak mundur |

## Troubleshooting
- Jika kamera tidak muncul, pastikan tidak ada aplikasi lain yang menggunakan webcam.
- Jika mobil tidak merespons, pastikan koneksi internet stabil (karena menggunakan broker MQTT publik).
