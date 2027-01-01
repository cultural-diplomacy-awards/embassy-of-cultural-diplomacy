"""Мікеланджело в образі Геракліта (Рафаель, «Афінська школа») -> zlatotvir/img/mikel.jpg; мармур (скульптура Одеської опери) -> marmur.jpg
python3 tools/zlatotvir/mikel.py"""
from PIL import Image, ImageFilter, ImageEnhance
import numpy as np
a = Image.open("kulturna-dyplomatiia/img/athens-live.jpg").convert("RGB").crop((60, 1120, 560, 1820))
W, H = 1080, 1920; k = W / 500; a = a.resize((W, round(700 * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(5, 70, 2))
a = ImageEnhance.Color(a).enhance(1.12); I = Image.new("RGB", (W, H)); I.paste(a, (0, 0)); I.paste(a.transpose(Image.FLIP_TOP_BOTTOM), (0, a.height))
q = np.asarray(I).astype(np.float32); y = np.arange(H)[:, None, None] / H; n = np.random.default_rng(3).normal(0, 4, (H, W, 1))
x = np.abs(np.arange(W)[None, :, None] / W - .5) * 2; v = 1 - .28 * x ** 3; d = np.clip((y - .62) / .2, 0, 1)
q = (q + n) * v * (1 - d) + np.array([6, 14, 52]) * d; Image.fromarray(np.clip(q, 0, 255).astype(np.uint8)).save("zlatotvir/img/mikel.jpg", quality=86)
b = Image.open("zhurnal-grandy-odesy/img/f-muzy-opera.jpg").convert("RGB"); w, h = b.size; c = int(h * .5625); b = b.crop((int(w * .47), 0, int(w * .47) + c, h)).resize((1080, 1920), Image.LANCZOS); ImageEnhance.Brightness(b).enhance(.94).save("zlatotvir/img/marmur.jpg", quality=86)
