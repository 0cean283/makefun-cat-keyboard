import os, zlib, struct, math, random

W = H = 1024
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i+3] = bytes(c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, c)

def tri(p1, p2, p3, c):
    xs = [p1[0], p2[0], p3[0]]; ys = [p1[1], p2[1], p3[1]]
    for y in range(min(ys), max(ys) + 1):
        for x in range(min(xs), max(xs) + 1):
            d = (p2[1] - p3[1]) * (p1[0] - p3[0]) + (p3[0] - p2[0]) * (p1[1] - p3[1])
            if d == 0: continue
            a = ((p2[1] - p3[1]) * (x - p3[0]) + (p3[0] - p2[0]) * (y - p3[1])) / d
            b = ((p3[1] - p1[1]) * (x - p3[0]) + (p1[0] - p3[0]) * (y - p3[1])) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                set_px(x, y, c)

def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = int(x0 + (x1 - x0) * s / steps); y = int(y0 + (y1 - y0) * s / steps)
        ellipse(x, y, w, w, c)

# background: warm room wall + desk
for y in range(H):
    t = y / H
    c = (int(38 + 30 * t), int(34 + 22 * t), int(58 + 20 * t))
    rect(0, y, W, y + 1, c)
rect(0, 800, W, H, (92, 62, 44))
rect(0, 800, W, 816, (120, 84, 56))

# monitor with glowing gibberish
rect(120, 90, 904, 560, (18, 20, 28))
rect(146, 116, 878, 534, (16, 42, 52))
random.seed(7)
glyph_colors = [(120, 255, 190), (140, 220, 255), (255, 230, 140)]
for row in range(9):
    y = 150 + row * 42
    x = 180
    while x < 820:
        gw = random.choice([14, 20, 26, 34])
        if random.random() > 0.18:
            rect(x, y, x + gw, y + 22, random.choice(glyph_colors))
        x += gw + 16
rect(470, 560, 554, 640, (18, 20, 28))
rect(370, 640, 654, 664, (18, 20, 28))

# keyboard
rect(150, 830, 874, 990, (30, 32, 42))
for r in range(3):
    for k in range(12):
        x = 176 + k * 58; y = 852 + r * 44
        rect(x, y, x + 46, y + 34, (74, 80, 100))
rect(330, 938, 694, 972, (74, 80, 100))

# cat body sitting on keyboard, close-up
orange = (238, 150, 62); dark = (196, 108, 38); cream = (255, 236, 205)
ellipse(512, 800, 250, 190, orange)          # body
ellipse(512, 830, 150, 130, cream)           # belly
# tail curling up side
for i in range(60):
    t = i / 59
    x = int(740 + 90 * math.sin(t * 2.2)); y = int(880 - 300 * t)
    ellipse(x, y, 34, 34, orange if i % 12 < 8 else dark)
# head
tri((330, 430), (380, 240), (470, 380), orange)   # left ear
tri((694, 430), (644, 240), (554, 380), orange)   # right ear
tri((362, 400), (392, 300), (440, 380), (255, 170, 170))
tri((662, 400), (632, 300), (584, 380), (255, 170, 170))
ellipse(512, 500, 230, 195, orange)
# forehead stripes
for dx in (-70, 0, 70):
    line(512 + dx, 330, 512 + dx, 390, dark, 9)
# innocent denying eyes: wide, looking sideways
ellipse(425, 500, 52, 62, (255, 255, 255))
ellipse(599, 500, 52, 62, (255, 255, 255))
ellipse(448, 505, 24, 34, (30, 30, 36))
ellipse(622, 505, 24, 34, (30, 30, 36))
ellipse(456, 492, 8, 10, (255, 255, 255))
ellipse(630, 492, 8, 10, (255, 255, 255))
# raised brows
line(375, 425, 470, 405, dark, 8)
line(649, 425, 554, 405, dark, 8)
# muzzle, nose, small "who, me?" mouth
ellipse(512, 600, 105, 70, cream)
tri((488, 565), (536, 565), (512, 592), (232, 110, 130))
line(512, 592, 512, 612, dark, 5)
ellipse(478, 618, 34, 16, cream); ellipse(546, 618, 34, 16, cream)
line(448, 612, 478, 630, dark, 5); line(576, 612, 546, 630, dark, 5)
# whiskers
for dy in (-18, 0, 18):
    line(400, 590 + dy, 250, 575 + dy * 2, (240, 240, 240), 4)
    line(624, 590 + dy, 774, 575 + dy * 2, (240, 240, 240), 4)
# paw planted on keys (the crime scene)
ellipse(330, 900, 95, 62, orange)
for dx in (-48, -16, 16, 48):
    ellipse(330 + dx, 862, 20, 26, cream)
ellipse(694, 900, 95, 62, orange)
for dx in (-48, -16, 16, 48):
    ellipse(694 + dx, 862, 20, 26, cream)
# pressed key glow under paw
rect(282, 928, 378, 962, (255, 210, 90))

def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)

raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.png"), "wb") as f:
    f.write(png)
