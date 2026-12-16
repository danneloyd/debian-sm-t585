# Debian 13 on the Galaxy Tab A 10.1 LTE

**Samsung SM-T585 · rev06 · Beta 1**  
Native ARM64 Linux with GNOME 48 on Wayland. Debian boots from internal storage through U-Boot. You can set up your own account, connect to Wi-Fi and use the tablet without a physical keyboard.

[**Download Beta 1**](https://github.com/danneloyd/debian-sm-t585/releases/tag/beta-1) · [Hardware](#hardware-status) · [Install](#installation) · [Roadmap](#roadmap) · [Sources](SOURCES.md)

> [!WARNING]
> Installation replaces **BOOT** and **erases USERDATA**, including internal shared storage. This is a single-boot installation. Back up your files and prepare a recovery plan first. **Do not flash the ZIP in TWRP.**

## Tested device

| | Test unit |
|---|---|
| Model | Samsung Galaxy Tab A 10.1 (2016) LTE, SM-T585, `gtaxllte`, board revision 06 |
| Processor and graphics | Exynos 7870 · 8 × Cortex-A53 · Mali-T830 |
| Memory and storage | 2 GB RAM · 16 GB eMMC · stock partition layout |
| Display | 10.1-inch touchscreen · 1920 × 1200 |
| Software | Debian 13 Trixie · Linux 7.3.8 custom build · GNOME Shell 48.7 · GDM |

One physical tablet was tested. **SM-T580, other revisions and modified partition layouts are untested.** The installer checks the model and partition layout but cannot establish board revision. Do not bypass these checks.

## Hardware status

Results combine tests during development with a clean Beta 1 installation. The clean install reached GNOME Initial Setup and the desktop. Individual peripheral tests were not all repeated after the wipe.

| Component | Status | What to expect |
|---|---|---|
| Boot and storage | ✅ Working | Internal eMMC root, restart and power off. TWRP remains separate. |
| CPU and graphics | ✅ Working | Eight cores, dynamic CPU frequency up to 1.586 GHz, Panfrost graphics on Wayland. |
| Display and touch | ✅ Working | Brightness slider, multitouch and automatic rotation. |
| Wi-Fi and Bluetooth | ✅ Working | GNOME settings, reconnection, Logitech M650 L mouse and Sony WH-CH520 headphones tested. |
| Speakers and headphones | ✅ Working | Automatic output switching through the 3.5 mm jack. |
| Removable storage | ✅ Working | USB OTG flash drive and microSD. Eject tested in Files and Disks. Reinsert an ejected card to mount it again. |
| Buttons and keyboard | ✅ Working | Volume, power, Overview, Back and the GNOME on-screen keyboard. |
| Audio input | 🟡 Partial | Built-in microphone works. Wired headsets use the tablet microphone. |
| Cameras | 🟡 Partial | Both work in GNOME Camera and follow display rotation. YUYV at 640×480 and 800×600. Portrait view has side bars. Rear lens movement verified manually. No autofocus. Browser camera switching needs more testing. |
| Media decoding | 🟡 Partial | Samsung MFC decoded 60/60 H.264 frames at 720p through GStreamer. Chromium used software decoding in our test. Other codecs are unverified. |
| Battery and charging | 🟡 Partial | Battery percentage and wall charging work. A PC USB port may supply less power than the running tablet consumes. Charging pauses during suspend. |
| Sleep | 🟡 Partial | Light sleep (s2idle) and wake tested. No deep sleep. Standby drain has not been measured. |
| Sensors | 🟡 Partial | Accelerometer works. Ambient light readings are available, but automatic brightness is off by default. |
| Lid and vibration | 🟡 Partial | Sensor events and motor tested during development. No GNOME cover actions or haptic feedback configured. |
| Cellular, GNSS and flash | ⚪ Unavailable | No LTE, calls, GPS or flashlight in Beta 1. The LTE designation identifies the tablet model. |

## Installation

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

- [x] Boot from internal storage and complete first-run account creation.
- [x] Integrate rotation, tablet buttons, removable storage and audio switching into GNOME.
- [x] Enable both cameras and verify hardware H.264 decoding outside Chromium.
- [ ] Measure overnight standby drain and check charging across longer sessions.
- [ ] Investigate rear autofocus and improve camera support in browser apps.
- [ ] Evaluate hardware decoding in Chromium and wired headset microphone detection.
- [ ] Document a reproducible build and collect results from more devices.

These are investigation priorities, with no release dates. LTE and GPS are outside the current scope.

## Maintenance and credits

Use Debian updates for regular applications. Keep the matching BOOT, `/boot/gmem.efi` and `/boot/tab1.dtb` together. U-Boot verifies both hashes. Installing a different kernel package alone can leave this tablet unable to boot.

See [sources, credits and build notes](SOURCES.md) for the Exynos Linux and U-Boot projects, Mobian-T580, Samsung board references and local changes. This is an independent experimental port.
