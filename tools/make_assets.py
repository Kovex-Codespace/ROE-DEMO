#!/usr/bin/env python3
"""Generate roe-demo assets: 4 star sprite frames (PNG) and hit.wav.

Binary assets are generated, not stored, so run this once after cloning:
    python3 tools/make_assets.py
Only the Python standard library is used.
"""
import math
import struct
import wave
import zlib
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "Assets"


def png_rgba(width, height, pixels):
    raw = b"".join(
        b"\x00" + b"".join(struct.pack("4B", *pixels[y * width + x])
                            for x in range(width))
        for y in range(height))

    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))

    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw))
            + chunk(b"IEND", b""))


def star_frame(size, rotation, color):
    pixels = []
    cx = cy = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            dx, dy = x - cx, y - cy
            r = math.hypot(dx, dy)
            angle = math.atan2(dy, dx) + rotation
            # 5-point star radius: outer/inner alternate by angle.
            sector = (angle % (2 * math.pi / 5)) / (2 * math.pi / 5)
            edge = size * 0.48 * (1 - 0.55 * abs(sector - 0.5) * 2)
            pixels.append(color if r <= edge else (0, 0, 0, 0))
    return png_rgba(size, size, pixels)


def main():
    ASSETS.mkdir(exist_ok=True)
    colors = [(255, 210, 40, 255), (255, 170, 30, 255),
              (255, 230, 90, 255), (255, 150, 20, 255)]
    for i, color in enumerate(colors, start=1):
        path = ASSETS / f"star{i}.png"
        path.write_bytes(star_frame(64, i * math.pi / 10, color))
        print("wrote", path)
    wav_path = ASSETS / "hit.wav"
    with wave.open(str(wav_path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(44100)
        frames = b"".join(
            struct.pack("<h", int(12000 * math.sin(2 * math.pi * 660 * t / 44100)
                                  * (1 - t / 4410)))
            for t in range(4410))  # 0.1 second blip
        out.writeframes(frames)
    print("wrote", wav_path)


if __name__ == "__main__":
    main()
