![Debian 13 with Linux 7.3.8 and GNOME 48 on the Samsung Galaxy Tab A 10.1 SM-T585, ARM64 Beta 1](banner.svg)

<p align="center">
  <a href="https://github.com/danneloyd/debian-sm-t585/releases/tag/beta-1"><strong>Download Beta 1</strong></a> &nbsp; · &nbsp;
  <a href="#hardware-status">Hardware</a> &nbsp; · &nbsp;
  <a href="#installation">Installation</a> &nbsp; · &nbsp;
  <a href="#credits-and-sources">Credits</a>
</p>

Run **Debian 13 with GNOME** directly on the Samsung Galaxy Tab A 10.1 (2016).

**Beta 1** · Tested on the **SM-T585 rev06, 16 GB**.

<details>
<summary><strong>Test device and software versions</strong></summary>

<table>
<tr>
<td valign="top" width="60%">
<strong>Model</strong><br>Samsung Galaxy Tab A 10.1 (2016) LTE, SM-T585, <code>gtaxllte</code>, board revision 06<br><br>
<strong>Processor and graphics</strong><br>Exynos 7870 · 8 × Cortex-A53 · Mali-T830<br><br>
<strong>Memory and storage</strong><br>2 GB RAM · 16 GB eMMC · stock partition layout<br><br>
<strong>Display</strong><br>10.1-inch touchscreen · 1920 × 1200<br><br>
<strong>Software</strong><br>Debian 13 Trixie · Linux 7.3.8 custom build · GNOME Shell 48.7 · GDM
</td>
<td align="center" valign="middle" width="40%">
<a href="assets/sm-t585-gnome.jpg"><img src="assets/sm-t585-gnome.jpg" width="300" alt="GNOME System Details on the SM-T585 test tablet running Debian 13"></a>
</td>
</tr>
</table>

Results include development tests and the clean Beta 1 install on one tablet. Hardware names follow the [device tree](port/board.dts).

</details>

## Hardware status

![44 features — 27 working, 11 partial, 5 unavailable, 1 untested](hardware-status.svg)

🟢 **27 Working** — works fully  
🟡 **11 Partial** — drivers exist, but needs fixes or tuning  
🔴 **5 Unavailable** — no driver, or temporarily disabled due to unresolved issues  
⚪ **1 Untested** — present, not yet verified

<details>
<summary><strong>Show all hardware status (44 features)</strong></summary>

| Feature | Status |
|---|---|
| Boot (U-Boot) | 🟢 Working |
| CPU | 🟢 Working |
| RAM | 🟢 Working |
| Internal eMMC | 🟢 Working |
| microSD | 🟢 Working |
| USB OTG | 🟢 Working |
| USB to PC | 🟢 Working |
| Recovery (TWRP) | 🟢 Working |
| LCD | 🟢 Working |
| Backlight | 🟢 Working |
| GPU | 🟢 Working |
| Touchscreen | 🟢 Working |
| Home and volume keys | 🟢 Working |
| Capacitive keys | 🟢 Working |
| On-screen keyboard | 🟢 Working |
| Wi-Fi | 🟢 Working |
| Bluetooth | 🟢 Working |
| Bluetooth audio | 🟢 Working |
| LTE / SIM | 🔴 Unavailable |
| GPS / GNSS | 🔴 Unavailable |
| Speakers | 🟢 Working |
| 3.5 mm headphone jack | 🟢 Working |
| Built-in microphone | 🟢 Working |
| Wired headset microphone | 🔴 Unavailable |
| Rear camera | 🟡 Partial |
| Front camera | 🟡 Partial |
| Rear autofocus | 🟡 Partial |
| Browser camera access | 🟡 Partial |
| H.264 decoding | 🟢 Working |
| Chromium video playback | 🟡 Partial |
| Hardware video encoding | ⚪ Untested |
| Flashlight | 🔴 Unavailable |
| Accelerometer | 🟢 Working |
| Ambient light sensor | 🟡 Partial |
| Magnetic cover sensor | 🟡 Partial |
| Vibration | 🟡 Partial |
| Battery gauge | 🟢 Working |
| Wall charging | 🟢 Working |
| Charging from PC | 🟡 Partial |
| Power button | 🟢 Working |
| Screen wake | 🟡 Partial |
| Light sleep (s2idle) | 🟡 Partial |
| Deep sleep | 🔴 Unavailable |
| Restart and shutdown | 🟢 Working |

</details>

## Installation

**Supported tablet** · Samsung Galaxy Tab A 10.1 LTE (2016), **SM-T585 rev06**, original 16 GB layout. Check the revision yourself. The installer cannot detect it.

> [!WARNING]
> Installing Debian replaces your current system and **erases all internal user data**. Back up your files to another device and make sure you can restore your previous system. There is no automatic rollback.

1. **Prepare the tablet.** Charge it to at least 50%. You need an unlocked bootloader and working TWRP recovery.
2. **Prepare the PC.** Install [Python 3](https://www.python.org/downloads/). Download [the Beta 1 ZIP](https://github.com/danneloyd/debian-sm-t585/releases/download/beta-1/SM-T585-Debian13-GNOME-Beta1.zip) and extract it on your PC. **Do not flash the ZIP in TWRP.**
3. **Set up ADB.** Download and extract [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools). On Windows, copy the files inside `platform-tools` into the folder containing `install.py` so that `adb.exe` is next to it. On Linux, make sure `adb` is on your PATH.
4. **Connect the tablet.** Boot into TWRP and stay on its main screen. Connect the tablet to your PC with a USB data cable. Disconnect other Android devices.
5. **Start the installer.** On the PC, open a terminal in the folder containing `install.py`. On Windows 11, right-click an empty area in that folder and choose **Open in Terminal**. Run the command below only when ready to erase. After the checks, installation starts **without another prompt**.

```sh
python install.py --erase-userdata
