from pathlib import Path
import hashlib, shutil, sys, zipfile, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
def publish(paths):
    for path in paths:
        with zipfile.ZipFile(path) as z:
            names=[n for n in z.namelist() if n.count("/") == 1 and n.endswith("/addon.xml")]
            if len(names)!=1: raise ValueError("Invalid manifest")
            a=ET.fromstring(z.read(names[0]))
            ident,version=a.attrib["id"],a.attrib["version"]
            if ident not in {"repository.kodidrive","skin.kodi.drive"} or names[0]!=f"{ident}/addon.xml": raise ValueError("Invalid add-on")
            if not all(x.isdigit() for x in version.split(".")): raise ValueError("Invalid version")
        target=ROOT/"zips"/ident/f"{ident}-{version}.zip"
        target.parent.mkdir(parents=True,exist_ok=True)
        if Path(path).resolve()!=target.resolve(): shutil.copyfile(path,target)
    index=ET.Element("addons")
    for folder in sorted((ROOT/"zips").glob("*")):
        candidates=[]
        for path in folder.glob("*.zip"):
            with zipfile.ZipFile(path) as z:
                a=ET.fromstring(z.read(f"{folder.name}/addon.xml"))
                candidates.append((tuple(map(int,a.attrib["version"].split("."))),a))
        if candidates: index.append(max(candidates,key=lambda x:x[0])[1])
    data=ET.tostring(index,encoding="utf-8",xml_declaration=True)
    (ROOT/"addons.xml").write_bytes(data)
    (ROOT/"addons.xml.md5").write_text(hashlib.md5(data).hexdigest(),encoding="ascii")
if __name__=="__main__": publish(sys.argv[1:])
