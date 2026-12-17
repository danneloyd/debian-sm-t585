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

🟢 **27** Working &nbsp; · &nbsp; 🟡 **11** Partial &nbsp; · &nbsp; 🔴 **5** Unavailable &nbsp; · &nbsp; ⚪ **1** Untested

Expand a section for test results. *Italics show what we plan to work on next.*

<details>
<summary><strong>System and storage</strong> — Boot, CPU, RAM, eMMC, microSD and USB</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **Boot · U-Boot** | 🟢 Working | Boots Debian directly from eMMC. No SD card or PC needed after installation. *Document a reproducible build and test more tablets.* |
| **CPU · Exynos 7870** | 🟢 Working | Eight Cortex-A53 cores with dynamic clock scaling up to 1,586 MHz. |
| **RAM · 2 GB** | 🟢 Working | GNOME runs with 1 GiB of zstd-compressed zram swap configured. Heavy browser tabs still compete for RAM. *Monitor memory pressure.* |
| **Internal eMMC · 16 GB** | 🟢 Working | The installer expands the ext4 root to fill USERDATA, about 10.85 GiB before filesystem overhead. Other Samsung partitions remain separate. |
| **microSD · MMC2** | 🟢 Working | Insertion, mounting and safe eject tested in Files and Disks. Remove and reinsert after eject. |
| **USB OTG · DWC3** | 🟢 Working | A USB flash drive mounted and ejected through an OTG adapter. Other USB device classes remain untested. |
| **USB to PC** | 🟢 Working | Serial login in Debian and ADB in TWRP. The serial connection requires a Debian login. MTP file transfer is unverified. |
| **Recovery · TWRP** | 🟢 Working | Recovery remains accessible independently of Debian. No automatic rollback. |

</details>

<details>
<summary><strong>Display and input</strong> — LCD, brightness, graphics, touch and buttons</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **LCD · BOE HX8279D** | 🟢 Working | Native 1920 × 1200 landscape and 1200 × 1920 portrait through Exynos DECON and MIPI DSI. |
| **Backlight** | 🟢 Working | The GNOME brightness slider controls the panel. Automatic brightness is listed under Sensors. |
| **GPU · Mali-T830** | 🟢 Working | Panfrost drives the GNOME Wayland desktop. Chromium worked in normal browsing. Video decoding uses a separate hardware block. *Track rendering regressions.* |
| **Touchscreen · ST STMFTS** | 🟢 Working | Touch coordinates follow screen rotation. GNOME’s simulated secondary click is enabled by default. |
| **Home and volume keys** | 🟢 Working | Home opens Overview or wakes a blank screen. Volume keys adjust audio. |
| **Capacitive keys** | 🟢 Working | Left toggles the GNOME keyboard through the bundled extension. Right sends Back in apps that handle it. *Recheck the extension after GNOME upgrades.* |
| **On-screen keyboard** | 🟢 Working | Available during account setup, login and desktop use. |

</details>

<details>
<summary><strong>Connectivity</strong> — Wi-Fi, Bluetooth, LTE and GPS</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **Wi-Fi · Qualcomm QCA9377** | 🟢 Working | The ath10k SDIO driver and NetworkManager provide Wi-Fi through GNOME Settings. Reconnection tested. |
| **Bluetooth · QCA9377** | 🟢 Working | BlueZ uses the tablet’s factory address from EFS. A Logitech M650 L mouse reconnected after reboot. *Test long sessions and reconnection after suspend.* |
| **Bluetooth audio** | 🟢 Working | Sony WH-CH520 headphone playback verified. Call audio and headset microphone remain untested. |
| **LTE / SIM** | 🔴 Unavailable | The LTE model runs Debian, but the image has no working cellular modem integration. No mobile data, calls or SMS. *Longer term, bring up the modem and test SIM detection and mobile data first.* |
| **GPS / GNSS** | 🔴 Unavailable | No working receiver integration for satellite positioning in this image. *Longer term, bring up the receiver and verify a satellite fix in Linux.* |

</details>

<details>
<summary><strong>Audio</strong> — Speakers, headphones and microphones</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **Internal speakers · Realtek RT5659 audio path** | 🟢 Working | Playback tested with sound samples and browser video. |
| **3.5 mm headphone output** | 🟢 Working | Plugging in headphones switches output automatically. Unplugging restores speakers. |
| **Built-in microphone** | 🟢 Working | Input level responded to sound. Also used with wired headphones connected. |
| **Wired headset microphone** | 🔴 Unavailable | The tested four-contact headset was detected as headphones. Its microphone was not selected. *Investigate jack detection with another headset.* |

</details>

<details>
<summary><strong>Cameras and video</strong> — Both cameras, autofocus, MFC and flash</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **Rear camera · Samsung S5K4H5YC** | 🟡 Partial | GNOME Camera preview works. Mirroring and portrait orientation corrected. YUYV output at 640 × 480 and 800 × 600. *Check saved photos in all four orientations.* |
| **Front camera · Hynix SR259** | 🟡 Partial | Preview rotates with the display. Same two YUYV sizes. Side bars in portrait preserve the frame. *Check saved photos and video calls.* |
| **Rear autofocus · DW9807** | 🟡 Partial | Manual lens movement changed measured sharpness. The driver accepts lens positions, but no automatic focus loop selects one. *Investigate contrast-based autofocus.* |
| **Browser camera access** | 🟡 Partial | Chromium displayed a preview, but switching cameras produced intermittent errors. *Retest both cameras with WebRTC.* |
| **H.264 decoding · Samsung MFC v10** | 🟢 Working | GStreamer decoded 60 of 60 frames at 720p through the hardware decoder with zero drops. *Test longer clips and other formats.* |
| **Chromium video playback** | 🟡 Partial | H.264 played in software. The MFC block stayed idle during the browser test. *Evaluate browser support for the available decoder interface.* |
| **Hardware video encoding** | ⚪ Untested | The MFC encoder device is present. End-to-end recording with hardware encoding has not been verified. *Verify separately from decoding.* |
| **Flashlight · SM5703** | 🔴 Unavailable | A prototype worked on battery with a 60-second timeout. The flash shares power management with charging and OTG. Disabled in Beta 1. *Test safe operation with USB and charging before enabling the flashlight.* |

</details>

<details>
<summary><strong>Sensors and feedback</strong> — Rotation, ambient light, cover and vibration</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **Accelerometer · ST LIS2HH12** | 🟢 Working | GNOME rotates the desktop using the corrected sensor axes. A tablet-mode service keeps rotation available. *Watch for the rotation toggle disappearing during long sessions.* |
| **Ambient light · Capella CM3323** | 🟡 Partial | Responds to light, but brightness changes were inconsistent. Automatic brightness defaults to off. *Tune the response before enabling it by default.* |
| **Magnetic cover · Hall sensor** | 🟡 Partial | The driver reports cover events. GNOME has no configured cover action in this image. *Explore native lid actions in GNOME.* |
| **Vibration motor** | 🟡 Partial | A test pulse worked through the regulator driver. GNOME notifications do not trigger vibration. *Explore native desktop feedback support.* |

</details>

<details>
<summary><strong>Power and sleep</strong> — Charging, screen wake and suspend</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **Battery gauge · SM5703** | 🟢 Working | GNOME shows battery percentage and charging status. The board specifies 7,300 mAh design capacity. Actual capacity depends on battery condition. |
| **Wall charging · SM5703** | 🟢 Working | Stable charging observed with a 5 V / 2 A adapter while awake or screen-locked. *Repeat over longer charging sessions.* |
| **Charging from a PC** | 🟡 Partial | A USB port may supply less power than the running tablet consumes. Battery level can fall under load. *Measure across different ports and loads.* |
| **Power button** | 🟢 Working | On battery it requests light sleep. On external power it locks and blanks the screen so charging can continue. |
| **Screen wake** | 🟡 Partial | Home and Power wake the blank display. Touch wake is unreliable. Automatic idle blanking is disabled. *Investigate touch wake.* |
| **Light sleep · s2idle** | 🟡 Partial | Short suspend and resume worked. Charging pauses during real suspend. Overnight battery drain is unknown. *Measure overnight drain and repeat wake tests.* |
| **Deep sleep** | 🔴 Unavailable | This kernel exposes only s2idle. *Explore platform suspend once light sleep is reliable.* |
| **Restart and shutdown** | 🟢 Working | Both tested from GNOME. |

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
```

If `python` is not found, replace it with `py -3` on Windows or `python3` on Linux.

**Keep USB connected** after **64 /64**. Verification can take several minutes. Wait for **Installed and verified**, then tap **Reboot → System** in TWRP. Follow the GNOME setup wizard to create your account.

If installation fails, stay in TWRP and save the error message. See [troubleshooting](https://github.com/danneloyd/debian-sm-t585#troubleshooting).

### Troubleshooting

<details>
<summary><strong>Python, ADB and installation errors</strong></summary>

- **Python not found** — Try `py -3` on Windows or `python3` on Linux in place of `python`.
- **ADB not found** — On Windows, check that `adb.exe` and its DLLs are next to `install.py`. On Linux, check your PATH and reopen the terminal.
- **Tablet not detected** — In Windows PowerShell, run `.\adb.exe devices` from the installer folder. On Linux, run `adb devices`. Look for a single device in `recovery` state. Check TWRP, the cable and USB drivers.
- **Installation stopped** — Stay in TWRP and save the error message. Check the connection and verify the download. Never bypass a model or partition check.

</details>

<details>
<summary><strong>Verify the download before installing</strong></summary>

Compare the ZIP with the [published SHA-256](SM-T585-Debian13-GNOME-Beta1.zip.sha256). On Linux, save the checksum file alongside the ZIP first.

**Windows PowerShell**

```powershell
Get-FileHash .\SM-T585-Debian13-GNOME-Beta1.zip -Algorithm SHA256
```

**Linux**

```sh
sha256sum -c SM-T585-Debian13-GNOME-Beta1.zip.sha256
```

To check the extracted files without connecting the tablet, run `python install.py --check`. Expect **Image verified**. The installation command already performs this check.

</details>

### Using Debian

<details>
<summary><strong>First boot, buttons and charging</strong></summary>

| Control | Action |
|---|---|
| Home | Show Overview or wake a blank screen |
| Left capacitive key | Show or hide the on-screen keyboard |
| Right capacitive key | Back in supported apps |
| Power on battery | Enter light sleep |
| Power while plugged in | Lock and blank the screen while charging continues |

**Charging tip** · Press Power while plugged in to turn off the screen and keep charging. Choosing **Suspend** pauses charging.

</details>

<details>
<summary><strong>Updates and kernel compatibility</strong></summary>

Use Debian updates for apps. Keep the supplied kernel and boot files together. Replacing only the kernel can prevent the tablet from starting. See the [build notes](SOURCES.md) and [package list](packages.tsv).

</details>

## Credits and sources

| Project | Role in this port |
|---|---|
| [Debian 13 (Trixie)](https://www.debian.org/releases/trixie/) and [GNOME](https://www.gnome.org/) | ARM64 userspace, Wayland desktop, GDM, Initial Setup and applications. Exact versions are in [packages.tsv](packages.tsv). |
| [Alessandro Fontana's linux-exynos7870](https://github.com/alessandro-fontana/linux-exynos7870/tree/405038d55f42f9389d614bd2060851ac3561141e) | Linux 7.3.8 base and Galaxy Tab A hardware support. Commit `405038d55f42f9389d614bd2060851ac3561141e`. |
| [Exynos7870 mainline U-Boot](https://gitlab.com/exynos7870-mainline/u-boot/-/tree/7995bf8dea2d5b3eb7fcb836636f4773924ec35d) | Bootloader base. Commit `7995bf8dea2d5b3eb7fcb836636f4773924ec35d`. |
| [Ezmanw / Mobian-T580](https://github.com/Ezmanw/Mobian-T580/tree/370d2ca1aeaef0e44145ff7a304579df50b7e799) | Reference for the Wi-Fi model, board bring-up and boot flow. Its partition instructions do not apply to this port. |
| [followmsi / Samsung Exynos7870 kernel](https://github.com/followmsi/android_kernel_samsung_exynos7870/tree/cf2c45365dd90d5c535b235a188856685027e1f8/arch/arm64/boot/dts) | Samsung downstream board references, including European LTE hardware. |
| [Debian firmware-atheros](https://packages.debian.org/trixie/firmware-atheros) and [wireless-regdb](https://packages.debian.org/trixie/wireless-regdb) | QCA9377 Wi-Fi, Bluetooth firmware and wireless regulatory data. See [firmware notices](port/firmware-atheros.copyright). |

Thanks to everyone who made this independent port possible.

[Build notes and source archives](SOURCES.md)

[Debian Open Use Logo](https://www.debian.org/logos/) © 1999 Software in the Public Interest, Inc. · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
