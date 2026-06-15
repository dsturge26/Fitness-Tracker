#!/usr/bin/env python3
"""Generate PWA icons (no external deps). A gradient rounded square + white check."""
import struct, zlib, math

def lerp(a, b, t): return a + (b - a) * t

def make(size, pad_ratio, fname):
    # palette (matches app theme)
    top = (110, 168, 254)    # accent blue
    bot = (139, 123, 251)    # accent purple
    W = H = size
    px = bytearray()
    inset = int(size * pad_ratio)            # padding for maskable safe zone
    box = size - inset * 2
    radius = box * 0.28
    # checkmark geometry (relative to box)
    def in_round_rect(x, y):
        x0, y0, x1, y1 = inset, inset, inset + box, inset + box
        if x < x0 or x > x1 or y < y0 or y > y1: return False
        cx = min(max(x, x0 + radius), x1 - radius)
        cy = min(max(y, y0 + radius), y1 - radius)
        return (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2

    # check stroke as two segments, thickness scales with size
    thick = box * 0.085
    p1 = (inset + box * 0.30, inset + box * 0.54)
    p2 = (inset + box * 0.44, inset + box * 0.68)
    p3 = (inset + box * 0.72, inset + box * 0.36)
    def dist_seg(px_, py_, a, b):
        ax, ay = a; bx, by = b
        dx, dy = bx - ax, by - ay
        L2 = dx * dx + dy * dy
        if L2 == 0: return math.hypot(px_ - ax, py_ - ay)
        t = max(0, min(1, ((px_ - ax) * dx + (py_ - ay) * dy) / L2))
        return math.hypot(px_ - (ax + t * dx), py_ - (ay + t * dy))

    for y in range(H):
        px.append(0)  # PNG filter type 0 per row
        for x in range(W):
            t = (x + y) / (2.0 * size)
            r = int(lerp(top[0], bot[0], t))
            g = int(lerp(top[1], bot[1], t))
            b = int(lerp(top[2], bot[2], t))
            a = 0
            if in_round_rect(x + 0.5, y + 0.5):
                a = 255
                d = min(dist_seg(x, y, p1, p2), dist_seg(x, y, p2, p3))
                edge = thick / 2
                if d <= edge:
                    # white check, soft anti-aliased edge
                    blend = max(0.0, min(1.0, (edge - d) / 1.6))
                    r = int(lerp(r, 255, blend)); g = int(lerp(g, 255, blend)); b = int(lerp(b, 255, blend))
            px.extend((r, g, b, a))

    raw = bytes(px)
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0)  # 8-bit RGBA
    idat = zlib.compress(raw, 9)
    png = sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")
    with open(fname, "wb") as f:
        f.write(png)
    print("wrote", fname, size, "px")

make(192, 0.10, "icon-192.png")
make(512, 0.10, "icon-512.png")
make(512, 0.18, "icon-512-maskable.png")  # extra padding for maskable safe zone
