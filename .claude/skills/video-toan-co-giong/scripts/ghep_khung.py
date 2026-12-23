"""Ghép khung hình cuối mỗi đoạn thành lưới, để xem cả video bằng 1-2 ảnh.

Dùng: python3 ghep_khung.py video.mp4 khung.json ra.png
      python3 ghep_khung.py video.mp4 8.5,20,31.2 ra.png   (tự ghi mốc, tính bằng giây)
Quá 9 khung thì ra nhiều ảnh: ra.png, ra_2.png, ...
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

video, moc, ra = sys.argv[1], sys.argv[2], Path(sys.argv[3])
giay = json.loads(Path(moc).read_text()) if moc.endswith(".json") else [float(x) for x in moc.split(",")]

RONG, COT, MOI_ANH = 522, 3, 9  # 3 cột rộng khoảng 1568 px, cỡ lớn nhất không bị thu nhỏ khi xem

khung = []
with tempfile.TemporaryDirectory() as tam:
    for i, t in enumerate(giay, 1):
        tep = Path(tam) / f"{i}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(max(t - 0.15, 0)), "-i", video,
                        "-frames:v", "1", "-vf", f"scale={RONG}:-2", str(tep)], check=True)
        if not tep.exists():
            sys.exit(f"Không lấy được khung ở giây {t}: video ngắn hơn mốc này?")
        khung.append(Image.open(tep).convert("RGB"))

for so, dau in enumerate(range(0, len(khung), MOI_ANH), 1):
    nhom = khung[dau:dau + MOI_ANH]
    cao = nhom[0].height
    luoi = Image.new("RGB", (RONG * COT, cao * -(-len(nhom) // COT)), "gray")
    for i, anh in enumerate(nhom):
        x, y = RONG * (i % COT), cao * (i // COT)
        luoi.paste(anh, (x, y))
        ve = ImageDraw.Draw(luoi)
        ve.rectangle([x, y, x + RONG - 1, y + cao - 1], outline="gray")
        ve.text((x + 6, y + 4), str(dau + i + 1), fill="yellow")
    dich = ra if so == 1 else ra.with_stem(f"{ra.stem}_{so}")
    luoi.save(dich)
    print(dich)
