"""Generate .claude-plugin/icon.png (512x512) with the standard library only.

Mark: a 'D' monogram built on the 12x12 grid (bar + half ring) with three
agent nodes, cyan on deep navy, 2x2 supersampled.
"""
import math
import struct
import zlib
from pathlib import Path

N = 512
BG = (15, 23, 42)       # #0F172A
GRID = (30, 41, 59)     # #1E293B
FG = (34, 211, 238)     # #22D3EE
NODE = (248, 250, 252)  # #F8FAFC
U = N / 12              # one grid unit


def shade(x, y):
    # rounded-square background mask (radius 2 units)
    r = 2 * U
    cx = min(max(x, r), N - r)
    cy = min(max(y, r), N - r)
    if (x - cx) ** 2 + (y - cy) ** 2 > r * r:
        return None
    # nodes (agents) on the ring
    for ang in (-60, 0, 60):
        a = math.radians(ang)
        nx, ny = 5 * U + 3.25 * U * math.cos(a), 6 * U + 3.25 * U * math.sin(a)
        if (x - nx) ** 2 + (y - ny) ** 2 <= (0.75 * U) ** 2:
            return NODE
    # vertical bar of the D
    if 3 * U <= x <= 4.5 * U and 2 * U <= y <= 10 * U:
        return FG
    # top and bottom arms
    if 3 * U <= x <= 5 * U and (2 * U <= y <= 3.5 * U or 8.5 * U <= y <= 10 * U):
        return FG
    # half ring centred (5U, 6U), radii 2.5U..4U, right side only
    d = math.hypot(x - 5 * U, y - 6 * U)
    if x >= 5 * U and 2.5 * U <= d <= 4 * U:
        return FG
    # faint grid lines
    if (x % U) < 1.2 or (y % U) < 1.2:
        return GRID
    return BG


def render():
    rows = []
    offs = (0.25, 0.75)
    for py in range(N):
        row = bytearray([0])
        for px in range(N):
            acc = [0, 0, 0, 0]
            for oy in offs:
                for ox in offs:
                    c = shade(px + ox, py + oy)
                    if c is not None:
                        acc[0] += c[0]; acc[1] += c[1]; acc[2] += c[2]; acc[3] += 255
            if acc[3]:
                k = acc[3] / 255
                row += bytes((round(acc[0] / k), round(acc[1] / k), round(acc[2] / k), acc[3] // 4))
            else:
                row += b"\x00\x00\x00\x00"
        rows.append(bytes(row))
    return b"".join(rows)


def png(raw):
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", N, N, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / ".claude-plugin" / "icon.png"
    out.write_bytes(png(render()))
    print(out, out.stat().st_size, "bytes")
