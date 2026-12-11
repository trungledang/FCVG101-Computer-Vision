"""Download public inputs; acquire DeepFashion and trained weights separately."""
from pathlib import Path
import urllib.request
import json
import zipfile
import shutil

ROOT = Path(__file__).resolve().parents[1]
REVISION = "3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268"
jobs = [
    (f"https://huggingface.co/openai/clip-vit-base-patch32/resolve/{REVISION}/{name}",
     ROOT / "resources/clip-vit-base-patch32" / name)
    for name in ["config.json", "pytorch_model.bin"]
]
jobs += [
    (f"https://raw.githubusercontent.com/opencv/opencv/4.x/samples/data/{name}",
     ROOT / "resources/task3" / name)
    for name in ["left01.jpg", "left02.jpg", "left03.jpg", "left04.jpg", "left05.jpg",
                 "left06.jpg", "left07.jpg", "left08.jpg", "left09.jpg", "left11.jpg",
                 "left12.jpg", "left13.jpg", "left14.jpg", "vtest.avi"]
]
for url, target in jobs:
    if target.exists() and target.stat().st_size > 1000:
        print("Present:", target.relative_to(ROOT))
        continue
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".part")
    print("Downloading:", target.name, flush=True)
    with urllib.request.urlopen(url,timeout=120) as response, temporary.open("wb") as handle:
        shutil.copyfileobj(response,handle)
    temporary.replace(target)
manifest=json.loads((ROOT/"results_manifest.json").read_text())
if not all((ROOT/"results_v1"/name).exists() for name in manifest["files"]):
    url=json.loads((ROOT/"resource_links.json").read_text())["trained_model_resource_url"]
    if not url:
        raise RuntimeError("Add the trained-model resource URL or extract the supplied local ZIP.")
    bundle=ROOT/"FCVG101_model_resources.zip"
    print("Downloading recorded adaptations and rankings",flush=True)
    with urllib.request.urlopen(url,timeout=120) as response, bundle.open("wb") as handle:
        shutil.copyfileobj(response,handle)
    with zipfile.ZipFile(bundle) as archive:
        for member in archive.infolist():
            destination=(ROOT/member.filename).resolve()
            if not destination.is_relative_to(ROOT):
                raise ValueError("Archive path leaves project folder")
        archive.extractall(ROOT)
print("Resources ready. Acquire DeepFashion separately as described in README.")
