"""Tạo giọng AI (edge-tts) cho từng đoạn lời đọc, ghi các file wav và moc.json."""

import asyncio
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import edge_tts

loi_doc, ra, giong = sys.argv[1], Path(sys.argv[2]), sys.argv[3]


async def doc(van, tep):
    for lan in range(8):
        try:
            await edge_tts.Communicate(van, giong).save(str(tep))
            return
        except Exception:
            if lan == 7:
                raise
            cho = min(5 * (lan + 1), 30)
            print(f"  lỗi, thử lại sau {cho} giây", flush=True)
            await asyncio.sleep(cho)


def dai_cua(tep):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(tep)]))


ra.mkdir(parents=True, exist_ok=True)
moc = []
doan = re.split(r"\n\s*\n", Path(loi_doc).read_text(encoding="utf-8").strip())
for i, van in enumerate(doan, 1):
    mp3, wav = ra / f"{i:02d}.mp3", ra / f"{i:02d}.wav"
    print(f"Đoạn {i}/{len(doan)}", flush=True)
    asyncio.run(doc(van, mp3))
    time.sleep(1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), str(wav)], check=True)
    log = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "silencedetect=noise=-35dB:d=0.3", "-f", "null", "-"],
        capture_output=True, text=True, check=True).stderr
    dai = dai_cua(wav)
    # mốc đầu mỗi câu: chỗ lặng kết thúc, bỏ lặng ở đầu và cuối đoạn
    cau = [0.0] + [round(float(e) - 0.1, 2) for e in re.findall(r"silence_end: ([\d.]+)", log)
                   if 0.5 < float(e) < dai - 0.5]
    moc.append({"dai": round(dai, 2), "cau": cau})
(ra / "moc.json").write_text(json.dumps(moc))
print(f"Đã tạo giọng cho {len(moc)} đoạn")
