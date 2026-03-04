# 🖱️ Single-Hand Advanced Virtual Mouse

A refined, AI-assisted computer vision application that turns your webcam into a highly responsive virtual mouse. This version relies entirely on a single hand, using distinct finger combinations for different OS actions while preventing gesture collisions.

## 🏗️ System Architecture & Prompt Engineering

As the **System Architect and Project Manager**, I guided the generative AI to create a streamlined, single-hand logic that prioritized user ergonomics and cursor stability.

My key design implementations in this iteration include:
* **Gesture Separation Logic:** I designed the system to map distinct mouse functions to specific fingers (Index for clicking, Middle for right-clicking, Ring for dragging) to minimize accidental triggers.
* **Collision Prevention (Mutex Locks):** Implemented a state-machine logic (`sol_tik_aktif` and `drag_active` booleans) to ensure that if the ring finger is holding a drag action, the index finger cannot accidentally trigger a separate click command.
* **Dynamic Sniper/Smoothing Algorithm:** I conceptualized a velocity-based smoothing system. When the hand moves fast, the cursor responds linearly. As the hand slows down to "aim" at an icon, the algorithm automatically increases the smoothing factor by 3x, acting as a "Sniper Mode" to eliminate micro-jitters before clicking.

## ✨ Key Features

* **Single-Hand Operation:** Navigate and execute commands using just one hand, offering a more natural UX compared to dual-hand setups.
* **Multi-Finger Action Mapping:**
  * **Index + Thumb:** Left Click 
  * **Middle + Thumb:** Right Click 
  * **Ring + Thumb:** Hold to Drag & Drop 
* **Pre-Click Freeze Mode:** The cursor temporarily suspends movement when fingers enter the "freeze ratio" threshold, ensuring you never miss a click due to hand tremors.
* **Distance Agnostic:** Works flawlessly regardless of how close or far your hand is from the camera, thanks to dynamic ratio calculations based on palm size.

## 🛠️ Installation & Setup

This script runs locally and utilizes your default webcam.

1. Clone this repository.
2. Install the necessary Python libraries:
   ```bash
   pip install opencv-python mediapipe pyautogui

How to Use
Launch the script and position one hand in front of the camera.

Move your hand to control the cursor.

Pinch the respective fingers (Index, Middle, or Ring) to your Thumb to execute commands.

Exit: Press the q key on your keyboard to close the application safely.
