set -eu
cd ~/next
python3 af.py
make -C ../linux O=$HOME/kout ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- -j6 Image
cmp ../kout/.config ../r6/pkg/boot/config-7.3.8-t585-gmem
cp ../kout/arch/arm64/boot/Image af.efi
python3 - <<'PY'
from pathlib import Path as P
from hashlib import sha256
h=lambda p:sha256(P(p).read_bytes()).hexdigest().encode()
b=P('../r6/ub.bin').read_bytes()
a=h('../r6/pkg/boot/gmem.efi')
assert b.count(a)==1 and b.count(b'/boot/gmem.efi')==1
P('ub.bin').write_bytes(b.replace(a,h('af.efi')))
PY
../mkbootimg/mkbootimg -o BOOT-af.img --kernel ub.bin --dt ../stub.dtbh
sha256sum af.efi BOOT-af.img ../r6/BOOT.img ../r6/pkg/boot/tab1.dtb
echo READY
