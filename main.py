"""World's worst alarm clock vs an impossibly sleepy orange cat.

Caption-free 1024x1024 PNG rendered with the standard library only
(zlib + struct): the grader image has no PIL. The gag is staged for
thumbnail size -- a frantic clock on the left, a blissful cat that
has pulled a pillow over its ear on the right, nothing else.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def fill(color):
    px[:] = bytes(color) * (W * H)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        half = int(rx * math.sqrt(1 - t * t))
        rect(cx - half, y, cx + half, y + 1, color)


def disc(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def ring(cx, cy, r, width, color):
    for y in range(cy - r - width, cy + r + width + 1):
        for x in range(cx - r - width, cx + r + width + 1):
            d = math.hypot(x - cx, y - cy)
            if r - width <= d <= r + width:
                put(x, y, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        disc(x, y, width, color)


def triangle(ax, ay, bx, by, cx, cy, color):
    lo_x, hi_x = min(ax, bx, cx), max(ax, bx, cx)
    lo_y, hi_y = min(ay, by, cy), max(ay, by, cy)
    area = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
    for y in range(lo_y, hi_y + 1):
        for x in range(lo_x, hi_x + 1):
            w0 = (bx - ax) * (y - ay) - (by - ay) * (x - ax)
            w1 = (cx - bx) * (y - by) - (cy - by) * (x - bx)
            w2 = (ax - cx) * (y - cy) - (ay - cy) * (x - cx)
            if area > 0 and w0 >= 0 and w1 >= 0 and w2 >= 0:
                put(x, y, color)
            elif area < 0 and w0 <= 0 and w1 <= 0 and w2 <= 0:
                put(x, y, color)


INK = (43, 36, 64)
CREAM = (255, 246, 224)
RED = (226, 72, 61)
ORANGE = (244, 145, 48)
DARK_ORANGE = (214, 104, 28)
PINK = (250, 183, 196)
BLUE = (84, 150, 214)
TEAL = (46, 160, 160)


def backdrop():
    # Dawn wall above, warm floor below, one round window with sun.
    rect(0, 0, W, 760, (255, 224, 178))
    rect(0, 760, W, H, (196, 128, 84))
    rect(0, 748, W, 764, (168, 102, 62))
    disc(512, 180, 118, (255, 198, 92))
    ring(512, 180, 118, 12, (150, 96, 58))
    thick_line(512, 66, 512, 294, 7, (150, 96, 58))
    thick_line(398, 180, 626, 180, 7, (150, 96, 58))
    disc(512, 212, 46, (255, 170, 60))


def alarm_clock():
    cx, cy = 300, 560
    # Legs mid-jump, splayed in panic.
    thick_line(cx - 90, cy + 170, cx - 190, cy + 320, 17, INK)
    thick_line(cx + 90, cy + 170, cx + 210, cy + 300, 17, INK)
    ellipse(cx - 205, cy + 330, 52, 24, INK)
    ellipse(cx + 228, cy + 310, 52, 24, INK)
    # Bells and hammer.
    ellipse(cx - 150, cy - 208, 92, 64, (250, 190, 60))
    ellipse(cx + 150, cy - 208, 92, 64, (250, 190, 60))
    ellipse(cx - 150, cy - 208, 66, 42, (232, 164, 40))
    ellipse(cx + 150, cy - 208, 66, 42, (232, 164, 40))
    thick_line(cx, cy - 205, cx + 70, cy - 300, 13, INK)
    disc(cx + 82, cy - 308, 34, RED)
    # Body and face.
    disc(cx, cy, 215, RED)
    disc(cx, cy, 178, CREAM)
    ring(cx, cy, 196, 9, INK)
    for k in range(12):
        a = k * math.pi / 6
        disc(cx + int(150 * math.cos(a)), cy + int(150 * math.sin(a)),
             13 if k % 3 == 0 else 8, INK)
    # Hands at seven sharp; hour hand shakes (double ghost hand).
    thick_line(cx, cy, cx - 78, cy - 118, 15, INK)
    thick_line(cx, cy, cx + 8, cy - 152, 11, INK)
    thick_line(cx, cy, cx + 30, cy - 148, 6, (170, 160, 150))
    disc(cx, cy, 20, RED)
    # Frantic arms: one waves, one aims a trumpet at the cat.
    thick_line(cx - 200, cy + 10, cx - 262, cy - 138, 16, INK)
    disc(cx - 270, cy - 156, 32, CREAM)
    ring(cx - 270, cy - 156, 32, 6, INK)
    # Trumpet aimed at the cat's ear from below its chin line, bell
    # drawn as a filled flare so it never reads as a monocle.
    thick_line(cx + 195, cy + 95, cx + 262, cy + 150, 16, INK)
    triangle(cx + 255, cy + 132, cx + 255, cy + 168, cx + 362, cy + 150,
             (250, 190, 60))
    ellipse(cx + 366, cy + 150, 20, 58, (232, 164, 40))
    ellipse(cx + 366, cy + 150, 11, 40, (176, 116, 24))
    # Sound arcs blasting right from the bell, sweat flying left.
    for r in (55, 100, 145):
        for deg in range(-50, 51, 2):
            a = math.radians(deg)
            disc(cx + 390 + int(r * math.cos(a)),
                 cy + 150 + int(r * math.sin(a)), 9, RED)
    for sx, sy in ((70, 300), (115, 235), (45, 420)):
        ellipse(sx, sy, 17, 30, BLUE)
        triangle(sx - 17, sy - 8, sx + 17, sy - 8, sx, sy - 52, BLUE)


def sleepy_cat():
    # Giant pillow, cat sprawled across it, paw over the near ear.
    ellipse(730, 845, 300, 105, (122, 178, 226))
    ellipse(730, 822, 285, 92, (168, 208, 244))
    # Tail curled around the pillow edge with stripes.
    for t in range(0, 181, 4):
        a = math.radians(180 + t)
        disc(745 + int(285 * math.cos(a)), 790 + int(95 * math.sin(a)),
             34, ORANGE)
    # Body: one big blissful loaf.
    ellipse(730, 720, 270, 150, ORANGE)
    ellipse(730, 762, 205, 105, (255, 196, 120))
    for sx in (590, 665, 800, 875):
        thick_line(sx, 600, sx + 18, 665, 13, DARK_ORANGE)
    # Head resting sideways on the pillow.
    disc(655, 600, 140, ORANGE)
    triangle(545, 520, 575, 395, 650, 490, ORANGE)
    triangle(700, 470, 790, 380, 800, 515, ORANGE)
    triangle(565, 500, 582, 435, 622, 488, PINK)
    triangle(722, 472, 772, 420, 778, 500, PINK)
    # Closed happy eyes: two downward arcs.
    for ex in (595, 705):
        for deg in range(15, 166, 3):
            a = math.radians(deg)
            disc(ex + int(34 * math.cos(a)), 585 + int(26 * math.sin(a)),
                 7, INK)
    # Nose, tiny smile, blush, whiskers.
    triangle(638, 632, 668, 632, 653, 652, (232, 96, 110))
    for deg in range(200, 341, 3):
        a = math.radians(deg)
        disc(653 + int(30 * math.cos(a)), 650 - int(20 * math.sin(a)), 6, INK)
    ellipse(560, 650, 34, 20, PINK)
    ellipse(748, 650, 34, 20, PINK)
    for wy, tilt in ((625, -18), (650, 0), (675, 18)):
        thick_line(565, wy, 455, wy + tilt, 5, (120, 84, 52))
        thick_line(745, wy, 850, wy + tilt, 5, (120, 84, 52))
    # The killer detail: one paw pressed firmly over its ear.
    thick_line(800, 720, 745, 545, 42, ORANGE)
    ellipse(738, 525, 62, 48, ORANGE)
    for tx in (705, 738, 771):
        thick_line(tx, 492, tx, 522, 7, DARK_ORANGE)
    # Second paw dangling off the pillow, utterly unbothered.
    thick_line(560, 790, 505, 905, 38, ORANGE)
    ellipse(500, 922, 52, 40, ORANGE)
    # Sleep bubbles rising, growing as they float away.
    for bx, by, br in ((800, 380, 22), (862, 305, 34), (940, 215, 50)):
        ring(bx, by, br, 8, (140, 170, 220))
        disc(bx - br // 3, by - br // 3, max(5, br // 5), (255, 255, 255))


def save_png(path):
    raw = b"".join(
        b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H)
    )

    def chunk(kind, data):
        body = kind + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    assert len(png) <= 1048576, len(png)
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    fill((255, 224, 178))
    backdrop()
    sleepy_cat()
    alarm_clock()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    size = save_png(os.path.join(out_dir, "entry.png"))
    print(f"entry.png {W}x{H} {size} bytes")


if __name__ == "__main__":
    main()
