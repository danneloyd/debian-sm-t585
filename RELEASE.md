## Install Debian 13 with GNOME

**Samsung Galaxy Tab A 10.1 LTE (2016) · SM-T585 rev06 · Original 16 GB layout only**

[Download the Beta 1 installer ZIP](https://github.com/danneloyd/debian-sm-t585/releases/download/beta-1/SM-T585-Debian13-GNOME-Beta1.zip) · [SHA-256](https://github.com/danneloyd/debian-sm-t585/blob/main/SM-T585-Debian13-GNOME-Beta1.zip.sha256) · [Hardware status](https://github.com/danneloyd/debian-sm-t585#hardware-status)

> [!WARNING]
> Installation replaces the current system and **erases all internal user data**. Back up your files off the tablet first. There is no automatic rollback. **Do not flash the ZIP in TWRP.**

1. **Prepare the tablet.** Confirm the model and revision, charge to at least 50% and make sure the bootloader is unlocked and TWRP works.
2. **Prepare the PC.** Install [Python 3](https://www.python.org/downloads/) and add [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools) to PATH. Extract the entire `SM-T585-Debian13-GNOME-Beta1.zip` on your PC.
3. **Connect the tablet.** Boot into TWRP and connect it to the PC with a USB data cable. Disconnect other Android devices.
4. **Start installation.** Open a terminal in the folder containing `install.py`. The command below checks the image and device, then erases user data **without another prompt**.

```sh
python install.py --erase-userdata
```

Keep USB connected after **64 /64**. Verification can take several minutes. When you see **Installed and verified**, select **Reboot → System** in TWRP and follow the GNOME setup wizard.

If installation fails, stay in TWRP and save the error message. See the [installation guide and troubleshooting tips](https://github.com/danneloyd/debian-sm-t585#installation).

### For developers

`SM-T585-Beta1-kernel-uboot.tar.gz` contains the modified **Linux 7.3.8 kernel and U-Boot source trees**. You can skip it when installing Debian. GitHub’s automatic **Source code** downloads do not contain the tablet image. See the [build notes](https://github.com/danneloyd/debian-sm-t585/blob/main/SOURCES.md).
