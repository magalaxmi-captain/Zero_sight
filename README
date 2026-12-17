# Zero-Sight Enterprise — Visual Privacy & Anti-Shoulder-Surfing Suite

**Zero-Sight** is a 100% local, privacy-first visual security suite designed to protect laptops and public workspaces from shoulder surfing, screen snooping, physical residue attacks (smudges & thermal signatures), and credential exposure—with zero cloud video uploads.

> **Live Demo:** `https://YOUR_USERNAME.github.io/zero-sight/`  
> *(Replace `YOUR_USERNAME` with your GitHub username after enabling GitHub Pages.)*

---

## Why Zero-Sight?

Standard laptop displays have wide viewing angles (~178°), turning code, passwords, banking, and confidential documents into an open billboard in cafes, libraries, airports, and offices. Cloud-based webcam tools raise privacy and CPU concerns. **Zero-Sight** runs entirely on-device in volatile RAM—analyzing blind spots locally and triggering instant screen protection in milliseconds.

---

## Core Modules

| Module | What It Does |
| :--- | :--- |
| **Home · Overview** | Click-to-inspect entity cards covering Shoulder Surfing Protection, AI Screen Snooping Detection, 100% Local Processing, Windows Laptop Privacy, and an anti-surfing ecosystem comparison. |
| **1. Live Threat Shield** | Always-on webcam monitor (plus built-in Demo Simulator) with Left/Right red blind-spot zones, rising-edge Finite State Machine (FSM) person counting, dwell filtering, a configurable 2–5 second security alarm buzzer, and instant automated defenses (Dynamic Field Blur, Pitch-Black Blank Screen, or Decoy Spreadsheet). |
| **2. Risk Environment Assessment** | Interactive 180° top-down viewing-cone radar and 0–100 public-space vulnerability scorer based on crowd density, seating angle, brightness, task sensitivity, and active hardware filters. |
| **3. Anti-Surfing Auth Lab** | Interactive prototypes for Randomized PIN Keypads + IR Thermal & Glossy Smudge attack simulation, Cognitive Trapdoor Game, Graphical Passwords (Swipe, Color, SCOT), Eye-Tracking Gaze Dwell entry, Biometrics/FIDO2 passkeys, and VR residual risk assessment. |
| **4. Hardware & Gear Audit** | Verified commercial defense catalog (3M Bright Screen, Kensington MagPro, HP Sure View, Windows 11 Onlooker Detection, Lenovo Glance, YubiKey 5/Bio) plus an interactive Hardware Readiness Audit. |
| **5. Data Storage & Security Vault** | Privacy-by-design architecture featuring zero raw video storage, live Web Crypto **AES-256-GCM** session vault encryption, **SHA-256** hash-chained tamper-evident audit logs, retention controls, and a public-hygiene scorecard. |

---

## Quick Start

### Option 1 — Run Locally with Python (Zero Dependencies)

Requires **Python 3.8+** (uses only the Python standard library—no `pip install` needed).

```bash
git clone https://github.com/YOUR_USERNAME/zero-sight.git
cd zero-sight
python zero_sight_web.py
```

- **Windows:** Double-click `Start_Zero_Sight.bat`
- **macOS / Linux:** Run `./Start_Zero_Sight.sh`

The local web service starts automatically at `http://127.0.0.1:8765`.

### Option 2 — Deploy Live on GitHub Pages

1. Push this repository to GitHub.
2. Open **Settings → Pages**.
3. Under **Source**, choose **Deploy from a branch** → select `main` and `/ (root)` → click **Save**.
4. Your live HTTPS demo will deploy automatically from `index.html`.

---

## Security & Privacy Architecture

- **100% On-Device Processing:** Camera frames are analyzed in RAM and discarded immediately; zero video or biometric frames are saved or transmitted.
- **Rising-Edge FSM Counting:** Independent Left/Right red-zone state latches ensure 1 person = 1 count and 2 people = 2 counts without runaway false increments.
- **Encrypted Audit Telemetry:** Incident logs store sanitized metadata only (timestamp, zone, trigger, action), protected with Web Crypto `AES-256-GCM` and `SHA-256` hash chaining.
- **Zero-Secret Logging:** Plaintext passwords and PINs are never recorded in logs.

---

## Hardware Extension Roadmap

Zero-Sight is designed to pair with an optional **Arduino Mega + 3× HC-SR04 Ultrasonic Sensor Fan** (Left, Center, Right time-division multiplexed polling) and an **ESP8266** advisory dashboard for sub-100 ms camera-free shoulder-surfer detection and posture tracking.

---

## License

This project is licensed under the **MIT License** — see the `LICENSE` file for details.
