"""Dựng thử một bài bằng giọng câm (không cần mạng tạo giọng), ra ảnh lưới khung cuối mỗi đoạn.

    /tmp/venv/bin/python xem_thu.py <tên bài trong github/bai.json> <ảnh ra.png> [tiêu đề]

Chạy ở thư mục gốc của kho. Mọi tệp tạm nằm ngoài kho.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ten, anh = sys.argv[1], Path(sys.argv[2]).resolve()
bai = json.loads(Path("github/bai.json").read_text(encoding="utf-8"))[ten]
tam = Path(tempfile.mkdtemp(prefix="xem_thu_")) / "bai_hoc"
shutil.copytree("bai_hoc", tam)

moc = []
doan = re.split(r"\n\s*\n", (tam / bai["loi"]).read_text(encoding="utf-8").strip())
for i, van in enumerate(doan, 1):
    dai = round(len(van) / 14.5, 2)  # giọng AI đọc khoảng 14,5 ký tự mỗi giây
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(dai),
                    str(tam / bai["giong"] / f"{i:02d}.wav")], check=True)
    moc.append({"dai": dai, "cau": [0.0]})
(tam / bai["giong"] / "moc.json").write_text(json.dumps(moc))

env = {**os.environ, "TIEU_DE": sys.argv[3] if len(sys.argv) > 3 else ""}
chay = subprocess.run([sys.executable, "-m", "manim", "-ql", "-r", "540,960", "--fps", "8", "-v", "WARNING",
                       "--progress_bar", "none", "-o", "thu", bai["tep"], bai["canh"]],
                      cwd=tam, env=env, capture_output=True, text=True)
if chay.returncode:
    sys.exit("\n".join((chay.stdout + chay.stderr).splitlines()[-30:]))
video = next(tam.glob("media/videos/**/thu.mp4"))
print(f"Video thử: {video}")
if not (tam / "khung.json").is_file():
    sys.exit("Cảnh không ghi khung.json nên chưa có ảnh lưới; dùng ghep_khung.py với mốc giây.")
subprocess.run([sys.executable, str(Path(__file__).with_name("ghep_khung.py")), str(video),
                str(tam / "khung.json"), str(anh)], check=True)
