from pathlib import Path
import zipfile
from publish import publish
root=Path(__file__).resolve().parent
out=root/"zips/repository.kodidrive/repository.kodidrive-0.0.1.zip"
out.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as z:
    z.write(root/"repository.kodidrive/addon.xml","repository.kodidrive/addon.xml")
publish([out])
