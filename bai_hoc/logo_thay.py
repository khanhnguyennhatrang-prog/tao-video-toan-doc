"""Logo góc phải trên và dòng chữ "Thầy Khánh Nguyên" dưới logo, dùng chung cho mọi video."""

import os

from manim import *

FONT = "DejaVu Sans"
TIEU_DE = os.environ.get("TIEU_DE", "").strip()
config.frame_width = 8  # khung dọc 9:16: rộng 8, cao 14.22 đơn vị
config.frame_height = 8 * 16 / 9


def gan_tieu_de(scene):
    """Tiêu đề video (nếu có) nằm dưới cùng, giữ suốt video."""
    if not TIEU_DE:
        return None
    t = Text(TIEU_DE, font=FONT, font_size=24, color=YELLOW).to_edge(DOWN, buff=0.2)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    scene.add(t)
    return t


def gan_logo(scene):
    """Thêm logo vào cảnh; trả về nhóm để cảnh giữ nó khi xóa các thành phần khác."""
    logo = ImageMobject("logo/logo_thay_khanh.png").scale_to_fit_height(1.5)
    chu = Text("Thầy Khánh Nguyên", font=FONT, font_size=20, color=WHITE)
    nhom = Group(logo, chu).arrange(DOWN, buff=0.1)
    nhom.to_corner(UR, buff=0.3)
    scene.add(nhom)
    return nhom
