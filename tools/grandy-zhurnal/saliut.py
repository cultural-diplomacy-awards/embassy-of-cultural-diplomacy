"""Обкладинка «Гранди Одеси» з салютами: відео власника -> img/cover.mp4 + cover.jpg.
Літери на намальованому в відео Ордені спотворені, тому поверх нього стоїть справжній Орден (img/order.webp), камінь мерехтить.
Коло починається з найпишнішого салюту (START), кадри на стику збігаються.
python3 tools/grandy-zhurnal/saliut.py <відео.mp4>"""
import sys, subprocess, numpy as np, cv2
from PIL import Image
J = "zhurnal-grandy-odesy/img/"; START = 186; W, H = 900, 1600; K = W / 720
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
o = np.array(Image.open(J + "order.webp").convert("RGBA")).astype(np.float32)
s = 285 / 977 * K; cx, cy = 358.8 * K, 232.8 * K
n = round(1100 * s); o[..., :3] *= o[..., 3:] / 255; o = cv2.resize(o, (n, n), interpolation=cv2.INTER_AREA)
x, y = round(cx - 550 * s), round(cy - 546 * s)
A = np.zeros((H, W), np.float32); C = np.zeros((H, W, 3), np.float32); A[y:y+n, x:x+n] = o[..., 3] / 255; C[y:y+n, x:x+n] = o[..., 2::-1]
m = (A > .3).astype(np.uint8); q, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, q, -1, 1, -1)
m = cv2.dilate(m, np.ones((15, 15), np.uint8)); keep = 1 - m.astype(np.float32); soft = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.5)[..., None]
dx, dy = x + 548 * s, y + 308 * s; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = np.abs(xx - dx), np.abs(yy - dy)
glint = np.exp(-X / 13 - Y / 1.3) + np.exp(-Y / 13 - X / 1.3) + .7 * np.exp(-(X**2 + Y**2) / 18)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryslow", "-crf", "27", "-maxrate", "3800k", "-bufsize", "7600k", "-pix_fmt", "yuv420p", "-movflags", "+faststart", J + "cover.mp4"], stdin=subprocess.PIPE)
for i in range(len(F)):
    f = cv2.resize(F[(START + i) % len(F)], (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    den = cv2.GaussianBlur(keep, (0, 0), 30) + 1e-4; bg = cv2.GaussianBlur(f * keep[..., None], (0, 0), 30) / den[..., None] * .8
    f = f * (1 - soft) + bg * soft; f = f * (1 - A[..., None]) + C
    g = max(0, np.sin(2 * np.pi * i / len(F) * 5)) ** 3; f += glint[..., None] * 255 * g * np.array([1, .97, .9])
    f = np.clip(f, 0, 255).astype(np.uint8); p.stdin.write(f.tobytes())
    if i == 0: cv2.imwrite(J + "cover.jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 86, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
p.stdin.close(); p.wait()
