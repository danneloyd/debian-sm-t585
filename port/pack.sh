#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
grep -q '^READY' prepare.log
test -x slim/usr/libexec/gnome-initial-setup || find slim/usr -name gnome-initial-setup -type f |grep .
! grep -q '^tablet:' slim/etc/passwd
test -f slim/etc/t585-board
test -f slim/boot/tab1.dtb
test -f slim/usr/share/wayland-sessions/gnome.desktop
test ! -s slim/etc/machine-id
test ! -e slim/usr/sbin/policy-rc.d
test ! -e slim/etc/NetworkManager/system-connections/*.nmconnection
mkdir -p files
cp BOOT.img linux-image*.deb packages.tsv files/
truncate -s 0 root.ext4
mkfs.ext4 -q -F -b 4096 -L T585ROOT -m 1 -O ^64bit,^orphan_file,^metadata_csum_seed,^metadata_csum -E lazy_itable_init=0,lazy_journal_init=0 -d slim root.ext4 4096M
e2fsck -fn root.ext4
sha256sum root.ext4 > files/root.sha256
python3 - <<'PY'
import gzip,concurrent.futures as cf
def pack(i):
 with open("root.ext4","rb") as f:
  f.seek(i*67108864)
  data=f.read(67108864)
  assert len(data)==67108864
  with gzip.GzipFile("files/part%02d.gz"%i,"wb",compresslevel=2,mtime=0) as g:g.write(data)
with cf.ThreadPoolExecutor(4) as p:list(p.map(pack,range(64)))
PY
cd files
sha256sum BOOT.img linux-image*.deb packages.tsv root.sha256 part*.gz >SHA256SUMS
du -sh .
echo PACKED
