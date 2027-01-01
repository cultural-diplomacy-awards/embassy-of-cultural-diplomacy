"""Те саме чисте коло «Афінської школи» для інших місць: квадрат ath-live (сайт, альманах, журнали) і ціла картина ath-full.
python3 tools/kulturna/afiny_inshi.py (з кореня сховища)"""
import subprocess, shutil, cv2, numpy as np
c = cv2.VideoCapture("tools/kulturna/ath-src.mp4"); F = []
while len(F) < 118: F.append(c.read()[1])
G = "grandy-odesy/"; B = cv2.imread(G + "ath-full.jpg").astype(np.float32); H, W = B.shape[:2]
k = .6316/1.5723; M = np.float64([[k, 0, (274.786+544.27)/1.5717], [0, k, 672.4/1.5729]])
m = np.zeros((720, 720), np.float32); m[40:-40, 40:-40] = 1
m = cv2.warpAffine(cv2.GaussianBlur(m, (0, 0), 14), M, (W, H))[..., None]
w = lambda f: cv2.warpAffine(cv2.GaussianBlur(f, (0, 0), .8), M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)
q = m[..., 0] > .99; d = B[q].mean(0) - w(F[0])[q].mean(0); print("тон", d)
def enc(o, W, H): return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "22", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", o], stdin=subprocess.PIPE)
a, b = enc(G + "ath-live.mp4", 720, 720), enc(G + "ath-full.mp4", W, H); L = 100; N = 230
for i in range(N):
    p = 16 + L*(.5 - .5*np.cos(2*np.pi*i/N + .35)); j = int(p); f = cv2.addWeighted(F[j], 1-p+j, F[j+1], p-j, 0)
    g = np.clip(B*(1-m) + (w(f)+d)*m, 0, 255).astype(np.uint8)
    if i == 0: cv2.imwrite(G + "ath-live.jpg", f, [1, 90]); first = g
    a.stdin.write(f.tobytes()); b.stdin.write(g.tobytes())
for x in (a, b): x.stdin.close(); x.wait()
cv2.imwrite(G + "ath-full.jpg", first, [1, 90])
for e in ("mp4", "jpg"): shutil.copy(G + "ath-live." + e, "zhurnal-grandy-odesy/img/ath." + e)
