"""«Серце», сторінка 19: замість сердечок на пінці — круглі кільця крему. Пара й пелюстки лишаються.
python3 kava_bez_sertsia.py <sertse.mp4> <вихід.mp4> <вихід.jpg>"""
import sys, subprocess, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
F = np.array(F); H, W = F.shape[1:3]
for cx, cy, ax, ay in [(228.3, 1012, 39.5, 10.6), (503.5, 1017.3, 39, 10.8)]:   # поверхня кави в обох чашках
    x0, x1, y0, y1 = int(cx-ax-6), int(cx+ax+7), int(cy-ay-5), int(cy+ay+6)
    Z = F[:, y0:y1, x0:x1].astype(np.float32); M = np.median(Z, 0)
    yy, xx = np.mgrid[y0:y1, x0:x1]; r = np.hypot((xx-cx)/ax, (yy-cy)/ay)
    q = np.linspace(0, 1, 14); w = np.exp(-((r[..., None]-q)/.07)**2)*(r < 1.02)[..., None]
    prof = np.array([(M*w[..., k:k+1]).sum((0, 1))/w[..., k].sum() for k in range(14)])
    # кругла біла пляма, навколо кільце кави й тонке світле кільце
    t = np.clip(r + .012*np.sin(3*np.arctan2(yy-cy, xx-cx)), 0, 1)
    G = np.stack([np.interp(t, q, prof[:, k]) for k in range(3)], -1); G += (9*np.exp(-((t-.62)/.07)**2) - 9*np.exp(-((t-.48)/.06)**2))[..., None]
    a = np.clip((.93-r)/.12, 0, 1)[..., None]
    F[:, y0:y1, x0:x1] = np.clip(Z + a*(G-M), 0, 255).astype(np.uint8)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "21", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
p.stdin.write(F.tobytes()); p.stdin.close(); p.wait()
cv2.imwrite(sys.argv[3], F[0], [cv2.IMWRITE_JPEG_QUALITY, 86])
