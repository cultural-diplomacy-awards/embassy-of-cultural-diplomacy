"""Відео «Тут засяє вона»: арка стоїть на місці (наближення камери вирівняно), кінець тане в сяйві й переходить у початок.
python3 arka_video.py <відео 720x1280> <arka.mp4>"""
import sys, subprocess, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
n = len(F); H, W = F[0].shape[:2]; sf = cv2.SIFT_create(4000)
def feat(f):
    m = np.full((H, W), 255, np.uint8); m[780:] = 0; m[250:780, 200:520] = 0       # без силуету й підлоги
    return sf.detectAndCompute(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), m)
kr, dr = feat(F[-1]); P = []; I = list(range(0, n, 6)) + [n-1]
for i in I:
    k, d = feat(F[i]); g = [a for a, b in cv2.BFMatcher().knnMatch(d, dr, 2) if a.distance < .72*b.distance]
    M, inl = cv2.estimateAffinePartial2D(np.float32([k[a.queryIdx].pt for a in g]), np.float32([kr[a.trainIdx].pt for a in g]), ransacReprojThreshold=4)
    P.append((np.hypot(M[0, 0], M[1, 0]), M[0, 2], M[1, 2]))
P = np.array(P); print(P[[0, len(P)//2, -1]].round(3))
q = [np.poly1d(np.polyfit(I, P[:, j], 5)) for j in range(3)]
A = [cv2.warpAffine(F[i], np.float32([[q[0](i), 0, q[1](i)], [0, q[0](i), q[2](i)]]), (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) for i in range(n)]
X = 34; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
g = np.exp(-(((xx-W/2)/150)**2 + ((yy-520)/250)**2)**1.4)[..., None] * np.array([150, 215, 255], np.float32) * .8
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "24", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
N = n - X
for i in range(N):
    j = i + X
    if j < n - X: f = A[j]
    else: k = j - (n - X); a = (k+1)/(X+1); a = a*a*(3-2*a); f = A[j]*(1-a) + A[k]*a
    t = min(abs(i - (N - X/2)), abs(i + X/2)); m = np.cos(min(1, t/(X*.9))*np.pi/2)**2
    f = 255 - (255 - f) * (1 - g*m/255); w.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait()
