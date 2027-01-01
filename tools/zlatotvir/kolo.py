"""Безшовне коло «вперед і назад» зі спокійної частини відео, на краях рух м'яко сповільнюється.
python3 kolo.py <відео> <вихід.mp4> <від, с> <до, с> [з якої секунди почати]"""
import sys, subprocess, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
a, b = (int(float(x)*24) for x in sys.argv[3:5]); H, W = F[0].shape[:2]; L = b - a; N = round(L*2.5)
S = round(N*np.arccos(1 - 2*(float(sys.argv[5])*24 - a)/L)/(2*np.pi)) if len(sys.argv) > 5 else 0
w = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "23", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", sys.argv[2]], stdin=subprocess.PIPE)
for i in range(N):
    p = a + L*(.5 - .5*np.cos(2*np.pi*(i+S)/N)); k = int(p); t = p - k
    w.stdin.write(cv2.addWeighted(F[k], 1-t, F[min(k+1, len(F)-1)], t, 0).tobytes())
w.stdin.close(); w.wait()
