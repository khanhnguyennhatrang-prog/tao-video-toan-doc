"""Khung cảnh mẫu: mỗi đoạn giọng đọc là một khối `with self.doan(n):`."""

import json
from contextlib import contextmanager

from manim import *

FONT = "DejaVu Sans"
THU_MUC = "giong_doan"
MOC = json.load(open(f"{THU_MUC}/moc.json"))


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=44, color=WHITE):
    return MathTex(s, font_size=size, color=color)


def cot(*m, buff=0.45):
    return VGroup(*m).arrange(DOWN, buff=buff)


class BaiGiang(Scene):
    def setup(self):
        self.khung = []

    @contextmanager
    def doan(self, so, nghi=0.5):
        """Phát đoạn giọng `so`; hết khối lệnh thì chờ đọc xong rồi nghỉ `nghi` giây."""
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"{THU_MUC}/{so:02d}.wav")
        yield
        self.cho_toi(self.tt["dai"] + nghi)
        self.khung.append(round(self.time, 2))  # mốc cho ghep_khung.py
        with open("khung.json", "w") as f:
            json.dump(self.khung, f)

    def cho_toi(self, giay):
        con = self.t0 + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def cau(self, k):
        """Chờ tới đầu câu thứ k (đếm từ 0) của đoạn đang đọc."""
        c = self.tt["cau"]
        self.cho_toi(c[k] if k < len(c) else self.tt["dai"] * 0.75)

    def hien(self, m, k=None, t=0.6):
        if k is not None:
            self.cau(k)
        self.play(FadeIn(m, shift=UP * 0.15), run_time=t)

    def viet(self, m, k=None, t=1.2):
        if k is not None:
            self.cau(k)
        self.play(Write(m), run_time=t)

    def xoa(self):
        if self.mobjects:
            for m in self.mobjects:
                m.clear_updaters()
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)

    def tieu_de(self, s):
        self.hien(chu(s, 30, BLUE).to_edge(UP), t=0.4)

    def construct(self):
        with self.doan(1):
            self.viet(chu("TÊN BÀI", 64, GREEN))
        self.xoa()
        for so in range(2, len(MOC) + 1):  # thay bằng cảnh riêng cho từng đoạn
            with self.doan(so):
                self.hien(chu(f"Đoạn {so}"))
            self.xoa()
