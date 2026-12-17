"""Publish immutable Kodi ZIPs and index the highest version per add-on."""
import hashlib
from pathlib import Path
import re
import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent
REPO = "repository.kodidrive"
SKIN = "skin.kodi.drive"
BASE = "https://raw.githubusercontent.com/Flashlab2/repository.kodidrive/main/"


def inspect(path):
    with zipfile.ZipFile(path) as archive:
        files = archive.namelist()
        if archive.testzip() or len(set(files)) != len(files):
            raise ValueError(f"{path}: corrupt or duplicate ZIP member")
        ident = files[0].split("/")[0]
        if ident not in (REPO, SKIN) or any(
            not n.startswith(ident+"/") or ".." in n.split("/") or "\\" in n for n in files
        ):
            raise ValueError(f"{path}: invalid ZIP paths")
        data = archive.read(f"{ident}/addon.xml")
        addon = ET.fromstring(data)
        version = addon.attrib["version"]
        if (addon.tag != "addon" or addon.get("id") != ident or
                not re.fullmatch(r"[0-9]+(?:\.[0-9]+){2,3}", version) or
                path.name != f"{ident}-{version}.zip"):
            raise ValueError(f"{path}: manifest mismatch")
        if ident == REPO:
            if data != (ROOT/REPO/"addon.xml").read_bytes():
                raise ValueError("Repository ZIP differs from source")
            directory = addon.find("extension[@point='xbmc.addon.repository']/dir")
            for key, suffix in (("info","addons.xml"), ("checksum","addons.xml.md5"), ("datadir","zips/")):
                if directory.findtext(key) != BASE+suffix:
                    raise ValueError(key)
        else:
            for n in files:
                if n.endswith(".xml"):
                    ET.fromstring(archive.read(n))
            profiles = addon.findall("extension[@point='xbmc.gui.skin']/res")
            if not profiles or any(f"{SKIN}/{p.get('folder')}/Home.xml" not in files for p in profiles):
                raise ValueError("Missing skin profiles")
    return ident, tuple(map(int, version.split("."))), addon


def publish(paths):
    for source in map(Path, paths):
        ident, _, _ = inspect(source)
        target = ROOT/"zips"/ident/source.name
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            if target.read_bytes() != source.read_bytes():
                raise ValueError("Version already published. Increment the version.")
        else:
            shutil.copyfile(source, target)
    latest = {}
    for path in sorted((ROOT/"zips").glob("*/*.zip")):
        ident, version, addon = inspect(path)
        if ident != path.parent.name:
            raise ValueError(f"Wrong folder for {path}")
        if ident not in latest or version > latest[ident][0]:
            latest[ident] = version, addon
    index = ET.Element("addons")
    for _, addon in latest.values():
        index.append(addon)
    data = ET.tostring(index, encoding="utf-8", xml_declaration=True)
    (ROOT/"addons.xml").write_bytes(data)
    (ROOT/"addons.xml.md5").write_bytes(hashlib.md5(data).hexdigest().encode("ascii"))


if __name__ == "__main__":
    publish(sys.argv[1:])
