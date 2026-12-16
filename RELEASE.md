**Private beta · Samsung SM-T585 rev06 · 16 GB stock layout only**

[Installation and hardware status](https://github.com/danneloyd/debian-sm-t585/blob/beta-1/README.md) · [Sources and credits](https://github.com/danneloyd/debian-sm-t585/blob/beta-1/SOURCES.md)

Native Debian 13 ARM64 with GNOME 48, touch controls, automatic rotation, Wi-Fi, Bluetooth, audio, GNOME Camera and Chromium. A clean install was tested on one SM-T585.

**Download `SM-T585-Debian13-GNOME-Beta1.zip` and its SHA-256 file.** Extract on a PC. Use the included Python installer with ADB in TWRP. Do not flash the ZIP directly. Installation erases USERDATA and replaces BOOT.

Charging pauses during suspend. Rear autofocus, wired headset microphone input, LTE, GPS and flashlight are unavailable. Chromium uses software video decoding.

The separate kernel and U-Boot tarball is for developers. The automatic GitHub source archives do not include the tablet image.
