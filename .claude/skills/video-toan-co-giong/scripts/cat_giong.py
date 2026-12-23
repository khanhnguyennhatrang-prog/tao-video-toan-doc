"""Cắt một file giọng đọc thành từng đoạn theo khoảng nghỉ, ghi mốc câu vào moc.json."""

import argparse
import json
import re
import subprocess
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("mp3")
p.add_argument("loi_doc", help="file lời đọc, các đoạn cách nhau một dòng trống")
p.add_argument("ra", help="thư mục ghi các đoạn")
p.add_argument("--nghi", type=float, default=0.8, help="khoảng lặng tối thiểu giữa hai đoạn (giây)")
p.add_argument("--bien", help="khi khoảng nghỉ giữa đoạn và giữa câu gần bằng nhau: "
                              "giây kết thúc của từng khoảng nghỉ cuối đoạn, cách nhau bằng dấu phẩy")
a = p.parse_args()

van = Path(a.loi_doc).read_text(encoding="utf-8").strip()
so_doan = len(re.split(r"\n\s*\n", van))
log = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", a.mp3, "-af", "silencedetect=noise=-35dB:d=0.4", "-f", "null", "-"],
    capture_output=True, text=True, check=True,
).stderr
lang = [(float(e) - float(d), float(e)) for e, d in
        re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", log)]
tong = float(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.mp3]))

dai = [(s, e) for s, e in lang if e - s >= a.nghi and s > 0.1 and e < tong - 0.1]
if a.bien:
    dai = [min(lang, key=lambda k: abs(k[1] - float(t))) for t in a.bien.split(",")]
if len(dai) != so_doan - 1:
    raise SystemExit(f"Tìm được {len(dai) + 1} đoạn, lời đọc có {so_doan}. Chỉnh --nghi.")
bat_dau = [0.0] + [e - 0.15 for _, e in dai]
ket_thuc = [s + 0.25 for s, _ in dai] + [tong]

ra = Path(a.ra)
ra.mkdir(parents=True, exist_ok=True)
moc = []
for i, (x, y) in enumerate(zip(bat_dau, ket_thuc), 1):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.mp3, "-ss", f"{x:.3f}", "-to", f"{y:.3f}",
                    str(ra / f"{i:02d}.wav")], check=True)
    cau = [0.0] + [round(e - x - 0.1, 2) for s, e in lang if x + 0.3 < s and e < y - 0.3]
    moc.append({"dai": round(y - x, 2), "cau": cau})
(ra / "moc.json").write_text(json.dumps(moc))
print(f"Đã cắt {len(moc)} đoạn vào {ra}")
