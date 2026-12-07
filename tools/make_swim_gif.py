#!/usr/bin/env python3
"""Concept animation: the Crush CAD render (images/crush_side.png) gliding through a stylised underwater scene.
This is NOT footage: Crush was never built. Writes images/crush_swim_concept.gif (+ .mp4), a seamless 6 s loop.
usage: python3 tools/make_swim_gif.py"""
import os, subprocess, cv2, numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W, H, FPS, T = 640, 360, 12, 72                     # 72 frames = 6 s loop
rng = np.random.default_rng(7)

# --- robot cutout: dark hull + saturated (blue/orange) parts, small enclosed holes (window) filled ---
im = cv2.imread(os.path.join(ROOT, "images/crush_side.png"))
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
m = ((g < 75) | ((hsv[..., 1] > 90) & (hsv[..., 2] > 60))).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); mask = np.zeros_like(m)
for i, c in enumerate(cs):
    if hier[0][i][3] == -1 and cv2.contourArea(c) > 1500: cv2.drawContours(mask, [c], -1, 255, -1)
for i, c in enumerate(cs):   # big holes low in the image are the gap under the hull, not part of the robot
    if hier[0][i][3] != -1 and cv2.contourArea(c) > 3000 and sum(cv2.boundingRect(c)[1::2]) > 400:
        cv2.drawContours(mask, [c], -1, 0, -1)
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
x0, y0, bw, bh = cv2.boundingRect(mask); im, mask = im[y0:y0 + bh, x0:x0 + bw], mask[y0:y0 + bh, x0:x0 + bw]
RW = 340; RH = int(bh * RW / bw)
rob = cv2.resize(im, (RW, RH), interpolation=cv2.INTER_AREA).astype(np.float32)
ra = cv2.GaussianBlur(cv2.resize(mask, (RW, RH), interpolation=cv2.INTER_AREA), (0, 0), 0.8).astype(np.float32) / 255
water = np.array([150, 105, 30], np.float32)          # BGR haze colour
rob = 255 * (rob / 255) ** 0.8                       # lift the black hull a little
rob = rob * 0.8 + water * 0.2                         # underwater tint
thrusters = [(0.115 * RW, 0.47 * RH), (0.50 * RW, 0.55 * RH)]   # bubble sources (left thruster, front thruster), sprite px

# --- static background: depth gradient ---
yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
bg = (np.array([190, 150, 45], np.float32) * (1 - yy) + np.array([70, 35, 8], np.float32) * yy) * np.ones((1, W, 1), np.float32)
xs = np.arange(W, dtype=np.float32)

# periodic elements (all return to their start after T frames -> seamless loop)
P = 55; parts = np.c_[rng.uniform(0, W, P), rng.uniform(0, H * 0.85, P), rng.uniform(0.5, 1.8, P), rng.integers(1, 3, P)]
NB = 26; bub = np.c_[rng.uniform(0, 1, NB), rng.integers(0, 2, NB), rng.uniform(2, 5, NB), rng.uniform(-6, 6, NB)]
rays = [(rng.uniform(0, W), rng.uniform(25, 70), rng.uniform(0, 2 * np.pi)) for _ in range(6)]

def frame(t):
    ph = t / T; f = bg.copy()
    for rx, rw, rp in rays:                          # slanted god rays, flickering
        d = (xs[None, :] - (rx + 0.45 * np.arange(H)[:, None])) / rw
        f += (np.exp(-d * d) * (1 - yy[..., 0]) * (0.10 + 0.06 * np.sin(2 * np.pi * ph + rp)) * 255)[..., None] * np.array([1, 1, 0.8])
    # seafloor dunes scrolling left by exactly one wavelength per loop
    sx = xs + ph * 320
    fl = H - 38 - 10 * np.sin(2 * np.pi * sx / 320) - 5 * np.sin(2 * np.pi * sx / 160 + 1)
    floor = (np.arange(H)[:, None] > fl[None, :])
    f[floor] = f[floor] * 0.45 + np.array([60, 85, 95], np.float32) * 0.55
    for x, y, s, r in parts:                          # marine snow drifting left: W px per loop * speed class
        px = int((x - ph * W * (1 if s < 1.2 else 2)) % W); py = int(y + 4 * np.sin(2 * np.pi * ph + x))
        cv2.circle(f, (px, py), int(r), (185, 175, 150), -1, cv2.LINE_AA)
    # robot: gentle bob and pitch
    cx, cy = W * 0.5 + 6 * np.sin(2 * np.pi * ph), H * 0.47 + 9 * np.sin(2 * np.pi * ph + 0.6)
    M = cv2.getRotationMatrix2D((RW / 2, RH / 2), 1.8 * np.sin(2 * np.pi * ph + 1.2), 1.0)
    M[:, 2] += [cx - RW / 2, cy - RH / 2]
    spr = cv2.warpAffine(rob, M, (W, H)); a = cv2.warpAffine(ra, M, (W, H))[..., None]
    # soft shadow on the floor
    sh = np.zeros((H, W), np.float32); cv2.ellipse(sh, (int(cx), H - 30), (150, 10), 0, 0, 360, 1, -1)
    f *= (1 - 0.35 * cv2.GaussianBlur(sh, (0, 0), 9))[..., None]
    f = f * (1 - a) + spr * a
    for b0, src, r, dx in bub:                         # bubbles stream back from the thrusters and rise
        k = (ph + b0) % 1.0; sxp, syp = thrusters[int(src)]
        p = M @ np.array([sxp, syp, 1.0])
        bx = p[0] - k * 230 + dx * np.sin(6 * k); by = p[1] - k * 120 * (0.5 + 0.5 * k)
        if 0 <= bx < W and 0 <= by < H:
            al = (1 - k) * 0.8; rr = int(r * (0.6 + k))
            ov = f.copy(); cv2.circle(ov, (int(bx), int(by)), rr, (250, 240, 215), 1, cv2.LINE_AA)
            cv2.circle(ov, (int(bx - rr * 0.35), int(by - rr * 0.35)), max(1, rr // 3), (255, 255, 255), -1, cv2.LINE_AA)
            f = f * (1 - al) + ov * al
    v = 1 - 0.35 * (((xs[None, :] - W / 2) / (W / 2)) ** 2 + ((np.arange(H)[:, None] - H / 2) / (H / 2)) ** 2) / 2   # vignette
    f = np.clip(f * v[..., None], 0, 255).astype(np.uint8)
    cv2.putText(f, "CAD concept animation", (W - 186, H - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (235, 235, 235), 1, cv2.LINE_AA)
    return f

out = os.path.join(ROOT, "images/crush_swim_concept")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out + ".mp4"],
                       stdin=subprocess.PIPE)
for t in range(T): enc.stdin.write(frame(t).tobytes())
enc.stdin.close(); enc.wait()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + ".mp4", "-vf",
                "split[a][b];[a]palettegen=max_colors=160:stats_mode=full[p];[b][p]paletteuse=dither=bayer:bayer_scale=4",
                "-loop", "0", out + ".gif"], check=True)
print(out + ".gif")
