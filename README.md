# Showing Up — Training Tracker

A calm, mobile-first PWA for the one thing that matters: **showing up**. Two
trackers, no guilt, no food/weight/measurement stuff — by design.

- **Weekly Show-Up** — a Mon–Sun grid. Tap a day once you've trained (even a
  15-minute minimum counts). Hit your weekly target (default 4) and the week is
  a **win**. Winning weeks are counted forever. Missed days are neutral — never
  red, never a penalty. Checkboxes auto-reset every Monday and the finished
  week is archived as won / not won.
- **Pull-Up Ladder** — an ordered belt system of milestone rungs. Check one off
  and it stays earned permanently; nothing un-checks itself. A progress bar
  shows how far you've climbed. Rungs are editable and you can add your own.

Everything is stored in `localStorage` on your device, works offline, and is
installable to your home screen.

## Files

| File | Purpose |
|------|---------|
| `index.html` | The whole app (HTML + CSS + JS, self-contained) |
| `manifest.webmanifest` | PWA metadata (name, icons, theme) |
| `sw.js` | Service worker for offline use |
| `icon-192.png`, `icon-512.png`, `icon-512-maskable.png` | App icons |
| `make_icons.py` | Regenerates the icons (optional, no dependencies) |

## Run it

A service worker needs to be served over `http(s)` — opening the file directly
(`file://`) works for the trackers but skips offline/install. Easiest local
server:

```bash
cd Fitness-Tracker
python3 -m http.server 8000
```

Then open `http://localhost:8000` in your browser.

## Get it on your phone's home screen

The simplest path is to host the folder somewhere with HTTPS (GitHub Pages,
Netlify, Vercel, or any static host) and open that URL on your phone.

**iPhone (Safari):**
1. Open the site in **Safari**.
2. Tap the **Share** icon (the square with the up-arrow).
3. Scroll down and tap **Add to Home Screen** → **Add**.
4. Launch it from the new icon — it opens full-screen like a native app.

**Android (Chrome):**
1. Open the site in **Chrome**.
2. Tap the **⋮** menu (or the **Install** banner the app shows).
3. Tap **Install app** / **Add to Home screen** → **Install**.

### Same-network shortcut (no hosting)

On your computer run `python3 -m http.server 8000`, find your computer's
local IP (e.g. `192.168.1.20`), and on your phone — connected to the same
Wi-Fi — visit `http://192.168.1.20:8000`. Note: install/offline features need
HTTPS, so for the full PWA experience use a real host.

## Notes by design

- No food, calorie, weight, or body-measurement tracking. This is a
  consistency-and-performance tracker only.
- No punishment states. The copy stays low-key and encouraging.
- Reduced-motion preferences are respected (animations soften automatically).
