# Zero-Sight Enterprise — Visual Privacy & Anti-Shoulder-Surfing Suite

**Zero-Sight** is a 100% local, browser- and Python-powered visual privacy suite built to protect Windows laptops and public workspaces from shoulder surfing, screen snooping, smudge/thermal PIN attacks, and credential exposure—with zero cloud video uploads.

## Key Modules

1. **Home · Overview** — Click-to-inspect entity cards covering Shoulder Surfing Protection, AI Screen Snooping Detection, 100% Local Processing, Windows Laptop Privacy, and an anti-surfing ecosystem benchmark.
2. **Live Threat Shield** — Always-on webcam monitor (plus built-in Demo Simulator) with Left/Right red blind-spot zones, rising-edge Finite State Machine (FSM) person counting (prevents runaway counts), configurable 2–5 second security alarm buzzer, dwell filtering, and instant defenses (Dynamic Field Blur, Pitch-Black Blank Screen, Decoy Spreadsheet).
3. **Risk Environment Assessment** — Interactive 180° top-down viewing-cone radar and 0–100 public-space vulnerability scorer with smart auto-dimming guidance.
4. **Anti-Surfing Auth & Attack Lab** — Interactive prototypes for Randomized PIN Keypads + IR Thermal & Glossy Smudge Attack simulation, Cognitive Trapdoor Game, Graphical Passwords (Swipe, Color, SCOT), Eye-Tracking Gaze Dwell entry, Biometrics/FIDO2 passkeys, and VR residual risk assessment.
5. **Hardware & Gear Audit + Encrypted Vault** — Commercial defense catalog (3M Bright Screen, Kensington MagPro, HP Sure View, Windows 11 HPD, Lenovo Glance, YubiKey 5/Bio) and live Web Crypto **AES-256-GCM** encryption + **SHA-256** hash-chained audit logs.

## Quick Start

### Option 1 — Run Locally with Python (Zero Dependencies)
```bash
python zero_sight_web.py
```
Or double-click `Start_Zero_Sight.bat` on Windows (`./Start_Zero_Sight.sh` on macOS/Linux). The app opens automatically at `http://127.0.0.1:8765`.

### Option 2 — Host Live on GitHub Pages
Because the standalone suite is packaged as `index.html`, you can enable **Settings → Pages → Deploy from branch (`main` / `/ (root)`)** to get a live HTTPS demo URL immediately.

## Privacy & Security Principles
- **Zero Raw Video Storage:** Camera frames are processed strictly in volatile RAM and discarded immediately.
- **Encrypted Metadata Only:** Incident telemetry uses Web Crypto `AES-256-GCM` and `SHA-256` hash chaining.
- **Hardware-Extensible:** Designed to pair with an optional Arduino Mega + 3× HC-SR04 ultrasonic fan for sub-100 ms camera-free detection.

## License
MIT
