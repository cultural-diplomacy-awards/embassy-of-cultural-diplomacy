"""Відео рубрики «Подіум»: безшовне коло. Крок у кінці збігається з кроком на початку, перехід — у золотому спалаху світла.
python3 podium_video.py <відео 720x1280> <podium.mp4>"""
import sys, subprocess, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
S = [cv2.GaussianBlur(cv2.resize(f[300:1180, 220:520], None, fx=.25, fy=.25), (0, 0), 1.5).astype(np.float32) for f in F]
X = 26; n = len(F)
d, s, e = min((np.mean([np.abs(S[s+k] - S[e+k]).mean() for k in range(0, X, 5)]), s, e) for s in range(0, 30) for e in range(n-40, n-X+1))
print(d, s, e)
H, W = F[0].shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
g = np.exp(-(((xx-W/2)/(W*.55))**2 + ((yy-H*.40)/(H*.34))**2))[..., None] * np.array([120, 200, 255], np.float32) * .62
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "24", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
N = e - s
for i in range(N):                      # i=0 одразу після переходу: перший кадр яскравий і чіткий
    j = s + X + i; f = F[j].astype(np.float32) if j < e else None
    if f is None:
        k = j - e; a = (k + 1) / (X + 1); a = a*a*(3-2*a); f = F[e+k]*(1-a) + F[s+k]*a
    t = min(abs(i - (N - X/2)), abs(i + X/2)); m = max(0, np.cos(min(1, t/(X*.95))*np.pi/2))**2
    f = 255 - (255 - f) * (1 - g*m/255); w.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait()
