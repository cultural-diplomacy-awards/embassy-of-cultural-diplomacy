"""«Серце»: прибирає дим над парою (фон береться з моментів, коли диму там немає), лишає пару над чашками, робить безшовне коло.
python3 sertse_video.py <відео 720x1280> <вихід.mp4>"""
import sys, subprocess, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
F = np.array(F); n, H, W = F.shape[:3]
# ділянка між головами й над ними
R = np.zeros((H, W), np.uint8); cv2.fillPoly(R, [np.array([[120, 180], [560, 180], [560, 500], [470, 528], [418, 560], [408, 700], [398, 790], [345, 800], [308, 770], [293, 645], [284, 585], [255, 553], [215, 546], [120, 532]])], 255)
R = cv2.GaussianBlur(R, (0, 0), 5).astype(np.float32) / 255
y0, y1, x0, x1 = 160, 820, 100, 580; Z = F[:, y0:y1, x0:x1]
P = np.empty(Z.shape[1:], np.float32)
for y in range(0, Z.shape[1], 60): P[y:y+60] = np.percentile(Z[:, y:y+60], 14, axis=0)
P = cv2.GaussianBlur(P, (0, 0), .7); r = R[y0:y1, x0:x1, None]
for i in range(n):
    f = Z[i].astype(np.float32); dd = f - P
    petal = ((dd[..., 2] - dd[..., 0] > 32) & (dd[..., 2] - dd[..., 1] > 32)).astype(np.uint8)   # пелюстка додає лише червоне, дим — усе разом
    petal = cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(petal, cv2.MORPH_OPEN, np.ones((3, 3))), np.ones((9, 9))).astype(np.float32), (0, 0), 1)[..., None]
    a = r * (1 - np.clip(petal, 0, 1)); Z[i] = np.clip(f * (1 - a) + P * a, 0, 255).astype(np.uint8)
S = [cv2.GaussianBlur(cv2.resize(f[520:1100], None, fx=.2, fy=.2), (0, 0), 1).astype(np.float32) for f in F]; X = 18
d, s, e = min((np.mean([np.abs(S[s+k]-S[e+k]).mean() for k in range(0, X, 4)]), s, e) for s in range(0, 40) for e in range(165, n-X))
print("різниця %.2f, від %.2f до %.2f с" % (d, s/24, e/24))
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "23", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
for i in range(s+X, e+X):
    f = F[i].astype(np.float32)
    if i >= e: k = i-e; t = (k+1)/(X+1); t = t*t*(3-2*t); f = f*(1-t) + F[s+k]*t
    w.stdin.write(f.astype(np.uint8).tobytes())
w.stdin.close(); w.wait()
