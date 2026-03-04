import cv2
import mediapipe as mp
import math
import pyautogui
import time

# --- KULLANICI AYARLARI ---
pyautogui.FAILSAFE = False
screen_w, screen_h = pyautogui.size()

margin = 180          # Hareket alanı (Düşürdükçe hassasiyet artar)
smoothening = 9       # YUMUŞATMA (Ana hız ayarın burası)
click_ratio = 0.15    
freeze_ratio = 0.25   

plocX, plocY = 0, 0 
clocX, clocY = 0, 0 

# Kontrolcüler (Çakışmayı önlemek için ayırdık)
sol_tik_aktif = False 
drag_active = False   
# -------------------------

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

print("Sanal Fare: Yumuşatma ve Ayrık Kontrol Devrede!")
print("- İşaret Parmağı: Tıkla")
print("- Orta Parmak: Sağ Tık")
print("- Yüzük Parmağı: Basılı Tut / Sürükle")

while cap.isOpened():
    success, img = cap.read()
    if not success: break

    img = cv2.flip(img, 1) 
    h, w, c = img.shape
    
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            landmarks = handLms.landmark
            
            # --- REFERANS ---
            x0, y0 = int(landmarks[0].x * w), int(landmarks[0].y * h)
            x9, y9 = int(landmarks[9].x * w), int(landmarks[9].y * h)
            ref_mesafe = math.hypot(x9 - x0, y9 - y0)
            if ref_mesafe == 0: ref_mesafe = 1
            
            # --- PARMAK UÇLARI ---
            x4, y4 = int(landmarks[4].x * w), int(landmarks[4].y * h)     # Baş 
            x8, y8 = int(landmarks[8].x * w), int(landmarks[8].y * h)     # İşaret
            x12, y12 = int(landmarks[12].x * w), int(landmarks[12].y * h) # Orta
            x16, y16 = int(landmarks[16].x * w), int(landmarks[16].y * h) # Yüzük

            # --- DİNAMİK ORANLAR ---
            oran_isaret = math.hypot(x8 - x4, y8 - y4) / ref_mesafe
            oran_orta = math.hypot(x12 - x4, y12 - y4) / ref_mesafe
            oran_yuzuk = math.hypot(x16 - x4, y16 - y4) / ref_mesafe

            # --- MERKEZ NOKTASI HESABI ---
            cx, cy = (x8 + x4) / 2, (y8 + y4) / 2
            tx = (cx - margin) * screen_w / (w - 2 * margin)
            ty = (cy - margin) * screen_h / (h - 2 * margin)

            # --- KESKİN NİŞANCI VE YUMUŞATMA UYGULAMASI ---
            if (freeze_ratio > oran_isaret > click_ratio) or (freeze_ratio > oran_orta > click_ratio) or (freeze_ratio > oran_yuzuk > click_ratio):
                pass # Parmaklar birleşirken imleci dondurur
            else:
                el_hizi = math.hypot(tx - plocX, ty - plocY)
                
                # Dinamik Yumuşatma: Ana ayarını (smoothening) baz alır
                if el_hizi < 40: 
                    dinamik_smooth = smoothening * 3 # Yavaşlayınca 3 kat ağırlaşır (Nişan alma)
                else:
                    dinamik_smooth = smoothening     # Hızlıyken senin belirlediğin değerde (7) kalır

                clocX = plocX + (tx - plocX) / dinamik_smooth
                clocY = plocY + (ty - plocY) / dinamik_smooth

            mouse_x = max(0, min(screen_w, int(clocX)))
            mouse_y = max(0, min(screen_h, int(clocY)))

            pyautogui.moveTo(mouse_x, mouse_y, _pause=False)
            plocX, plocY = clocX, clocY

            # ===================================================
            # GÖREV DAĞILIMI
            # ===================================================

            # 1. SOL TIK (İşaret + Baş) 
            if oran_isaret < click_ratio:
                if not sol_tik_aktif:
                    pyautogui.click() 
                    sol_tik_aktif = True
                cv2.circle(img, (int(x8), int(y8)), 12, (0, 255, 0), cv2.FILLED) 
            else:
                sol_tik_aktif = False 

            # 2. SAĞ TIK (Orta + Baş)
            if oran_orta < click_ratio and not drag_active:
                cv2.circle(img, (int(x12), int(y12)), 10, (0, 0, 255), cv2.FILLED) 
                pyautogui.rightClick()
                time.sleep(0.3) 

            # 3. SÜRÜKLE VE BIRAK (Yüzük + Baş)
            if oran_yuzuk < click_ratio:
                if not drag_active:
                    pyautogui.mouseDown(button='left')
                    drag_active = True
                cv2.circle(img, (int(x16), int(y16)), 12, (255, 255, 0), cv2.FILLED) 
                sol_tik_aktif = True
            else:
                if drag_active:
                    pyautogui.mouseUp(button='left')
                    drag_active = False
            
            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Sanal Fare - Ayrik Kontrol", img)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()