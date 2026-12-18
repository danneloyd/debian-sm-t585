"""Consolidate Beta 1.1.1 defaults in an offline staging root."""
import configparser
import sys
from pathlib import Path
import subprocess
root = Path(sys.argv[1]).resolve()
assert root != Path('/') and (root/'etc/t585-board').read_text().strip() == 'sm-t585-rev6'
schemas = root/'usr/share/glib-2.0/schemas'
early = schemas/'99_t585.gschema.override'
late = schemas/'99_zz_t585.gschema.override'
if early.exists():
    cfg = configparser.ConfigParser(interpolation=None)
    cfg.read([early, late])
    with late.open('w') as stream:
        for section in cfg.sections():
            if cfg[section]:
                print('['+section+']', file=stream)
                for key, value in cfg[section].items():
                    print(f'{key}={value}', file=stream)
    early.unlink()
subprocess.run(['glib-compile-schemas','--strict',schemas],check=True)
d = root/'etc/tmpfiles.d'
a, b = d/'91-t585-camera.conf', d/'t585-camera.conf'
if a.exists():
    b.write_text(b.read_text().rstrip()+'\n'+a.read_text())
    a.unlink()
cache = root/'root/.cache/dconf/user'
if cache.exists() and cache.stat().st_size == 2:
    cache.unlink()
for name in ('dpkg.log','fontconfig.log','alternatives.log','apt/term.log','apt/history.log'):
    log = root/'var/log'/name
    if log.is_file():
        log.write_bytes(b'')
(root/'var/log/apt/eipp.log.xz').unlink(missing_ok=True)

# Apply after the original image setup scripts.
import shutil
integration = Path(__file__).resolve().parent/'integration'
for name in ('bin/t585-settings', 'sbin/t585-tablet-mode', 'sbin/t585-camera-turn', 'sbin/t585-bt-firmware'):
    relative = Path('usr/local')/name
    target = root/relative
    assert target.is_file() and not target.is_symlink()
    shutil.copyfile(integration/relative, target)
