![Debian 13 with GNOME 48 on the Samsung Galaxy Tab A 10.1 SM-T585, ARM64 Beta 1](banner.svg)

<p align="center">
  <a href="https://github.com/danneloyd/debian-sm-t585/releases/tag/beta-1"><strong>Download Beta 1</strong></a> &nbsp; · &nbsp;
  <a href="#hardware-status">Hardware</a> &nbsp; · &nbsp;
  <a href="#installation">Installation</a> &nbsp; · &nbsp;
  <a href="#roadmap">Roadmap</a> &nbsp; · &nbsp;
  <a href="#credits-and-sources">Credits</a>
</p>

## Debian on the Galaxy Tab A

This project brings native Debian to the **Samsung Galaxy Tab A 10.1 LTE (2016)**. The goal is to support the whole tablet, from everyday touch controls to the cellular modem and GPS, through the standard GNOME desktop.

Beta 1 boots from internal storage. Create your account on the touchscreen, connect to Wi-Fi, pair a Bluetooth mouse or headphones and install apps through GNOME Software.

> [!NOTE]
> **Tested on one SM-T585 rev06 with 16 GB of storage.** LTE and GPS are planned for later. For now, use Wi-Fi for internet access. Installation erases internal user data. Read the [installation guide](#installation) before you start.

<details>
<summary><strong>Test device and software versions</strong></summary>

| | Test unit |
|---|---|
| Model | Samsung Galaxy Tab A 10.1 (2016) LTE, SM-T585, `gtaxllte`, board revision 06 |
| Processor and graphics | Exynos 7870 · 8 × Cortex-A53 · Mali-T830 |
| Memory and storage | 2 GB RAM · 16 GB eMMC · stock partition layout |
| Display | 10.1-inch touchscreen · 1920 × 1200 |
| Software | Debian 13 Trixie · Linux 7.3.8 custom build · GNOME Shell 48.7 · GDM |

</details>

## Hardware status

| At a glance | Beta 1 |
|---|---|
| 🟢 Working | Touch, graphics, rotation, Wi-Fi, Bluetooth, speakers, headphones, built-in microphone, eMMC, microSD and USB OTG |
| 🟡 Partial | Camera features, automatic brightness, video acceleration, screen wake and sleep |
| 🔴 Unavailable | LTE, GPS, rear autofocus in apps, wired headset microphone, flashlight and deep sleep |

**Expand a section** for component models, test results and plans. Gray means untested. The tables combine development tests and the clean Beta 1 install. Chip names come from the [device tree](port/board.dts).

<details>
<summary><strong>System and storage</strong> — Boot, CPU, RAM, eMMC, microSD and USB</summary>

| Component | Beta 1 | Test results and plans |
|---|---|---|
| **Boot · U-Boot** | 🟢 Working | Boots Debian directly from eMMC. No SD card or PC needed after installation. *Document the build process.* |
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
| **Bluetooth · QCA9377** | 🟢 Working | BlueZ uses the tablet’s factory address from EFS. A Logitech M650 L mouse reconnected after reboot. *Monitor reconnection after suspend.* |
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
| **Flashlight · SM5703** | 🔴 Unavailable | A prototype worked on battery with a 60-second timeout. The flash shares power management with charging and OTG. Disabled in Beta 1. *Deferred until USB and charging behavior can be validated.* |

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

> [!WARNING]
> This is a single-boot installation. It replaces **BOOT** and erases **USERDATA**, including internal shared files. The SM-T580, other board revisions and modified partition layouts are untested. The installer cannot verify board revision. **Do not flash the ZIP in TWRP.**

### 1. Prepare

- Confirm **SM-T585 rev06** with the original 16 GB layout, an unlocked bootloader and working TWRP. If uncertain, stop here.
- Have a known-good way to restore your previous system. Save your data and backups **off the tablet**. There is no automatic rollback.
- Charge to at least 50%. Use a reliable USB data cable and a PC with [Python 3](https://www.python.org/downloads/) and [Android SDK Platform Tools](https://developer.android.com/tools/releases/platform-tools). Put `adb` on your PATH.
- Download **SM-T585-Debian13-GNOME-Beta1.zip** and its matching `.sha256` from [Releases](https://github.com/danneloyd/debian-sm-t585/releases/tag/beta-1). The source archives do not contain the installer payload.

### 2. Verify on the PC

In the download directory, compare the result with the [published SHA-256](SM-T585-Debian13-GNOME-Beta1.zip.sha256).

**Windows PowerShell**

```powershell
Get-FileHash .\SM-T585-Debian13-GNOME-Beta1.zip -Algorithm SHA256
```

**Linux**

```sh
sha256sum -c SM-T585-Debian13-GNOME-Beta1.zip.sha256
```

Extract the entire ZIP. Open a terminal in the folder containing `install.py` and all 64 compressed parts. Use `python3` or `py -3` if required by your PC.

```sh
python install.py --check
```

Expect **Image verified**. This checks the files offline. Device checks happen during installation.

### 3. Install from the PC

Boot into TWRP, connect USB and close file transfers. Leave only this tablet connected. Run the following on the PC.

```sh
adb devices
```

Continue only if one device appears in **recovery** state. The installer reads the factory Bluetooth address from EFS mounted read-only. It leaves recovery and microSD untouched.

> [!CAUTION]
> The next command authorizes erasing USERDATA and replacing BOOT. There is no further confirmation prompt.

```sh
python install.py --erase-userdata
```

Keep USB connected after **64 /64**. The installer reads back 4 GiB, verifies the filesystem, expands it to fit USERDATA and writes BOOT last. Wait for **Installed and verified**, then select **Reboot → System** in TWRP.

If an error occurs, stay in TWRP. Save the error, check the cable and verify the archive. Do not force a reboot into a partially written image or substitute another device's partition numbers.

### 4. First boot

Create a user and password in GNOME Initial Setup. Choose English if desired, check keyboard layouts, reconnect Wi-Fi and pair Bluetooth accessories. GNOME Software needs internet access to populate its catalog. Included apps cover Files, Settings, Console, Disks, Software, Camera and Chromium. See the [package manifest](packages.tsv).

| Control | Action |
|---|---|
| Home | Show Overview or wake a blank screen |
| Left capacitive key | Show or hide the on-screen keyboard |
| Right capacitive key | Back in supported apps |
| Power on battery | Enter light sleep |
| Power while plugged in | Lock and blank the screen while charging continues |

Simulated Secondary Click is enabled in Accessibility. Automatic idle blanking is disabled. To keep charging, use Power while connected to a suitable 5 V / 2 A adapter. Choosing **Suspend** explicitly pauses charging.

## Roadmap

The long-term goal is full hardware support. Priorities reflect what most affects daily use. There are no fixed release dates.

| Stage | Focus |
|---|---|
| **Delivered in Beta 1** | Internal boot, first-run setup, a touch-friendly GNOME desktop, wireless networking, audio, cameras and removable storage. |
| **Next** | Measure standby drain, improve charging and wake behavior, and check long sessions for rotation or Bluetooth issues. |
| **After that** | Improve autofocus, browser video and headset input. Document a repeatable build and test more tablets. |
| **Longer term** | Bring up **LTE and GPS**, starting with SIM detection, mobile data and satellite positioning. Explore deep sleep, safe flashlight operation, cover actions and vibration feedback. |

## Maintenance

Use Debian updates for regular applications. Keep the matching BOOT, `/boot/gmem.efi` and `/boot/tab1.dtb` together. U-Boot verifies both hashes. Installing a different kernel package alone can leave this tablet unable to boot.

## Credits and sources

| Project | Role in this port |
|---|---|
| [Debian 13 (Trixie)](https://www.debian.org/releases/trixie/) and [GNOME](https://www.gnome.org/) | ARM64 userspace, Wayland desktop, GDM, Initial Setup and applications. Exact versions are in [packages.tsv](packages.tsv). |
| [Alessandro Fontana's linux-exynos7870](https://github.com/alessandro-fontana/linux-exynos7870/tree/405038d55f42f9389d614bd2060851ac3561141e) | Linux 7.3.8 base and Galaxy Tab A hardware support. Commit `405038d55f42f9389d614bd2060851ac3561141e`. |
| [Exynos7870 mainline U-Boot](https://gitlab.com/exynos7870-mainline/u-boot/-/tree/7995bf8dea2d5b3eb7fcb836636f4773924ec35d) | Bootloader base. Commit `7995bf8dea2d5b3eb7fcb836636f4773924ec35d`. |
| [Ezmanw / Mobian-T580](https://github.com/Ezmanw/Mobian-T580/tree/370d2ca1aeaef0e44145ff7a304579df50b7e799) | Reference for the Wi-Fi model, board bring-up and boot flow. Its partition instructions do not apply to this port. |
| [followmsi / Samsung Exynos7870 kernel](https://github.com/followmsi/android_kernel_samsung_exynos7870/tree/cf2c45365dd90d5c535b235a188856685027e1f8/arch/arm64/boot/dts) | Samsung downstream board references, including European LTE hardware. |
| [Debian firmware-atheros](https://packages.debian.org/trixie/firmware-atheros) and [wireless-regdb](https://packages.debian.org/trixie/wireless-regdb) | QCA9377 Wi-Fi, Bluetooth firmware and wireless regulatory data. See [firmware notices](port/firmware-atheros.copyright). |

Thank you to the Exynos7870, Galaxy Tab A, Debian, GNOME and Linux graphics contributors. The SM-T585 port and test results are specific to this project.

This is an independent community port. See the [build notes](SOURCES.md) for the modified kernel and bootloader archives, board configuration, tablet services and firmware notices.
