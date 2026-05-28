# 📻 Walkie-Talkie Z₇
**Jahbalon Research · Iași · 2026**

Browser-based push-to-talk walkie-talkie over WebSocket.  
Works on any phone or PC in the same network — no internet required.  
Built for forest use, mesh scenarios, and offline communication.

---

## How it works

```
[Phone A browser] ──▶ WebSocket ──▶ [server.py on Termux] ──▶ [Phone B browser]
```

- Audio captured via `MediaRecorder` (Opus codec, 200ms chunks)
- Transmitted as binary over WebSocket
- Played back via Web Audio API
- Server relays audio to all connected clients except sender

---

## Requirements

**Server (Termux or any Python 3.7+):**
```bash
pip install websockets
python server.py
```

**Client:**  
Open `walkie.html` in any browser — no installation needed.

---

## Usage

1. Start `server.py` on the phone that acts as hub (hotspot recommended)
2. Find the server phone's IP: `ip addr` or `ifconfig` in Termux
3. Open `walkie.html` on all devices, enter the IP, press **CONECTARE**
4. Hold the button to transmit — release to receive

---

## Files

| File | Description |
|------|-------------|
| `server.py` | WebSocket relay server — run in Termux |
| `walkie.html` | PTT client — open in browser |

---

## Network modes

| Mode | Description |
|------|-------------|
| **Hotspot** | One phone creates hotspot, others connect |
| **LAN** | All devices on same WiFi |
| **Mesh** | Works with any IP network — including offline mesh (Meshtastic, etc.) |

---

## Technical notes

- Codec: `audio/webm;codecs=opus` — supported on Android Chrome, Firefox
- Latency: ~200–400ms (chunk size 200ms + WebSocket overhead)
- No server-side audio processing — pure relay
- No authentication — designed for trusted local networks

---

## Part of NOREBO / Jahbalon Research

This tool is part of the broader Z₇³ research framework.  
Related projects: CUBICUM Synth · ILYRIUM Cipher · NOREBO · Solomonar's Gate

**"E pur si torque."**

---

MIT License · Pion + Claude Sonnet 4.6 · 2026
