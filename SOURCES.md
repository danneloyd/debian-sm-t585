# Sources and build notes

[Back to the installation guide](README.md) · [Beta 1.1.1 assets](https://github.com/danneloyd/debian-sm-t585/releases/tag/beta-1.1.1)

## Upstream work

| Project | Role in this port |
|---|---|
| [Debian 13 (Trixie)](https://www.debian.org/releases/trixie/) and [GNOME](https://www.gnome.org/) | ARM64 userspace, Wayland desktop, GDM, Initial Setup and applications. Exact versions are in [packages.tsv](packages.tsv). |
| [Alessandro Fontana's linux-exynos7870](https://github.com/alessandro-fontana/linux-exynos7870/tree/405038d55f42f9389d614bd2060851ac3561141e) | Linux 7.3.8 base and Galaxy Tab A hardware support. Commit `405038d55f42f9389d614bd2060851ac3561141e`. |
| [Exynos7870 mainline U-Boot](https://gitlab.com/exynos7870-mainline/u-boot/-/tree/7995bf8dea2d5b3eb7fcb836636f4773924ec35d) | Bootloader base. Commit `7995bf8dea2d5b3eb7fcb836636f4773924ec35d`. |
| [Ezmanw / Mobian-T580](https://github.com/Ezmanw/Mobian-T580/tree/370d2ca1aeaef0e44145ff7a304579df50b7e799) | Reference for the Wi-Fi model, board bring-up and boot flow. Its partition instructions do not apply to this port. |
| [followmsi / Samsung Exynos7870 kernel](https://github.com/followmsi/android_kernel_samsung_exynos7870/tree/cf2c45365dd90d5c535b235a188856685027e1f8/arch/arm64/boot/dts) | Samsung downstream board references, including European LTE hardware. |
| [Debian firmware-atheros](https://packages.debian.org/trixie/firmware-atheros) and [wireless-regdb](https://packages.debian.org/trixie/wireless-regdb) | QCA9377 Wi-Fi, Bluetooth firmware and wireless regulatory data. See [firmware notices](port/firmware-atheros.copyright). |

Thank you to the Exynos7870, Galaxy Tab A, Debian, GNOME and Linux graphics contributors. The SM-T585 port and test results are specific to this project.

## Battery aging reference

The Exynos7870 LineageOS source includes a cycle based battery aging table for the SM-T585 board: 4.30 V through 199 reported cycles, 4.28 V from 200, 4.26 V from 250, 4.24 V from 300 and 4.19 V from 1000 cycles. See the [board battery data](https://github.com/Exynos7870-labs/android_kernel_samsung_exynos7870/blob/b8027e71ae0ca89719bb9a5fdc23956a9daaf2b4/arch/arm64/boot/dts/exynos7870-gtaxllte_eur_open_battery_05.dtsi#L212-L217) and [Samsung battery aging implementation](https://github.com/Exynos7870-labs/android_kernel_samsung_exynos7870/blob/b8027e71ae0ca89719bb9a5fdc23956a9daaf2b4/drivers/battery_v2/sec_battery.c#L5924-L5935).

This source was inspected as a reference and has not been ported into this Debian kernel. Beta 1.1.1 uses fixed input current limits by supply type and a 4.19 V battery regulation ceiling. It does not read or store battery cycle count. Treat the upstream table as a reference, not as evidence that Debian adapts charging to battery age.

## What is archived

- **SM-T585-Beta1.1.1-kernel-uboot.tar.gz** in Releases contains the modified Linux and U-Boot source trees from the build VM. The automatic GitHub source ZIP contains only this repository. [Source archive SHA-256](SM-T585-Beta1.1.1-kernel-uboot.tar.gz.sha256).
- [Kernel config](port/linux.config), [U-Boot config](port/u-boot.config) and [board DTS](port/board.dts). The DTS is a decompilation of the shipped DTB for inspection. Recompiling it can change the binary hash.
- [Tablet integration](port/integration/) includes GNOME defaults, the keyboard extension, camera rotation service, button handlers, sensor rules, Bluetooth setup, ALSA state and microSD eject helper.
- [Early init](port/internal-init), [initramfs manifest](port/internal.list), [kernel packaging](port/kernel.sh) and [filesystem packing](port/pack.sh) document the build environment. The scripts reference intermediate artifacts, firmware, absolute VM paths and tools outside this repository. This is a development snapshot. A standalone rebuild is still pending.
- [install.py](install.py) is provided for review. Run the copy inside the complete release ZIP alongside its payload.

## Boot and recovery

Samsung bootloader → U-Boot in BOOT → Linux and board DTB → ext4 root on USERDATA → GDM and GNOME.

| Partition | Installer action |
|---|---|
| EFS · `mmcblk0p3` | Read-only access for the tablet's factory Bluetooth address. The installer configures the address locally. |
| BOOT · `mmcblk0p9` | Write and verify the matching boot image after checking the root filesystem. |
| RECOVERY · `mmcblk0p10` | Preserved for TWRP. |
| USERDATA · `mmcblk0p23` | Replace with the 4 GiB filesystem, verify and expand to the available 22,749,184 sectors. |

The custom kernel and BOOT form a matched pair. U-Boot checks the kernel and DTB against embedded hashes. The hashes provide consistency checks. They do not establish a secure boot chain. The filesystem is unencrypted and a USB serial login is enabled. Keep physical access to the device under your control.

## Firmware and distribution

The Beta 1.1.1 image includes Samsung MFC v10 firmware as `/usr/lib/firmware/s5p-mfc-v10.fw` (SHA-256 `bbdeb79ce68ec509549d6f00701c1d55b0835d371f8403e6a5a7f40bc05f5cb4`). Its exact distribution terms have not been verified. Check redistribution rights before mirroring this firmware. Third-party components retain their own licenses. Consult the license files in the source trees and Debian package notices.

## Beta 1.1.1 integration

The kernel archive includes the rear autofocus changes in the Exynos7870 CSIS driver. The BOOT image uses the updated kernel digest. See [autofocus patch](port/af.patch) and [boot packaging](port/mkaf.sh).

[Tablet Settings and system files](port/integration/) use GSettings, logind and feedbackd. GNOME Control Center is the stock Debian package. GNOME uses the stock automatic brightness service, disabled by default. See the [flashlight driver changes](port/torch-continuous.patch). WirePlumber advertises camera positions and the rear camera delivers unmirrored video.
