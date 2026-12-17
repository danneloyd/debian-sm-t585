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

![40 features — 25 working, 10 partial, 5 unavailable](hardware-status.svg)

🟢 **25 Working** — works fully  
🟡 **10 Partial** — drivers exist, but needs fixes or tuning  
🔴 **5 Unavailable** — no driver, or temporarily disabled due to unresolved issues

<details>
<summary><strong>Show all hardware status (40 features)</strong></summary>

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
| LTE / SIM | 🔴 Unavailable |
| GPS / GNSS | 🔴 Unavailable |
| Speakers | 🟢 Working |
| 3.5 mm headphone jack | 🟢 Working |
| Built-in microphone | 🟢 Working |
| Wired headset microphone | 🔴 Unavailable |
| Rear camera | 🟡 Partial |
| Front camera | 🟡 Partial |
| Rear autofocus | 🟡 Partial |
| MFC (hardware video) | 🟡 Partial |
| Flashlight | 🔴 Unavailable |
| Accelerometer | 🟢 Working |
| Ambient light sensor | 🟡 Partial |
| Magnetic cover sensor | 🟡 Partial |
| Vibration | 🟡 Partial |
| Battery gauge | 🟢 Working |
| AC charging | 🟢 Working |
| Charging from PC | 🟡 Partial |
| Power button | 🟢 Working |
| Touch wake | 🔴 Unavailable |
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
````[cite: 1]
