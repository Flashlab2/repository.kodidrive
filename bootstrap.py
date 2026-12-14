"""Reuse the installed bootstrap package, creating it only if absent."""
import zipfile
from publish import ROOT, REPO, publish

out = ROOT/"zips"/REPO/f"{REPO}-0.0.1.zip"
if not out.exists():
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "x") as archive:
        archive.writestr(zipfile.ZipInfo(f"{REPO}/addon.xml"),
                         (ROOT/REPO/"addon.xml").read_bytes(), zipfile.ZIP_DEFLATED)
publish([out])
