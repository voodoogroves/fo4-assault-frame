#!/usr/bin/env python3
"""package.py: pack the built mod into the two .ba2 archives and make the installable release zip.

    python3 -B build/package.py VERSION [--mod DIR]

Takes the finished build (build/build.sh WITHOUT ASSAULT_RIDER_TEST=1, so the rider probe is not in it; default ~/Games/assault-build/Assault) and:
  - refuses if the build holds a Scripts folder (the probe), if the plugin is not ESL-flagged, if the release notes still carry a [check] or [TBD] mark,
    if a model the plugin names is missing, or if a file in the build is not named by the plugin or by a material;
  - packs "assaultron-armor - Main.ba2" (meshes and materials) and "assaultron-armor - Textures.ba2" with xEdit's BSArch through Proton's Wine (flatpak-spawn on the host),
    unpacks both with baunpack and compares them with the sources;
  - writes assaultron-armor-VERSION.zip (the plugin, the two archives and a readme made from docs/release-notes-1.0.md) and prints the plugin's SHA-256.
Everything is written under work/releases/VERSION/ (git-ignored): the archives hold Bethesda-derived art and must NOT be committed (Rhodes docs/decisions.md, 2026-11-24 and 2026-12-05).
Run it from the VS Code sandbox. Needs baunpack and Rhodes scripts/esp/esp.py. Modelled on fo4-regalia-of-mystery build/package.py.
"""
import argparse
import hashlib
import re
import shutil
import struct
import subprocess
import sys
import zipfile
from pathlib import Path

HOME = Path.home()
sys.path.insert(0, str(HOME / 'Repos/Rhodes/scripts/esp'))
from esp import records  # noqa: E402

NAME = 'assaultron-armor'         # the plugin's file name (assaultron-armor.esp) and its archives' names (owner, 2026-12-07)
MOD_NAME = 'assaultron-armor'    # the mod's name (owner, 2026-12-07): the zip, the MO2 folder, the page
REPO = Path(__file__).resolve().parent.parent
BUILD = HOME / 'Games/assault-build/Assault'
NOTES = REPO / 'docs/release-notes-1.0.md'
RELEASE = REPO / 'work/releases'
TOOLS = HOME / 'Games/mo2-lint/tools'
BSARCH = TOOLS / 'xEdit-4.1.5f/BSArch.exe'
WINE = HOME / '.local/share/Steam/steamapps/common/Proton 11.0/files/bin/wine'
PREFIX = TOOLS / 'bsarch-prefix'
BAUNPACK = HOME / '.local/bin/baunpack'
ARCHIVE_OF = {'meshes': 'main', 'materials': 'main', 'textures': 'textures'}


def fail(message):
    sys.exit('FAIL: ' + message)


def mod_files(build):
    """lower-case relative path -> source file, over the build folder (not the plugin)."""
    return {p.relative_to(build).as_posix().lower(): p for p in sorted(build.rglob('*')) if p.is_file() and p.name != NAME + '.esp'}


def check_plugin(plugin, files):
    flags = struct.unpack_from('<I', plugin.read_bytes(), 8)[0]
    if not flags & 0x200:
        fail('the plugin is not ESL-flagged (light)')
    named = set()
    for sig, _, subs in records(str(plugin), {'ARMA'}):
        for key, value in subs:
            if key in ('MOD2', 'MOD3', 'MOD4', 'MOD5'):
                named.add('meshes/' + value.rstrip(b'\0').decode().replace('\\', '/').lower())
    missing = sorted(n for n in named if n not in files)
    if missing:
        fail('the plugin names models that are not in the build: %s' % missing[:5])
    # a model the plugin does not name is fine only if it is the ground model or a first-person file's partner; list what nothing names
    materials = set()
    for key, source in files.items():
        if key.endswith('.bgsm'):
            materials.add(key)
    textures = set()
    for material in materials:
        for hit in re.findall(rb'[ -~]+\.dds', files[material].read_bytes(), re.IGNORECASE):
            textures.add('textures/' + hit.decode().replace('\\', '/').lower().split('textures/')[-1])
    stray = sorted(k for k in files if k not in named and k not in materials and k not in textures and not k.endswith('framego.nif'))
    if stray:
        fail('files in the build that nothing names: %s' % stray[:8])
    for t in textures:
        if t.startswith('textures/assaultron-armor/') and t not in files:
            fail('a material names a missing texture: ' + t)
    print('plugin: ESL-flagged, %d models named, all present; %d materials, %d textures' % (len(named), len(materials), len([k for k in files if k.startswith('textures/')])))


def notes_text(dry_run=False):
    text = NOTES.read_text(encoding='utf-8')
    marks = re.findall(r'\*\*\[(?:check|TBD)[^\]]*\]\*\*|\[(?:check|TBD)[^\]]*\]', text)
    if marks and dry_run:
        print('dry run: %d unresolved mark(s) in the release notes (would stop a real release)' % len(marks))
    elif marks:
        fail('the release notes still carry %d mark(s) to resolve: %s' % (len(marks), sorted(set(marks))[:4]))
    text = re.sub(r'^\*\*Draft.*\n', '', text, flags=re.M).replace('(draft)', '')
    text = text.replace('**', '').replace('`', "'")
    return text.encode('ascii', 'replace').decode('ascii')


def windows(path):
    return 'Z:' + str(path).replace('/', '\\')


def pack(stage, archive, mode):
    command = ['flatpak-spawn', '--host', 'env', 'WINEPREFIX=%s' % PREFIX, 'WINEDEBUG=-all', str(WINE), str(BSARCH),
               'pack', windows(stage), windows(archive), mode, '-z']
    result = subprocess.run(command, capture_output=True, text=True, errors='replace', timeout=900)
    if result.returncode or not archive.exists():
        print(result.stdout[-3000:], result.stderr[-3000:])
        fail('BSArch did not make ' + archive.name)


def pixels(dds):
    return dds[148:] if dds[84:88] == b'DX10' else dds[128:]


def verify(archive, expected, out):
    out.mkdir(parents=True)
    subprocess.run([str(BAUNPACK), str(archive), '--', '/'], cwd=out, check=True, stdout=subprocess.DEVNULL)
    got = {p.relative_to(out).as_posix().lower(): p for p in out.rglob('*') if p.is_file()}
    if set(got) != set(expected):
        fail('%s holds %d files, expected %d (differences: %s)' % (archive.name, len(got), len(expected), sorted(set(got) ^ set(expected))[:5]))
    for key, source in expected.items():
        a, b = source.read_bytes(), got[key].read_bytes()
        if key.startswith('textures/'):          # the archive stores pixel data and rebuilds the header: compare the pixels
            a, b = pixels(a), pixels(b)
        if a != b:
            fail('%s differs after unpacking' % key)
    head = archive.read_bytes()[:12]
    print('%s: %d files verified, format %s v%d, %d bytes' % (archive.name, len(got), head[8:12].decode(), head[4], archive.stat().st_size))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('version')
    parser.add_argument('--dry-run', action='store_true', help='test the packing; do not stop for unresolved marks in the release notes (name the version like 0.0-test)')
    parser.add_argument('--mod', type=Path, default=BUILD, help='the finished build folder (default: %s)' % BUILD)
    args = parser.parse_args()
    version, build = args.version, args.mod.expanduser().resolve()
    plugin = build / (NAME + '.esp')
    if not plugin.is_file():
        fail('no %s.esp in %s; run build/build.sh first' % (NAME, build))
    if (build / 'Scripts').exists():
        fail('the build holds a Scripts folder (the rider probe): rebuild without ASSAULT_RIDER_TEST=1')
    print('plugin: %s\nsha256: %s' % (plugin, hashlib.sha256(plugin.read_bytes()).hexdigest()))
    files = mod_files(build)
    check_plugin(plugin, files)
    readme = notes_text(args.dry_run)
    work = RELEASE / version
    if work.exists():
        fail('%s already exists; use a new version or move it away' % work)
    for key, source in files.items():
        target = work / 'stage' / key
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    package = work / 'package'
    package.mkdir(parents=True)
    shutil.copyfile(plugin, package / plugin.name)
    # one archive for meshes and materials, one for textures; stage each in its own folder so BSArch packs the right set
    for archive, folders, mode in (('Main', ('meshes', 'materials'), '-fo4'), ('Textures', ('textures',), '-fo4dds')):
        part = work / ('stage-' + archive.lower())
        for folder in folders:
            if (work / 'stage' / folder).exists():
                shutil.copytree(work / 'stage' / folder, part / folder)
        out = package / ('%s - %s.ba2' % (NAME, archive))
        pack(part, out, mode)
        verify(out, {k: v for k, v in files.items() if k.split('/')[0] in folders}, work / 'check' / archive.lower())
    zip_path = work / ('%s-%s.zip' % (MOD_NAME, version))
    with zipfile.ZipFile(zip_path, 'x', zipfile.ZIP_DEFLATED) as z:
        for path in sorted(package.iterdir()):
            z.write(path, path.name)
        z.writestr('%s - readme.txt' % NAME, readme.replace('\n', '\r\n'))
    with zipfile.ZipFile(zip_path) as z:
        if z.testzip():
            fail('the zip is damaged')
        print('zip:', zip_path, zip_path.stat().st_size, 'bytes:', z.namelist())
    print('zip sha256:', hashlib.sha256(zip_path.read_bytes()).hexdigest())


if __name__ == '__main__':
    main()
