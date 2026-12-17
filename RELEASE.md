## What's new in Beta 1.1.1

- **Flashlight** is available in Quick Settings on battery, USB and wall power. The one-minute timeout is gone. Switch it off after use.
- **Automatic brightness** uses the standard GNOME service. Enable it in Settings → Power if you want it.
- **Disk Usage Analyzer** (Baobab) is included.

Charging behavior is unchanged. Press Power while plugged in to blank the screen and keep charging. Suspend pauses charging.

The flashlight was tested on the SM-T585 rev06. The new installer passed offline verification. A fresh installation of this release has not yet been tested.

## Installation

> [!WARNING]
> I tested this build only on the **Samsung Galaxy Tab A 10.1 LTE (2016), SM-T585 rev06, 16 GB**, with the original partition layout. The installer cannot detect the board revision.
>
> **Do not install if your hardware or partition layout differs, or if you are unsure.** You proceed at your own risk. I am not responsible for device damage or data loss.
>
> Installing Debian replaces your current system and **erases all internal user data**. Back up your files to another device and make sure you can restore your previous system. There is no automatic rollback.
>
> To return to stock Android, I recommend using **Odin** to perform a clean flash of the **full Samsung stock firmware for the SM-T585**. This will erase your Debian installation and its data.

**Recommended recovery** · Any compatible TWRP build for the SM-T585 should work. I recommend the build below because I tested the installation with it.

[Unofficial TWRP 3.7.0_9-0 for SM-T585 (gtaxllte), 20250312-b2 on XDA](https://xdaforums.com/t/lineageos-19-1-for-sm-t580-gtaxlwifi-sm-t585-gtaxllte-sm-p580-gtanotexlwifi-and-sm-p585-gtanotexllte.4432957/post-89998855)

[Download recovery image (.img)](https://xdaforums.com/attachments/twrp-3-7-0_9-0-gtaxllte_13-_unofficial-20250312-b2-img.6206645/) · [Download Odin package (.tar)](https://xdaforums.com/attachments/twrp-3-7-0_9-0-gtaxllte_13-_unofficial-20250312-b2-tar.6206643/)

1. **Prepare the tablet.** Charge it to at least 50%. You need an unlocked bootloader and working TWRP recovery.
2. **Prepare the PC.** Install [Python 3](https://www.python.org/downloads/). Download [the Beta 1.1.1 ZIP](https://github.com/danneloyd/debian-sm-t585/releases/download/beta-1.1.1/SM-T585-Debian13-GNOME-Beta1.1.1.zip) and extract it on your PC. **Do not flash the ZIP in TWRP.**
3. **Set up ADB.** Download and extract [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools). On Windows, copy the files inside `platform-tools` into the folder containing `install.py` so that `adb.exe` is next to it. On Linux, make sure `adb` is on your PATH.
4. **Connect the tablet.** Boot into TWRP and stay on its main screen. Connect the tablet to your PC with a USB data cable. Disconnect other Android devices.
5. **Start the installer.** On the PC, open a terminal in the folder containing `install.py`. On Windows 11, right-click an empty area in that folder and choose **Open in Terminal**. Run the command below only when ready to erase. After the checks, installation starts **without another prompt**.

```sh
python install.py --erase-userdata
```

If `python` is not found, replace it with `py -3` on Windows or `python3` on Linux.

**Keep USB connected** after **64 /64**. Verification can take several minutes. Wait for **Installed and verified**, then tap **Reboot → System** in TWRP. Follow the GNOME setup wizard to create your account.

If installation fails, stay in TWRP and save the error message. See [troubleshooting](https://github.com/danneloyd/debian-sm-t585#troubleshooting).

[SHA-256](https://github.com/danneloyd/debian-sm-t585/blob/beta-1.1.1/SM-T585-Debian13-GNOME-Beta1.1.1.zip.sha256) · [Hardware status](https://github.com/danneloyd/debian-sm-t585#hardware-status)

### For developers

`SM-T585-Beta1.1.1-kernel-uboot.tar.gz` contains the modified **Linux 7.3.8 kernel and U-Boot source trees**. You can skip it when installing Debian. GitHub’s automatic **Source code** downloads do not contain the tablet image. See the [build notes](https://github.com/danneloyd/debian-sm-t585/blob/beta-1.1.1/SOURCES.md).
