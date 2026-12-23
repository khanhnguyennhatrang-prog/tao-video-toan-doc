"""Đọc bảng bai.json, in cấu hình của một video dưới dạng biến môi trường cho workflow.

Dùng: python github/cau_hinh.py <tên video> >> "$GITHUB_ENV"
"""

import json
import sys
from pathlib import Path

BANG = Path(__file__).with_name("bai.json")

ten = sys.argv[1]
bang = json.loads(BANG.read_text(encoding="utf-8"))
if ten not in bang:
    sys.exit(f"Chưa có video '{ten}' trong {BANG.name}. Hiện có: {', '.join(bang)}")
bai = bang[ten]

thieu = [bai[k] for k in ("tep", "loi") if k in bai and not Path(bai[k]).is_file()]
if "giong" in bai and not Path(bai["giong"]).is_dir():
    thieu.append(bai["giong"])
if thieu:
    sys.exit(f"Video '{ten}' trỏ tới tệp không có trong kho: {', '.join(thieu)}")

bien = {
    "TEP": bai["tep"],
    "CANH": bai["canh"],
    "LATEX": "co" if bai.get("latex") else "",
    "LOI": bai.get("loi", ""),
    "TM": bai.get("giong", ""),
    "BIEN": bai.get("bien", ""),
    "TIN": bai.get("tin", ""),
    "TAG": bai.get("tags", "#toanhoc #thaykhanhnguyen"),
}
for k, v in bien.items():
    print(f"{k}={v}")
