"""Trắc nghiệm: biết cos α, tính sin α, khớp 6 đoạn trong giong_sin_cos/ (giọng AI tạo khi chạy workflow)."""

import json
import re
from contextlib import contextmanager
from pathlib import Path

from manim import *

from logo_thay import gan_logo, gan_tieu_de

FONT = "DejaVu Sans"
TM = "giong_sin_cos"
MOC = json.loads(Path(TM, "moc.json").read_text())
LOI = re.split(r"\n\s*\n", Path("loi_doc_sin_tu_cos.md").read_text(encoding="utf-8").strip())
MAU_COS, MAU_SIN = BLUE_B, ORANGE
DAP_AN = {"A": r"\frac{1}{5}", "B": r"-\frac{1}{5}", "C": r"\frac{3}{5}", "D": r"\pm\frac{3}{5}"}


def chu(s, size=30, color=WHITE, **kw):
    return Text(s, font=FONT, font_size=size, color=color, line_spacing=0.8, **kw)


def ct(*s, size=48, color=WHITE):
    return MathTex(*s, font_size=size, color=color)


class SinTuCos(Scene):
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

    def duong_tron(self):
        """Đường tròn lượng giác, góc phần tư thứ nhất tô sáng, điểm M(4/5; 3/5)."""
        r, tam = 1.95, DOWN * 0.8 + LEFT * 0.3
        goc = np.arctan2(3, 4)
        m = tam + r * np.array([0.8, 0.6, 0])
        chan, cao = tam + RIGHT * 0.8 * r, tam + UP * 0.6 * r
        truc = VGroup(Arrow(tam + LEFT * 2.6, tam + RIGHT * 2.8, buff=0, stroke_width=3, tip_length=0.18),
                      Arrow(tam + DOWN * 2.2, tam + UP * 2.45, buff=0, stroke_width=3, tip_length=0.18)).set_color(GREY_B)
        ten = VGroup(ct("O", size=32).next_to(tam, DL, buff=0.1),
                     ct("0", size=34).next_to(tam + RIGHT * r, DR, buff=0.1),
                     ct(r"\frac{\pi}{2}", size=30).next_to(tam + UP * r, UL, buff=0.08))
        nen = VGroup(Circle(radius=r, color=WHITE, stroke_width=3).move_to(tam), truc, ten)
        phan_tu = Sector(radius=r, angle=PI / 2, color=GREEN, fill_opacity=0.25, stroke_width=0)
        phan_tu.move_arc_center_to(tam)
        cung = Arc(radius=0.5, angle=goc, arc_center=tam, color=YELLOW)
        diem = VGroup(Line(tam, m, color=YELLOW), cung,
                      ct(r"\alpha", size=34, color=YELLOW).move_to(tam + 0.78 * np.array([np.cos(goc / 2), np.sin(goc / 2), 0])),
                      Dot(m, color=YELLOW), ct("M", size=34, color=YELLOW).next_to(m, UR, buff=0.08))
        dung = VGroup(DashedLine(m, cao, color=GREY_A), DashedLine(m, chan, color=GREY_A),
                      Line(tam, chan, color=MAU_COS, stroke_width=7), Line(tam, cao, color=MAU_SIN, stroke_width=7),
                      ct(r"\frac{4}{5}", size=32, color=MAU_COS).next_to(tam + RIGHT * 0.4 * r, DOWN, buff=0.12),
                      ct(r"\sin\alpha > 0", size=36, color=MAU_SIN).next_to(tam + UP * 0.3 * r, LEFT, buff=0.12))
        return nen, phan_tu, diem, dung

    def construct(self):
        self.khung = []
        self.logo = gan_logo(self)
        self.tieu_de = gan_tieu_de(self)
        self.de = self.bang = None
        dat, hien, viet = self.dat, self.hien, self.viet

        with self.doan(1):
            cho = ct(r"\cos\alpha = \frac{4}{5}", size=88, color=MAU_COS)
            hoi = ct(r"\sin\alpha = \;?", size=88, color=MAU_SIN)
            viet(dat(cho, 2.4), t=1.4)
            viet(dat(hoi, 0.2), "tính sin", 1.2)
            hien(dat(chu("Có một cái BẪY!", 46, RED, weight=BOLD), -2.2), cum="nhưng có")
            hien(dat(chu("Bạn có nhận ra không?", 34, YELLOW), -3.5), cum="Bạn có")
        self.xoa()

        o = VGroup(*[VGroup(RoundedRectangle(width=1.6, height=1.15, corner_radius=0.15, stroke_color=GREY_B),
                            VGroup(chu(f"{k}.", 24, YELLOW, weight=BOLD), ct(v, size=38)).arrange(RIGHT, buff=0.15))
                     for k, v in DAP_AN.items()]).arrange(RIGHT, buff=0.22)
        dat(o, -5.5)
        de = dat(ct(r"\cos\alpha = \frac{4}{5}", r",\quad 0 < \alpha < \frac{\pi}{2}", size=52), 3.7)
        de[0].set_color(MAU_COS)
        with self.doan(2, nghi=6):
            hien(de)
            hien(dat(VGroup(chu("Tính", 36), ct(r"\sin\alpha", size=56, color=MAU_SIN)).arrange(RIGHT, buff=0.25), 2.2),
                 cum="với an pha")
            lon = VGroup(*[VGroup(chu(f"{k}.", 38, YELLOW, weight=BOLD), ct(r"\sin\alpha = " + v, size=58))
                           .arrange(RIGHT, buff=0.35) for k, v in DAP_AN.items()])
            lon.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
            dat(lon, -1.4)
            self.khi("Hãy tạm dừng")
            self.play(LaggedStart(*[FadeIn(h, shift=RIGHT * 0.2) for h in lon], lag_ratio=0.3), run_time=1.6)
            hien(dat(chu("Tạm dừng và chọn đáp án", 30, YELLOW), -5.2))
        self.de = de
        self.xoa()
        self.bang = o
        self.play(FadeIn(o), run_time=0.4)

        with self.doan(3):
            hien(dat(chu("Bước 1: Tính sin²α", 36, YELLOW, weight=BOLD), 2.4))
            viet(dat(ct(r"\sin^2\alpha + \cos^2\alpha = 1", size=56), 1.4), "sin bình phương an pha cộng", 1.8)
            viet(dat(ct(r"\Rightarrow \sin^2\alpha = 1 - \cos^2\alpha", size=52), 0.3), "Suy ra", 1.6)
            thay = ct(r"= 1 - \left(\frac{4}{5}\right)^2", r"= 1 - \frac{16}{25}", r"= \frac{9}{25}", size=50)
            dat(thay, -1.2)
            viet(thay[0], "Thay số", 1)
            viet(thay[1], "một trừ mười sáu", 1)
            viet(thay[2], "bằng chín phần", 0.8)
            hai = VGroup(ct(r"\sin\alpha = \frac{3}{5}", size=52, color=MAU_SIN), chu("hoặc", 28),
                         ct(r"\sin\alpha = -\frac{3}{5}", size=52, color=MAU_SIN)).arrange(RIGHT, buff=0.35)
            dat(hai, -3.2)
            hien(hai[0], cum="Vậy sin")
            hien(hai[1], hai[2], cum="hoặc bằng")
        self.xoa()

        with self.doan(4):
            hien(dat(chu("Bước 2: Xét dấu của sin α", 36, YELLOW, weight=BOLD), 2.6))
            nen, phan_tu, diem, dung = self.duong_tron()
            self.play(Create(nen[0]), FadeIn(nen[1], nen[2]), run_time=1.4)
            hien(phan_tu, cum="Vì an pha")
            self.khi("nên điểm biểu diễn")
            self.play(Create(diem[0]), Create(diem[1]), FadeIn(diem[2:]), run_time=1)
            self.khi("Điểm này")
            self.play(Create(dung[:4]), FadeIn(dung[4]), run_time=1.2)
            hien(dung[5], cum="nên sin an pha dương")
            kq = ct(r"\sin\alpha = \sqrt{\frac{9}{25}} = \frac{3}{5}", size=54, color=GREEN)
            viet(dat(kq, -3.95), "Do đó", 1.2)
            self.khi("Chọn đáp án C")
            self.play(o[2][0].animate.set_stroke(GREEN, 5).set_fill(GREEN, 0.3), Indicate(o[2][1], color=None), run_time=0.8)
        self.xoa()

        with self.doan(5):
            hien(dat(chu("Vì sao các đáp án khác sai?", 36, YELLOW, weight=BOLD), 2.4))
            ly_do = [("A", r"1 - \frac{4}{5} = \frac{1}{5}", "quên bình phương", "Đáp án A"),
                     ("B", r"-\frac{1}{5}", "quên bình phương và sai dấu", "Đáp án B"),
                     ("D", r"\pm\frac{3}{5}", "BẪY: quên xét khoảng của α", "Đáp án D")]
            for i, (k, c, s, cum) in enumerate(ly_do):
                mau = RED if k == "D" else WHITE
                dong = VGroup(chu(f"{k}.", 38, YELLOW, weight=BOLD),
                              VGroup(ct(c, size=48), chu(s, 26, mau, weight=BOLD if k == "D" else NORMAL))
                              .arrange(DOWN, buff=0.2, aligned_edge=LEFT)).arrange(RIGHT, buff=0.4, aligned_edge=UP)
                dong[0].match_y(dong[1][0])
                dat(dong, 0.8 - 2.0 * i).align_to(LEFT * 3.3, LEFT)
                self.khi(cum)
                self.play(FadeIn(dong, shift=UP * 0.15), o["ABCD".index(k)][0].animate.set_stroke(RED).set_fill(RED, 0.2),
                          run_time=0.6)
        self.xoa()

        with self.doan(6, nghi=2.5):
            hien(dat(chu("GHI NHỚ", 44, YELLOW, weight=BOLD), 2.2))
            hien(dat(VGroup(chu("Biết", 32), ct(r"\cos\alpha", size=50, color=MAU_COS), chu("tìm", 32),
                            ct(r"\sin\alpha", size=50, color=MAU_SIN)).arrange(RIGHT, buff=0.25), 1.1), cum="biết cô sin")
            hien(dat(VGroup(chu("Bước 1: dùng công thức", 30, GREEN),
                            ct(r"\sin^2\alpha = 1 - \cos^2\alpha", size=52)).arrange(DOWN, buff=0.3), -0.7), cum="Bước một")
            hien(dat(VGroup(chu("Bước 2: nhìn khoảng của góc", 30, GREEN),
                            chu("để chọn dấu + hay −", 30, GREEN)).arrange(DOWN, buff=0.2), -2.7), cum="Bước hai")
        Path("khung.json").write_text(json.dumps(self.khung))
