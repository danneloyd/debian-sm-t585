![Debian 13 with Linux 7.3.8 and GNOME 48 on the Samsung Galaxy Tab A 10.1 SM-T585, ARM64 Beta 1.1.1](banner.svg)

<p align="center">
  <a href="https://github.com/danneloyd/debian-sm-t585/releases/tag/beta-1.1.1"><strong>Download Beta 1.1.1</strong></a> &nbsp; · &nbsp;
  <a href="#hardware-status">Hardware</a> &nbsp; · &nbsp;
  <a href="#installation">Installation</a> &nbsp; · &nbsp;
  <a href="#credits-and-sources">Credits</a>
</p>

Run **Debian 13 with GNOME** directly on the Samsung Galaxy Tab A 10.1 (2016).

**Beta 1.1.1** · For the **SM-T585 rev06, 16 GB** only.


## Hardware status

![41 features — 33 working, 3 partial, 5 unavailable](hardware-status.svg)


<details>
<summary><strong>Show all 41 features</strong></summary>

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
| GPU | 🟢 Working  |
| Touchscreen | 🟢 Working |
| Home and volume keys | 🟢 Working |
| Capacitive keys | 🟢 Working |
| On-screen keyboard | 🟢 Working |
| Wi-Fi | 🟢 Working |
| Bluetooth | 🟢 Working |
| LTE / SIM | 🔴 Unavailable |
| GPS / GNSS | 🔴 Unavailable |
| Speakers | 🟢 Working |
| 3.5 mm headphone jack | 🟢 Working |
| Built-in microphone | 🟢 Working |
| Wired headset microphone | 🔴 Unavailable |
| Rear camera | 🟢 Working |
| Front camera | 🟢 Working |
| Rear autofocus | 🟢 Working |
| MFC (hardware video) | 🟡 Partial |
| Flashlight | 🟢 Working |
| Accelerometer | 🟢 Working |
| Ambient light sensor | 🟢 Working |
| Magnetic cover sensor | 🟢 Working |
| Vibration | 🟢 Working |
| Battery Management System | 🟡 Partial (Fixed current limits and 4.19 V ceiling; no cycle based profiles) |
| Battery gauge | 🟢 Working |
| AC charging | 🟢 Working |
| Charging from PC | 🟢 Working |
| Power button | 🟢 Working |
| Touch wake | 🔴 Unavailable |
| Light sleep (s2idle) | 🟡 Partial (Only on battery) |
| Deep sleep | 🔴 Unavailable |
| Restart and shutdown | 🟢 Working |


</details>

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

Compare the ZIP with the [published SHA-256](SM-T585-Debian13-GNOME-Beta1.1.1.zip.sha256). On Linux, save the checksum file alongside the ZIP first.

**Windows PowerShell**

```powershell
Get-FileHash .\SM-T585-Debian13-GNOME-Beta1.1.1.zip -Algorithm SHA256
```

**Linux**

```sh
sha256sum -c SM-T585-Debian13-GNOME-Beta1.1.1.zip.sha256
```

To check the extracted files without connecting the tablet, run `python install.py --check`. Expect **Image verified**. The installation command already performs this check.

</details>

### Using Debian

<details>
<summary><strong>Tablet Settings, buttons and charging</strong></summary>

Open **Tablet Settings** from the app grid to control the magnetic cover and vibration. Keyboard taps and notification banners have separate switches. No administrator password is needed.

Open **Quick Settings → Flashlight** to toggle the rear LED. It stays on past one minute, so switch it off after use.

For automatic brightness, open **Settings → Power**. It is off by default.

| Control | Action |
|---|---|
| Home | Show Overview or wake a blank screen |
| Menu (left key) | Show or hide the on-screen keyboard |
| Back (right key) | Back in supported apps |
| Close the magnetic cover | Sleep on battery or lock the screen while plugged in |
| Volume keys | Adjust volume |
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
| [Samsung Exynos7870 LineageOS kernel](https://github.com/Exynos7870-labs/android_kernel_samsung_exynos7870/tree/b8027e71ae0ca89719bb9a5fdc23956a9daaf2b4) | Reference for SM-T585 battery cycle aging profiles. Studied for future work; its adaptive profiles are not implemented in Debian. |
| [Debian firmware-atheros](https://packages.debian.org/trixie/firmware-atheros) and [wireless-regdb](https://packages.debian.org/trixie/wireless-regdb) | QCA9377 Wi-Fi, Bluetooth firmware and wireless regulatory data. See [firmware notices](port/firmware-atheros.copyright). |

Thanks to the Exynos7870 LineageOS kernel contributors for the battery aging profile reference, and to everyone who made this independent port possible.

[Build notes and source archives](SOURCES.md)

[Debian Open Use Logo](https://www.debian.org/logos/) © 1999 Software in the Public Interest, Inc. · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
