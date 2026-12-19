# GymPulse — Offline App & Android APK Guide

This folder turns **GymPulse** into a **full-fledged offline-first app** while keeping your original single-file [`GymPulse_Tracker.html`](file:///d:/Advisory/Gemimi/GymPulse_Tracker.html) completely untouched.

---

## Folder Contents

- **`www/`** — Complete installable offline Progressive Web App (PWA):
  - `index.html` — Upgraded GymPulse app with **IndexedDB auto-mirror + recovery**, **persistent storage lock**, **offline status badge**, **install banner**, **local rest-timer notifications**, and **home-screen shortcut routing**.
  - `manifest.webmanifest` — Standalone portrait fullscreen manifest + app shortcuts (`Today`, `Cardio`, `History`).
  - `sw.js` — Cache-first offline Service Worker (`gympulse-offline-v1`).
  - `icons/` — Generated PNG app icons (`192px`, `512px`, `512px maskable`, `180px apple-touch`).
- **`Launch_GymPulse_App.bat` & `serve_app.py`** — 1-click Windows desktop app launcher (uses your installed Python 3.12 + Edge/Chrome `--app` mode with zero browser bars).
- **`package.json`, `capacitor.config.json`, `.github/workflows/build-android-apk.yml`** — Ready-to-build **Capacitor 6 Android APK** scaffold + free cloud APK build workflow!

---

## 1. Run as a Standalone Offline App on Windows PC (Works Now!)

1. Double-click **`Launch_GymPulse_App.bat`**.
2. GymPulse opens in its own clean app window (`http://localhost:8080/`).
   - **Bonus:** Because it runs on `http://localhost`, **offline caching (`sw.js`)**, **IndexedDB backup**, **notifications**, and **Web Bluetooth** all work!
   - *(Optional)* Click the **Install** icon in Edge/Chrome once if you want a permanent Start Menu / Desktop app shortcut.

---

## 2. Install as a Full-Screen Offline App on Android (Recommended — 2 Minutes)

Android Chrome requires `https://` to install a PWA and enable live **Web Bluetooth** watch sync:

1. Drag and drop the **`www`** folder onto **[Netlify Drop](https://app.netlify.com/drop)** (free, zero coding) *or* host **`www/`** on **GitHub Pages**.
2. Open that `https://` link in **Chrome on your Android phone** (wait 2 seconds for `"App cached — ready to use 100% offline!"`).
3. Tap **Install** on the top banner (or Chrome menu `⋮` → **Install app** / **Add to Home screen**).
4. **Done!** GymPulse now launches fullscreen from your home screen with its custom icon, works **100% offline in airplane mode**, supports long-press shortcuts (`Today`, `Cardio`, `History`), and connects to Bluetooth watches!

---

## 3. Build a Real Installable Android `.APK` (Free Cloud Build — No Android Studio Needed!)

Your PC currently doesn't have Node.js, Java, or Android SDK installed, so this folder includes a ready-to-run **GitHub Actions cloud builder** (`.github/workflows/build-android-apk.yml`):

1. Create a free repository on [GitHub](https://github.com/new) (e.g. `gympulse-app`).
2. Upload **everything inside `d:\Advisory\Gemimi\GymPulse_App\`** (including the hidden `.github/workflows/build-android-apk.yml` file!).
3. Open your GitHub repo → **Actions** tab → click **Build GymPulse Android APK** → **Run workflow** (it also runs automatically on every push to `main`).
4. Wait ~3–5 minutes for the green checkmark → scroll to **Artifacts** → download **`GymPulse-Android-APK`** (`app-debug.apk`).
5. Transfer `app-debug.apk` to your Android phone and tap it to install!

> **Optional Health Connect Sync Note:** For silent background step/sleep sync from Samsung Health, Google Fit, Garmin, or Noise/boAt watches without exporting files, you can add a native `@capacitor-community/health` / Health Connect plugin inside the generated `android/` project once you build with Capacitor.

---

## 4. Build Locally on Windows (Optional)

If you later install **Node.js 20 LTS**, **JDK 17**, and **Android Studio (Android SDK)**:

```powershell
cd d:\Advisory\Gemimi\GymPulse_App
npm install
npm run cap:add:android
npm run cap:sync
npm run cap:open:android   # Opens Android Studio -> Build APK
```

---

## Data Safety & Offline Guarantee

- Every change saves synchronously to `localStorage` **and** mirrors asynchronously to **IndexedDB (`gympulse_app_db`)**.
- On startup, GymPulse automatically requests **Persistent Storage** (`navigator.storage.persist()`) so Android protects your workout history from cleanup.
- You can always export a **multi-sheet Excel Workbook (`.xlsx`)**, **`.csv`**, or **`.json` backup** anytime from the **History** tab—zero cloud dependency, zero subscriptions.
