"""Câu đúng/sai về giới hạn hai dãy số, khớp 8 đoạn trong giong_day_so/ (giọng AI tạo khi chạy workflow)."""

import json
import re
from contextlib import contextmanager
from pathlib import Path

from manim import *

from logo_thay import gan_logo, gan_tieu_de

FONT = "DejaVu Sans"
TM = "giong_day_so"
MOC = json.loads(Path(TM, "moc.json").read_text())
LOI = re.split(r"\n\s*\n", Path("loi_doc_gioi_han_day_so.md").read_text(encoding="utf-8").strip())
MAU_U, MAU_V = BLUE_B, ORANGE
Q = r"\left(\frac{3}{7}\right)^{n}"
MENH_DE = {
    "a": r"\lim \frac{1}{v_n} = 0",
    "b": r"\lim v_n = +\infty",
    "c": r"\lim \frac{u_n - v_n}{3u_n + 2v_n} = \frac{8}{19}",
    "d": r"\lim u_n = +\infty",
}


def chu(s, size=30, color=WHITE, **kw):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8, **kw)


def ct(*s, size=48, color=WHITE):
    return MathTex(*s, font_size=size, color=color)


class DaySo(Scene):
    @contextmanager
    def doan(self, so, nghi=0.6):
        self.so, self.dai, self.t0 = so, MOC[so - 1]["dai"], self.time
        self.add_sound(f"{TM}/{so:02d}.wav")
        yield
        self.cho_toi(self.dai + nghi)
        self.khung.append(round(self.time - 0.1, 2))

    def cho_toi(self, giay):
        con = self.t0 + giay - self.time
        if con > 1 / config.frame_rate:
            self.wait(con)

    def khi(self, cum):
        """Chờ tới lúc giọng đọc tới cụm chữ này: ước theo vị trí chữ, rồi bám vào chỗ ngắt gần nhất."""
        loi = LOI[self.so - 1]
        giay = self.dai * loi.index(cum) / len(loi)
        gan = min(MOC[self.so - 1]["cau"], key=lambda g: abs(g - giay))
        self.cho_toi(gan if abs(gan - giay) < 0.8 else giay)

    def viet(self, m, cum=None, t=1.2):
        if cum:
            self.khi(cum)
        self.play(Write(m), run_time=t)

    def hien(self, *m, cum=None):
        if cum:
            self.khi(cum)
        self.play(*[FadeIn(x, shift=UP * 0.15) for x in m], run_time=0.6)

    def dat(self, m, y, w=7.2):
        if m.width > w:
            m.scale_to_fit_width(w)
        return m.move_to(UP * y)

    def xoa(self):
        giu = [self.logo, self.tieu_de, self.de, self.bang]
        bo = [m for m in self.mobjects if m not in giu]
        if bo:
            self.play(*[FadeOut(m) for m in bo], run_time=0.5)

    def mo_y(self, y):
        """Tên ý và mệnh đề cần xét, đặt dưới đề bài."""
        ten = chu(f"Ý {y})", 34, YELLOW, weight=BOLD)
        nhom = VGroup(ten, ct(MENH_DE[y], size=50)).arrange(RIGHT, buff=0.35)
        self.hien(self.dat(nhom, 2.35))

    def ket_luan(self, y, dung, cum):
        """Đóng dấu ĐÚNG/SAI và ghi vào bảng đáp án dưới cùng."""
        mau = GREEN if dung else RED
        c = chu("ĐÚNG" if dung else "SAI", 44, mau, weight=BOLD)
        dau = self.dat(VGroup(SurroundingRectangle(c, color=mau, buff=0.25, corner_radius=0.12), c), -4.0)
        self.khi(cum)
        o = self.bang["abcd".index(y)]
        self.play(FadeIn(dau, scale=1.4), o[0].animate.set_stroke(mau).set_fill(mau, 0.3),
                  Transform(o[1], chu(f"{y} {'Đ' if dung else 'S'}", 28, mau, weight=BOLD).move_to(o[1])),
                  run_time=0.6)

    def construct(self):
        self.khung = []
        self.logo = gan_logo(self)
        self.tieu_de = gan_tieu_de(self)
        self.de = self.bang = None
        dat, hien, viet = self.dat, self.hien, self.viet

        with self.doan(1):
            moc = VGroup(chu("4 mệnh đề", 52, weight=BOLD), chu("chỉ 1 mệnh đề SAI", 46, RED, weight=BOLD),
                         chu("Bạn có tìm ra không?", 34, YELLOW)).arrange(DOWN, buff=0.45)
            hien(dat(moc, 2.6))
            u = ct(r"u_n = 4\cdot 3^{n} - 7^{n+1}", size=64, color=MAU_U)
            v = ct(r"v_n = 7^{n}", size=64, color=MAU_V)
            viet(dat(u, -0.6), "Cho u n", 2)
            viet(dat(v, -2.1), "Còn v n", 1.2)

        o = VGroup(*[VGroup(RoundedRectangle(width=1.5, height=0.8, corner_radius=0.15, stroke_color=GREY_B),
                            chu(y, 28, GREY_A, weight=BOLD)) for y in "abcd"]).arrange(RIGHT, buff=0.25)
        dat(o, -5.6)
        with self.doan(2, nghi=6):
            nho = VGroup(u.copy().scale(0.62), v.copy().scale(0.62)).arrange(RIGHT, buff=0.7)
            dat(nho, 3.8)
            self.play(FadeOut(moc), ReplacementTransform(u, nho[0]), ReplacementTransform(v, nho[1]), run_time=0.8)
            self.remove(*nho)
            self.de = nho
            self.add(nho)
            hang = VGroup(*[VGroup(chu(f"{y})", 32, YELLOW, weight=BOLD), ct(MENH_DE[y], size=50))
                            .arrange(RIGHT, buff=0.35) for y in "abcd"])
            hang.arrange(DOWN, buff=0.55, aligned_edge=LEFT)
            dat(hang, -0.6)
            self.play(LaggedStart(*[FadeIn(h, shift=RIGHT * 0.2) for h in hang], lag_ratio=0.3), run_time=1.6)
            hien(dat(chu("Tạm dừng và chọn Đúng hay Sai", 28, YELLOW), -4.6))
        self.bang = o
        self.xoa()
        self.play(FadeIn(o), run_time=0.4)

        with self.doan(3):
            self.mo_y("a")
            viet(dat(ct(r"\frac{1}{v_n} = \frac{1}{7^{n}} = \left(\frac{1}{7}\right)^{n}", size=54), 0.5),
                 "Ta có", 1.8)
            hien(dat(ct(r"0 < \frac{1}{7} < 1 \;\Rightarrow\; \lim\left(\frac{1}{7}\right)^{n} = 0", size=50, color=GREEN),
                     -1.6), cum="Vì một phần bảy")
            self.ket_luan("a", True, "Ý a đúng")
        self.xoa()

        with self.doan(4):
            self.mo_y("b")
            viet(dat(ct(r"v_n = 7^{n}, \quad 7 > 1", size=54), 0.7), "Vì v n", 1.2)
            hien(dat(ct(r"7,\; 49,\; 343,\; 2401,\; \ldots", size=48, color=MAU_V), -0.6), cum="mà cơ số")
            hien(dat(ct(r"\Rightarrow\; \lim v_n = +\infty", size=54, color=GREEN), -2.0), cum="nên v n")
            self.ket_luan("b", True, "Ý b đúng")
        self.xoa()

        with self.doan(5):
            self.mo_y("c")
            viet(dat(ct(r"7^{n+1} = 7\cdot 7^{n}", size=50, color=YELLOW), 0.8), "Trước hết", 1.2)
            tu = ct(r"u_n - v_n", r"= 4\cdot 3^{n} - 8\cdot 7^{n}", size=50)
            mau = ct(r"3u_n + 2v_n", r"= 12\cdot 3^{n} - 19\cdot 7^{n}", size=50)
            viet(dat(tu, -0.7), "tử bằng bốn", 2)
            viet(dat(mau, -2.0), "Mẫu bằng", 2)
        self.xoa()

        with self.doan(6):
            self.mo_y("c")
            ps1 = ct(r"\frac{u_n - v_n}{3u_n + 2v_n}", r"= \frac{4\cdot 3^{n} - 8\cdot 7^{n}}{12\cdot 3^{n} - 19\cdot 7^{n}}",
                     size=46)
            ps2 = ct(r"= \frac{4\cdot" + Q + r" - 8}{12\cdot" + Q + r" - 19}", size=54)
            hien(dat(ps1, 0.9))
            viet(dat(ps2, -0.75), "chia cả tử", 1.8)
            hien(dat(ct(r"\lim " + Q + " = 0", size=42, color=YELLOW), -2.5, 3.2).shift(LEFT * 2.1), cum="Vì ba phần bảy")
            hien(dat(ct(r"\to\; \frac{-8}{-19} = \frac{8}{19}", size=46, color=GREEN), -2.5, 3.8).shift(RIGHT * 1.6),
                 cum="Giới hạn bằng")
            self.ket_luan("c", True, "Ý c đúng")
        self.xoa()

        with self.doan(7):
            self.mo_y("d")
            viet(dat(ct(r"u_n = 4\cdot 3^{n} - 7\cdot 7^{n}", size=46), 1.35), "Đặt bảy", 1.2)
            tich = ct(r"= ", r"7^{n}", r"\left[4\cdot" + Q + r" - 7\right]", size=52)
            viet(dat(tich, -0.5), "Trong ngoặc", 1.6)
            for i, s, m, cum, phia in [(1, r"+\infty", MAU_V, "Bảy mũ n tiến", UP), (2, r"-7 < 0", RED, "còn trong ngoặc", DOWN)]:
                ng = Brace(tich[i], phia, color=m)
                hien(ng, ct(r"\to " + s, size=38, color=m).next_to(ng, phia, buff=0.1), cum=cum)
            hien(dat(ct(r"\Rightarrow\; \lim u_n = -\infty", size=54, color=RED), -2.75), cum="Vậy u n")
            self.ket_luan("d", False, "Ý d sai")
        self.xoa()

        with self.doan(8, nghi=2.5):
            hien(dat(chu("GHI NHỚ", 44, YELLOW, weight=BOLD), 2.4))
            hien(dat(chu("Gặp tổng, hiệu các lũy thừa mũ n:", 28), 1.3), cum="gặp tổng")
            hien(dat(chu("chia hoặc đặt nhân tử chung là\nlũy thừa có cơ số lớn nhất", 30, GREEN), 0.2), cum="hãy chia")
            vd = ct(r"4\cdot 3^{n} - 7\cdot 7^{n} = 7^{n}\left[4\cdot" + Q + r" - 7\right]", size=44)
            hien(dat(vd, -1.5, 6.8), cum="lũy thừa có cơ số")
            hien(dat(chu("Đáp án", 34, YELLOW, weight=BOLD), -4.2), cum="Đáp án")
            self.play(LaggedStart(*[Indicate(x, color=None, scale_factor=1.15) for x in self.bang], lag_ratio=0.5),
                      run_time=2.5)
        Path("khung.json").write_text(json.dumps(self.khung))
