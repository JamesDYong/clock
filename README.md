# Legacy iPad HomeView Clock & Smart Calendar (iOS 9.3.5 Compatible)

A lightweight, full-screen web-based **Flip Clock, Smart Calendar, Digital Photo Frame, and Morning Voice Briefing Hub** engineered specifically to breathe new life into legacy iPads (such as iPad mini 1st Gen running **iOS 9.3.5**).

Live Demo: [https://github.io](https://github.io)

---

## 🎯 Project Purpose
Old iPads stuck on iOS 9.3.5 can no longer run modern apps from the App Store or Apple's Shortcuts automation. This single-file web application transforms a legacy device into a dedicated, 24/7 bedside or desk **HomeView Smart Display** without requiring jailbreaking, third-party apps, or complex backend servers.

---

## ✨ Key Features

### 1. Retro Flip Clock & Asymmetric 3-Column Calendar
* **Smooth Flip Animation**: Classic split-flap clock display with 12-hour (AM/PM) format and customized vertical spacing optimized for 4:3 iPad screens.
* **One-Tap Mode Switching (`CALENDAR` ↔ `CLOCK`)**: Switches the top display into a 3-card date view (**Day of Week / Month / Date**) with an enlarged **Year** indicator, while moving the real-time digital clock below.
* **Asymmetric Card Sizing**: Proportionally sized cards (`32vw` for 3-letter Day/Month, `24.5vw` for 2-digit Date) ensure visually uniform spacing across all three panels.

### 2. Interactive Monthly Calendar & Multi-Event D-Day Tracker
* **Monthly Grid View (`MONTH`)**: Displays a full 12-month calendar built with legacy-compatible Flexbox layouts.
* **South Korean Public Holidays**: Automatically highlights Sundays and Korean national holidays (including Lunar New Year, Buddha's Birthday, and Chuseok for 2026–2028) in red with holiday names.
* **Custom Anniversaries & Lunar Birthdays**:
  * Tap the bottom D-Day bar or any calendar date to add, edit, or delete multiple events (supports both one-time and annual recurring events).
  * Registered dates are marked with a **blue heart (`♥`)** on the monthly grid.
  * Automatically pre-calculates and registers 10 years (2026–2035) of solar dates for specific Lunar birthdays.
* **Auto-Updating D-Day**: Automatically displays the closest upcoming event and rolls over to the next milestone at midnight.

### 3. Privacy-First Digital Photo Frame (`PHOTO`)
* **100% Client-Side Processing**: Photos are loaded directly from the iPad's local Photo Library via `FileReader` and never uploaded to any external server.
* **Smooth Crossfade Slideshow**: Transitions every 10 seconds using `onload` image synchronization to prevent frame flickering on older hardware.

### 4. Morning Voice Briefing & Built-in Chime Alarm (`BRIEFING`)
* **Customizable Alarm Time**: Tap the time button (`07:00`) to set the daily wake-up schedule via an in-app modal picker.
* **Korean TTS Weather Briefing**: Fetches real-time temperature and humidity for **Goyang-si, South Korea** (`wttr.in` API) and reads a Korean morning greeting using the iPad's built-in `speechSynthesis` engine.
* **Web Audio API Chime**: Automatically plays a gentle, synthesized music-box melody immediately after the voice briefing ends.

---

## 🛠 Technical Constraints & Workarounds for iOS 9.3.5

Developing for Safari on iOS 9.3.5 (released in 2016) required overcoming several critical browser limitations:

| Constraint on iOS 9.3.5 | Implemented Solution |
| :--- | :--- |
| **No ES6+ JavaScript Support** (`let`, `const`, arrow functions, `fetch`) | Written strictly in pure **ES5 JavaScript** (`var`, `function`, `XMLHttpRequest`) for zero syntax errors. |
| **No CSS Grid Support** (`display: grid`) | Built the 7-column monthly calendar using `-webkit-flex` and `flex-wrap: wrap` with percentage widths. |
| **Strict Standalone Web App Memory & Storage Limits** | Used `localStorage` for persistent settings/events and sequential `FileReader` loading with hardware acceleration (`translateZ(0)`) for photo slideshows. |
| **Broken Native `<input type="time">` in Web Apps** | Replaced native time inputs with a custom dark-mode `<select>` dropdown modal. |
| **SSL Certificate Errors on External Sites** | Hosted via **GitHub Pages (`HTTPS`)**, which maintains modern TLS compatibility with legacy Safari. |

---

## 💻 Local PC Web Server & Transfer Workflow (Ubuntu / Linux)

During development and local file transfers between an Ubuntu PC and the legacy iPad over the same Wi-Fi network, Python's built-in HTTP server was used to bypass modern HTTPS/SSL restrictions on local transfers:

1. **Navigate to the project directory and start the local HTTP server:**
   ```bash
   cd ~/Desktop/ipad
   python3 -m http.server 8000
   ```
2. **Temporarily allow port `8000` through the Ubuntu firewall (UFW):**
   ```bash
   sudo ufw allow 8000
   ```
3. **Check the host PC's local IP address:**
   ```bash
   hostname -I
   ```
4. **Access from iPad Safari:**
   Open `http://<PC_LOCAL_IP>:8000` in iPad Safari to test builds or transfer files.
5. **Shut down the server and close the firewall port after use:**
   * Press `Ctrl + C` in the terminal to stop the Python server.
   * Re-enable firewall protection:
     ```bash
     sudo ufw deny 8000
     ```

---

## 📱 iPad Installation Guide (Full-Screen Mode)

1. Open Safari on the iPad and navigate to:
   `https://github.io`
2. Tap the **Share** icon (square with an upward arrow) and select **Add to Home Screen**.
3. Launch the app from the Home Screen icon for a borderless, full-screen experience.
4. *(Recommended)* Go to **Settings > Display & Brightness > Auto-Lock** and set it to **Never** when docked on a stand.
5. *(Audio Tip)* Tap `BRIEFING` once after launching to unlock iOS Safari's audio playback policy for scheduled morning alarms.
