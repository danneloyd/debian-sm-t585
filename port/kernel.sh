#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p pkg/{DEBIAN,boot,usr/lib/firmware/qca,usr/share/t585}
cp ../acc1/acc1.dtb pkg/boot/tab1.dtb
fdtput -t s pkg/boot/tab1.dtb /soc@0/i2c@138d0000/light-sensor@10 status okay
cp ../kout/arch/arm64/boot/Image pkg/boot/gmem.efi
fdtput -t i pkg/boot/tab1.dtb /battery constant-charge-current-max-microamp 1200000
fdtput -t i pkg/boot/tab1.dtb /soc@0/i2c@13870000/pmic@49/charger input-current-limit-microamp 1200000
cp ../kout/.config pkg/boot/config-7.3.8-t585-gmem
cp mfc_fw.bin pkg/usr/lib/firmware/s5p-mfc-v10.fw
cp ../wifi/fw/usr/lib/firmware/qca/*00230302.bin pkg/usr/lib/firmware/qca/
python3 - <<'PY'
from pathlib import Path as P
from hashlib import sha256
h=lambda p:sha256(P(p).read_bytes()).hexdigest().encode()
b=P('../acc1/ub.bin').read_bytes()
assert b.count(h('../acc1/acc1.dtb'))==b.count(b'/boot/acc1.dtb')==1 and h('../gmem/gmem.efi') in b
b=b.replace(h('../gmem/gmem.efi'),h('pkg/boot/gmem.efi'))
P('ub.bin').write_bytes(b.replace(h('../acc1/acc1.dtb'),h('pkg/boot/tab1.dtb')).replace(b'/boot/acc1.dtb',b'/boot/tab1.dtb'))
PY
../mkbootimg/mkbootimg -o BOOT.img --kernel ub.bin --dt ../stub.dtbh
cp BOOT.img pkg/usr/share/t585/
cat >pkg/DEBIAN/control <<EOF
Package: linux-image-t585
Version: 7.3.8-5
Architecture: arm64
Maintainer: T585 local build <root@localhost>
Description: SM-T585 rev06 kernel, DTB, MFC and Bluetooth firmware, matching BOOT image
 BOOT partition must be updated separately from recovery.
EOF
dpkg-deb --root-owner-group -Zzstd -z3 --build pkg linux-image-t585_7.3.8-5_arm64.deb
sha256sum BOOT.img pkg/boot/*
