"""SM-T585 rev06 only. Requires TWRP and adb. Erases USERDATA and replaces BOOT."""
import hashlib, subprocess, sys, pathlib, re, time, gzip, shutil
D=pathlib.Path(__file__).resolve().parent
ADB=shutil.which("adb") or str(D/"adb.exe" if (D/"adb.exe").exists() else D.parents[2]/"platform-tools"/"adb.exe" if len(D.parents)>2 else D/"adb.exe")
def require(ok,msg):
 if not ok: raise SystemExit(msg)
def adb(*args):
 return subprocess.check_output([ADB,*args],stderr=subprocess.STDOUT,timeout=420).decode(errors="replace").strip()
def sh(cmd):
 t=adb("shell",cmd+"; echo RC$?")
 require(t.endswith("RC0"),t)
 return t[:-3].strip()
def push(p,dst):
 adb("push",str(p),dst)
 require(sh("sha256sum "+dst).split()[0]==sha(p),"Bad USB transfer")
def sha(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
files=[D/("part%02d.gz"%i) for i in range(64)]
checks={n:h for h,n in (s.split() for s in (D/"SHA256SUMS").read_text().splitlines())}
for p in [*files,D/"BOOT.img",D/"root.sha256",D/"packages.tsv",D/"linux-image-t585_7.3.8-5_arm64.deb"]:
 require(sha(p)==checks[p.name],"Checksum mismatch: "+p.name)
h=hashlib.sha256()
for p in files:
 with gzip.open(p) as g:
  b=g.read()
  require(len(b)==67108864,"Invalid image block")
  h.update(b)
require(h.hexdigest()==(D/"root.sha256").read_text().split()[0],"Invalid image")
print("Image verified",flush=True)
if "--check" in sys.argv: sys.exit()
require(pathlib.Path(ADB).is_file(),"Install Android Platform Tools and add adb to PATH first.")
require(adb("get-state")=="recovery","Enter TWRP")
require(sh("getprop ro.twrp.version"),"TWRP required")
require("SM-T585" in sh("getprop ro.product.model") or "gtaxllte" in sh("getprop ro.product.device"),"Wrong model")
data="/dev/block/mmcblk0p23"
boot="/dev/block/mmcblk0p9"
for p,name in [(data,"USERDATA"),(boot,"BOOT")]:
 require("PARTNAME="+name in sh("cat /sys/class/block/"+p.split("/")[-1]+"/uevent").splitlines(),"Partition mismatch")
require(sh("cat /sys/class/block/mmcblk0p23/size")=="22749184","Wrong size")
for cmd in "gzip sha256sum dd e2fsck resize2fs head mount umount".split():sh("command -v "+cmd)
sh("test -d /tmp && test -w /tmp")
charge=int(sh("cat /sys/class/power_supply/battery/capacity"))
print(charge,"percent",flush=True)
require(charge>=30,"Charge tablet before installing")
require("--erase-userdata" in sys.argv,"Specify --erase-userdata to erase USERDATA and replace BOOT")
push(D/"BOOT.img","/tmp/T585.boot")
bt="etc/systemd/system/t585-bt-address.service"
efs="/dev/block/mmcblk0p3"
require("PARTNAME=EFS" in sh("cat /sys/class/block/mmcblk0p3/uevent").splitlines(),"Wrong EFS partition")
sh("mkdir -p /tmp/t585efs && mount -t ext4 -o ro,noload "+efs+" /tmp/t585efs")
try:
 addr=sh("cat /tmp/t585efs/bluetooth/bt_addr").strip().upper()
finally:
 sh("umount /tmp/t585efs")
require(re.fullmatch(r"(?:[A-F0-9]{2}:){5}[A-F0-9]{2}",addr) and addr not in ("00:00:00:00:00:00","FF:FF:FF:FF:FF:FF","00:00:00:00:5A:AD"),"Missing factory Bluetooth address")
sh("echo "+addr+" >/tmp/T585.bt")
sh("twrp unmount data >/dev/null 2>&1 || true; sleep 1")
sh("if grep -q mmcblk0p23 /proc/mounts; then exitcode=1; else exitcode=0; fi; test $exitcode = 0")
for i,p in enumerate(files):
 push(p,"/tmp/T585.gz")
 sh("gzip -dc /tmp/T585.gz | dd of="+data+" bs=4096 seek="+str(i*16384)+"")
 if i%8==7: print(i+1,"/64",flush=True)
print("Reading back 4 GiB from internal storage. Keep USB connected.",flush=True)
sh("sync")
require(sh("dd if="+data+" bs=1048576 count=4096 2>/dev/null | sha256sum").split()[0]==h.hexdigest(),"Readback failed")
print("Root image verified. Expanding filesystem.",flush=True)
sh("e2fsck -fy "+data+"; test $? -le 1")
sh("resize2fs "+data)
sh("mkdir -p /tmp/T585root && mount -t ext4 "+data+" /tmp/T585root")
sh("test -f /tmp/T585root/boot/tab1.dtb && test -f /tmp/T585root/boot/gmem.efi")
if sh("if test -f /tmp/T585.bt; then echo yes; fi")=="yes":
 sh("sed s/FACTORY_ADDRESS/$(cat /tmp/T585.bt)/ /tmp/T585root/usr/share/t585/bt.service >/tmp/T585root/"+bt+" && mkdir -p /tmp/T585root/etc/systemd/system/bluetooth.service.wants && ln -sf ../t585-bt-address.service /tmp/T585root/etc/systemd/system/bluetooth.service.wants/t585-bt-address.service")
sh("test -s /tmp/T585root/"+bt+" && test -x /tmp/T585root/usr/libexec/gnome-initial-setup && test -f /tmp/T585root/usr/local/sbin/t585-bt-firmware")
for name,expected in [("gmem.efi","841df36c3327b3ad6a92ed2b986accbf0ab0bc0dd58f747fe172351d2bb810bb"),("tab1.dtb","9838d0e360ab8e5a9f715e493518e357321da294cbeec4c994b44a4f34f9365d")]:
 require(sh("sha256sum /tmp/T585root/boot/"+name).split()[0]==expected,"Kernel or DTB mismatch")
sh("sync && umount /tmp/T585root")
print("Installing BOOT.",flush=True)
sh("dd if=/tmp/T585.boot of="+boot+" bs=2048 && sync")
require(sh("head -c 761856 "+boot+" | sha256sum").split()[0]==checks["BOOT.img"],"BOOT verification failed")
print("Installed and verified. Reboot System from TWRP.")

