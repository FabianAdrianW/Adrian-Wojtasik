"""Górny fragment każdej pełnej strony (img/real/*-cala.webp): pojawia się od razu, zanim doczyta się cała strona.
Uruchom po podmianie zrzutów *-cala.webp, potem build/gen_v6.py i build/build.py."""
import glob, json, os
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
size = {}
for f in sorted(glob.glob("img/real/*-cala.webp")):
    k = os.path.basename(f)[:-len("-cala.webp")]
    im = Image.open(f).convert("RGB"); size[k] = im.size
    top = im.crop((0, 0, im.width, min(im.height, round(im.width * 1.5))))
    top.resize((1200, round(top.height * 1200 / top.width)), Image.LANCZOS).save(f"img/real/{k}-gora.webp", quality=74, method=6)
    top.resize((720, round(top.height * 720 / top.width)), Image.LANCZOS).save(f"img/real/{k}-gora-s.webp", quality=70, method=6)
    print(k, im.size, os.path.getsize(f"img/real/{k}-gora.webp") // 1024, os.path.getsize(f"img/real/{k}-gora-s.webp") // 1024, "KB")
json.dump(size, open("img/real/cala.json", "w"), indent=1)
