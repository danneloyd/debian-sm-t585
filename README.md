# Debian 13 on the Galaxy Tab A 10.1 LTE

**Samsung SM-T585 · rev06 · Beta 1**  
Native ARM64 Linux with GNOME 48 on Wayland. Debian boots from internal storage through U-Boot. You can set up your own account, connect to Wi-Fi and use the tablet without a physical keyboard.

[**Download Beta 1**](https://github.com/danneloyd/debian-sm-t585/releases/tag/beta-1) · [Hardware](#hardware-status) · [Install](#installation) · [Roadmap](#roadmap) · [Credits](#credits-and-sources) · [Build notes](SOURCES.md)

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

[System](#system-and-storage) · [Display](#display-and-input) · [Wireless](#connectivity) · [Audio](#audio) · [Cameras](#cameras-and-video) · [Sensors](#sensors-and-feedback) · [Power](#power-and-sleep)

**✅ Working** means the listed use was tested. **🟡 Partial** means a limitation affects everyday use. **❌ Unavailable** means the feature cannot be used in Beta 1. **⚪ Untested** means we lack a reliable result.

These results cover one tablet across development and a clean Beta 1 install. The clean install reached GNOME Initial Setup and the desktop. Some peripheral tests predate the final wipe. Chip names follow the [shipped device tree](port/board.dts). Plans describe priorities, with no release dates.

### System and storage

| Component | Beta 1 | Tested behavior and limits | Next step |
|---|---|---|---|
| Boot · U-Boot | ✅ Working | Boots Debian directly from eMMC. No SD card or PC needed after installation. | Document the build process. |
| CPU · Exynos 7870 | ✅ Working | Eight Cortex-A53 cores with dynamic clock scaling up to 1,586 MHz. | Keep the tested limit. |
| RAM · 2 GB | ✅ Working | GNOME runs with 1 GiB of zstd-compressed zram swap configured. Heavy browser tabs still compete for RAM. | Monitor memory pressure. |
| Internal eMMC · 16 GB | ✅ Working | The installer expands the ext4 root to fill USERDATA, about 10.85 GiB before filesystem overhead. Other Samsung partitions remain separate. | Keep the stock layout. |
| microSD · MMC2 | ✅ Working | Insertion, mounting and safe eject tested in Files and Disks. Remove and reinsert after eject. | No change planned. |
| USB OTG · DWC3 | ✅ Working | A USB flash drive mounted and ejected through an OTG adapter. | Other USB device classes remain untested. |
| USB to PC | ✅ Working | Serial login in Debian and ADB in TWRP. The serial connection requires a Debian login. | No MTP file transfer promised. |
| Recovery · TWRP | ✅ Working | Recovery remains accessible independently of Debian. No automatic rollback. | Keep recovery separate. |

### Display and input

| Component | Beta 1 | Tested behavior and limits | Next step |
|---|---|---|---|
| LCD · BOE HX8279D | ✅ Working | Native 1920 × 1200 landscape and 1200 × 1920 portrait through Exynos DECON and MIPI DSI. | No change planned. |
| Backlight | ✅ Working | The GNOME brightness slider controls the panel. Automatic brightness is listed under Sensors. | Keep manual control available. |
| GPU · Mali-T830 | ✅ Working | Panfrost drives the GNOME Wayland desktop. Chromium worked in normal browsing. Video decoding uses a separate hardware block. | Track rendering regressions. |
| Touchscreen · ST STMFTS | ✅ Working | Touch coordinates follow screen rotation. GNOME’s simulated secondary click is enabled by default. | No change planned. |
| Home and volume keys | ✅ Working | Home opens Overview or wakes a blank screen. Volume keys adjust audio. | No change planned. |
| Capacitive keys | ✅ Working | Left toggles the GNOME keyboard through the bundled extension. Right sends Back in apps that handle it. | Recheck the extension after GNOME upgrades. |
| On-screen keyboard | ✅ Working | Available during account setup, login and desktop use. | Keep the native GNOME keyboard. |

### Connectivity

| Component | Beta 1 | Tested behavior and limits | Next step |
|---|---|---|---|
| Wi-Fi · Qualcomm QCA9377 | ✅ Working | The ath10k SDIO driver and NetworkManager provide Wi-Fi through GNOME Settings. Reconnection tested. | No change planned. |
| Bluetooth · QCA9377 | ✅ Working | BlueZ uses the tablet’s factory address from EFS. A Logitech M650 L mouse reconnected after reboot. | Monitor reconnection after suspend. |
| Bluetooth audio | ✅ Working | Sony WH-CH520 headphone playback verified. | Call audio and headset microphone remain untested. |
| LTE / SIM | ❌ Unavailable | The LTE model runs Debian, but the image has no working cellular modem integration. No mobile data, calls or SMS. | Outside current scope. |
| GPS / GNSS | ❌ Unavailable | No working receiver integration for satellite positioning in this image. | Outside current scope. |

### Audio

| Component | Beta 1 | Tested behavior and limits | Next step |
|---|---|---|---|
| Internal speakers · Realtek RT5659 audio path | ✅ Working | Playback tested with sound samples and browser video. | No change planned. |
| 3.5 mm headphone output | ✅ Working | Plugging in headphones switches output automatically. Unplugging restores speakers. | No change planned. |
| Built-in microphone | ✅ Working | Input level responded to sound. Also used with wired headphones connected. | No change planned. |
| Wired headset microphone | ❌ Unavailable | The tested four-contact headset was detected as headphones. Its microphone was not selected. | Investigate jack detection with another headset. |

### Cameras and video

| Component | Beta 1 | Tested behavior and limits | Next step |
|---|---|---|---|
| Rear camera · Samsung S5K4H5YC | 🟡 Partial | GNOME Camera preview works. Mirroring and portrait orientation corrected. YUYV output at 640 × 480 and 800 × 600. | Check saved photos in all four orientations. |
| Front camera · Hynix SR259 | 🟡 Partial | Preview rotates with the display. Same two YUYV sizes. Side bars in portrait preserve the frame. | Check saved photos and video calls. |
| Rear autofocus · DW9807 | 🟡 Partial | Manual lens movement changed measured sharpness. The driver accepts lens positions, but no automatic focus loop selects one. | Investigate contrast-based autofocus. |
| Browser camera access | 🟡 Partial | Chromium displayed a preview, but switching cameras produced intermittent errors. | Retest both cameras with WebRTC. |
| H.264 decoding · Samsung MFC v10 | ✅ Working | GStreamer decoded 60 of 60 frames at 720p through the hardware decoder with zero drops. | Test longer clips and other formats. |
| Chromium video playback | 🟡 Partial | H.264 played in software. The MFC block stayed idle during the browser test. | Evaluate browser support for the available decoder interface. |
| Hardware video encoding | ⚪ Untested | The MFC encoder device is present. End-to-end recording with hardware encoding has not been verified. | Verify separately from decoding. |
| Flashlight · SM5703 | ❌ Unavailable | A prototype worked on battery with a 60-second timeout. The flash shares power management with charging and OTG. Disabled in Beta 1. | Deferred until USB and charging behavior can be validated. |

### Sensors and feedback

| Component | Beta 1 | Tested behavior and limits | Next step |
|---|---|---|---|
| Accelerometer · ST LIS2HH12 | ✅ Working | GNOME rotates the desktop using the corrected sensor axes. A tablet-mode service keeps rotation available. | Watch for the rotation toggle disappearing during long sessions. |
| Ambient light · Capella CM3323 | 🟡 Partial | Responds to light, but brightness changes were inconsistent. Automatic brightness defaults to off. | Tune the response before enabling it by default. |
| Magnetic cover · Hall sensor | 🟡 Partial | The driver reports cover events. GNOME has no configured cover action in this image. | Deferred pending desktop integration. |
| Vibration motor | 🟡 Partial | A test pulse worked through the regulator driver. GNOME notifications do not trigger vibration. | No custom feedback service planned. |

### Power and sleep

| Component | Beta 1 | Tested behavior and limits | Next step |
|---|---|---|---|
| Battery gauge · SM5703 | ✅ Working | GNOME shows battery percentage and charging status. The board specifies 7,300 mAh design capacity. Actual capacity depends on battery condition. | No change planned. |
| Wall charging · SM5703 | ✅ Working | Stable charging observed with a 5 V / 2 A adapter while awake or screen-locked. | Repeat over longer charging sessions. |
| Charging from a PC | 🟡 Partial | A USB port may supply less power than the running tablet consumes. Battery level can fall under load. | Measure across different ports and loads. |
| Power button | ✅ Working | On battery it requests light sleep. On external power it locks and blanks the screen so charging can continue. | Keep this behavior while suspend pauses charging. |
| Screen wake | 🟡 Partial | Home and Power wake the blank display. Touch wake is unreliable. Automatic idle blanking is disabled. | Investigate touch wake. |
| Light sleep · s2idle | 🟡 Partial | Short suspend and resume worked. Charging pauses during real suspend. Overnight battery drain is unknown. | Measure overnight drain and repeat wake tests. |
| Deep sleep | ❌ Unavailable | This kernel exposes only s2idle. | Deferred pending stable platform suspend support. |
| Restart and shutdown | ✅ Working | Both tested from GNOME. | No change planned. |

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
