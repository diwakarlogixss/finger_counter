import cv2
import mediapipe as mp
from gtts import gTTS
import os
import pygame

# ✅ Init pygame mixer (for non-blocking audio playback)
pygame.mixer.init()

spoken_count = -1

# ✅ Setup MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)

finger_tips = [8, 12, 16, 20]
thumb_tip = 4

# ✅ Pre-generate TTS sounds for 0–10
if not os.path.exists("voices"):
    os.makedirs("voices")

for i in range(11):
    file_path = f"voices/{i}.mp3"
    if not os.path.exists(file_path):
        tts = gTTS(text=f"You are showing {i} fingers", lang='en')
        tts.save(file_path)

def play_audio(file_path):
    """Play audio without overlapping previous ones"""
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

# ✅ Setup camera
cap = cv2.VideoCapture(1)  # use 0 for default webcam
cap.set(3, 640)  # width
cap.set(4, 480)  # height

while True:
    success, image = cap.read()
    if not success:
        break

    image = cv2.flip(image, 1)
    h, w, _ = image.shape
    img_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    result = hands.process(img_rgb)

    finger_count = 0

    if result.multi_hand_landmarks and result.multi_handedness:
        for hand_landmarks, hand_handedness in zip(result.multi_hand_landmarks, result.multi_handedness):
            lm_list = [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks.landmark]

            hand_label = hand_handedness.classification[0].label  # "Left" or "Right"

            # ✅ Thumb logic depends on left/right hand
            if hand_label == "Right":
                if lm_list[thumb_tip][0] > lm_list[thumb_tip - 1][0]:
                    finger_count += 1
            else:  # Left hand
                if lm_list[thumb_tip][0] < lm_list[thumb_tip - 1][0]:
                    finger_count += 1

            # ✅ Other fingers
            for tip in finger_tips:
                if lm_list[tip][1] < lm_list[tip - 2][1]:
                    finger_count += 1

            mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # ✅ Voice output only when count changes
    if finger_count != spoken_count and 0 <= finger_count <= 10:
        print(f"🗣️ Speaking: {finger_count}")
        play_audio(f"voices/{finger_count}.mp3")
        spoken_count = finger_count

    # ✅ Display count
    cv2.rectangle(image, (0, 0), (250, 100), (0, 0, 0), -1)
    cv2.putText(image, f'Fingers: {finger_count}', (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 1.8, (0, 255, 0), 3)

    cv2.imshow("Finger Counter with Voice", image)

    if cv2.waitKey(1) & 0xFF == 27:  # press ESC to quit
        break

cap.release()
cv2.destroyAllWindows()
