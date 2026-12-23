"""Câu 3: giới hạn tổng khử liên tiếp, khớp 8 đoạn trong giong_cau3/ (giọng AI tạo khi chạy workflow)."""

import json
from contextlib import contextmanager

from manim import *

from logo_thay import gan_logo, gan_tieu_de

FONT = "DejaVu Sans"
MOC = json.load(open("giong_cau3/moc.json"))
TACH = r"\frac{1}{k(k+3)} = \frac{1}{3}\left(\frac{1}{k} - \frac{1}{k+3}\right)"


def chu(s, size=32, color=WHITE):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8)


def ct(s, size=44, color=WHITE):
    return MathTex(s, font_size=size, color=color)


class Cau3(Scene):
    @contextmanager
    def doan(self, so, nghi=0.5):
        self.tt, self.t0 = MOC[so - 1], self.time
        self.add_sound(f"giong_cau3/{so:02d}.wav")
        yield
        self.cho_toi(self.tt["dai"] + nghi)

    def cho_toi(self, giay):
        con = self.t0 + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def luc(self, ti_le):
        """Chờ tới một phần của đoạn đang đọc (giọng AI hay thu âm dài ngắn khác nhau)."""
        self.cho_toi(self.tt["dai"] * ti_le)

    def viet(self, m, ti_le=None, t=1.2):
        if ti_le is not None:
            self.luc(ti_le)
        self.play(Write(m), run_time=t)

    def hien(self, m, ti_le=None):
        if ti_le is not None:
            self.luc(ti_le)
        self.play(FadeIn(m, shift=UP * 0.15), run_time=0.6)

    def xoa(self, giu=()):
        bo = [m for m in self.mobjects if m not in giu and m is not self.logo and m is not self.tieu_de]
        if bo:
            self.play(*[FadeOut(m) for m in bo], run_time=0.5)

    def dat(self, m, y, w=7.0):
        """Dọc: thu m vừa chiều rộng rồi đặt ở độ cao y."""
        if m.width > w:
            m.scale_to_fit_width(w)
        return m.move_to(UP * y)

    def construct(self):
        self.logo = gan_logo(self)
        self.tieu_de = gan_tieu_de(self)
        # Bố cục dọc 9:16: mọi nội dung xếp từ trên xuống, nằm dưới logo.
        dat, luc = self.dat, self.luc
        tieu = dat(chu("CÂU 3 · GIỚI HẠN", 30, BLUE), 4.3)
        with self.doan(1):
            self.hien(tieu)
            d_a = dat(ct(r"L = \lim_{n \to +\infty}", 46), 2.0)
            d_b = dat(ct(r"\left(\frac{1}{1\cdot 4}+\frac{1}{2\cdot 5}+\cdots+\frac{1}{n(n+3)}\right)", 40), 0.6)
            self.viet(d_a, 0.3, t=1.5)
            self.viet(d_b, 0.4, t=2.5)
        with self.doan(2, nghi=5):
            dung = dat(chu("Tạm dừng video và thử làm trước", 28, YELLOW), -5.2)
            self.hien(dung)
        self.play(FadeOut(dung), run_time=0.5)

        loi_giai = dat(chu("Lời giải", 30, BLUE), 4.3)
        d_a2 = dat(ct(TACH, 40), 1.5)
        with self.doan(3):
            self.xoa()
            self.hien(loi_giai)
            self.viet(d_a2, 0.35, t=2.5)
        with self.doan(4):
            self.xoa(giu=[loi_giai])
            t1 = dat(ct(r"S_n = \frac{1}{3}\left(1+\frac{1}{2}+\frac{1}{3}", 40).set_color(BLUE), 0.5)
            t2 = dat(ct(r"-\frac{1}{n+1}-\frac{1}{n+2}-\frac{1}{n+3}\right)", 40).set_color(ORANGE), -0.5)
            self.viet(t1, 0.45, t=2)
            self.viet(t2, 0.7, t=2)
        with self.doan(5):
            self.hien(dat(chu("Chỉ còn ba số đầu và ba số cuối", 26, GREEN), -2.6), 0.1)
            gach = Line(t2.get_left() + LEFT * 0.2, t2.get_right() + RIGHT * 0.2, color=RED, stroke_width=6)
            self.play(Create(gach), run_time=0.8)
            self.hien(dat(ct(r"n \to +\infty \Rightarrow \left(\frac{1}{n+1}\right) \to 0", 30, YELLOW), -3.8), 0.6)
        self.xoa(giu=[loi_giai, t1, t2])
        # Thu công thức cũ lên trên, không xóa hẳn
        self.play(t1.animate.scale(0.5).move_to(UP * 3.1), t2.animate.scale(0.5).move_to(UP * 2.5), run_time=0.8)

        with self.doan(6):
            self.viet(dat(ct(r"L = \frac{1}{3}\left(1+\frac{1}{2}+\frac{1}{3}\right)", 44), 1.5), 0.25, t=2)
            self.hien(dat(chu("ba phân số cuối tiến về 0", 26), -0.3), 0.6)
        with self.doan(7):
            ket = dat(ct(r"L = \frac{1}{3}\cdot\frac{11}{6} = \frac{11}{18}", 50, GREEN), -2.0)
            self.viet(ket, 0.5, t=2)
            self.play(Create(SurroundingRectangle(ket, color=GREEN, buff=0.25)), run_time=0.8)
        self.xoa()
        with self.doan(8, nghi=2):
            self.hien(dat(chu("GHI NHỚ", 40, YELLOW), 2.5))
            self.hien(dat(chu("Số hạng dạng một chia tích hai nhị thức bậc nhất,", 24), 0.6), 0.25)
            self.hien(dat(chu("hãy tách thành hiệu hai phân số để khử liên tiếp.", 24), -0.5), 0.5)
