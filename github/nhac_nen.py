"""Tự tạo nhạc nền êm bằng mã (không dùng bản ghi hay mẫu âm thanh của ai) rồi trộn dưới giọng đọc.

    python nhac_nen.py tron <video vào> <video ra>
    python nhac_nen.py tao <giây> <tệp wav ra>

Nhạc nhỏ hơn giọng NHO_HON dB, và tự hạ thêm khi có tiếng đọc.
"""

import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 44100
NHIP = 60 / 72  # giây mỗi phách
NHO_HON = 14
# Mỗi ô nhịp 4 phách: nốt trầm và các nốt hợp âm (số MIDI)
HOP_AM = [(36, (60, 64, 67, 71)), (33, (60, 64, 67, 69)), (41, (60, 65, 69, 72)), (43, (59, 62, 67, 69)),
          (40, (59, 64, 67, 71)), (33, (60, 64, 67, 72)), (38, (60, 65, 69, 74)), (43, (59, 65, 67, 74))]


def tan_so(midi):
    return 440 * 2 ** ((midi - 69) / 12)


def not_dan(midi, dai=2.6):
    """Tiếng gõ mềm kiểu đàn điện: vài họa âm tắt dần."""
    t = np.arange(int(SR * dai)) / SR
    f = tan_so(midi)
    song = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * g)
               for k, a, g in ((1, 1, 1.8), (2, 0.28, 3.2), (3, 0.08, 5), (4, 0.04, 8)))
    return song * np.minimum(t / 0.012, 1) * np.minimum((dai - t) / 0.2, 1)


def nen(midi, dai):
    """Tiếng nền ngân dài, vào ra từ từ."""
    t = np.arange(int(SR * dai)) / SR
    f = tan_so(midi)
    song = np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * f * 1.003 * t) + 0.2 * np.sin(4 * np.pi * f * t)
    return song * np.clip(np.minimum(t / 1.2, (dai - t) / 1.2), 0, 1)


def tao(giay, tep):
    n = int(SR * giay)
    ra = np.zeros((n + 8 * SR, 2))
    ngau = np.random.default_rng(7)

    def dat(song, luc, to, lech=0.0):
        i = int(luc * SR)
        s = song[: max(0, len(ra) - i)]
        ra[i:i + len(s), 0] += s * to * (1 - lech)
        ra[i:i + len(s), 1] += s * to * (1 + lech)

    o_dai = 4 * NHIP
    for o in range(int(giay / o_dai) + 1):
        tram, hop = HOP_AM[o % len(HOP_AM)]
        dau = o * o_dai
        dat(nen(tram + 12, o_dai + 1.2), dau, 0.10)
        for k, m in enumerate(hop):
            dat(nen(m, o_dai + 1.2), dau, 0.035, (k - 1.5) * 0.25)
        for b, k in enumerate((0, 1, 2, 3, 2, 1, 2, 1)):  # rải hợp âm nốt móc đơn
            if b and ngau.random() < 0.25:
                continue
            dat(not_dan(hop[k]), dau + b * NHIP / 2, 0.16 * ngau.uniform(0.7, 1), (k - 1.5) * 0.2)
        if o % 2:
            dat(not_dan(hop[ngau.integers(4)] + 12), dau + NHIP * ngau.integers(1, 4), 0.09, 0.3)
    for tre, to in ((0.31, 0.25), (0.47, 0.16)):  # vang nhẹ
        d = int(tre * SR)
        ra[d:] += ra[:-d, ::-1] * to
    ra = ra[:n]
    t = np.arange(n) / SR
    ra *= np.clip(np.minimum(t / 1.5, (giay - t) / 3), 0, 1)[:, None]
    ra *= 0.7 / np.abs(ra).max()
    with wave.open(str(tep), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((ra * 32767).astype("<i2").tobytes())


def do_to(tep):
    """Độ to trung bình (LUFS)."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(tep), "-vn", "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, check=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])


def tron(vao, ra):
    giay = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vao]))
    with tempfile.TemporaryDirectory() as tam:
        nhac = Path(tam, "nhac.wav")
        tao(giay, nhac)
        giong = do_to(vao)
        db = giong - NHO_HON - do_to(nhac)
        loc = ("[0:a]aresample=44100,aformat=channel_layouts=stereo,asplit[g][k];"
               f"[1:a]volume={db:.1f}dB[n];"
               f"[n][k]sidechaincompress=threshold={10 ** ((giong - 12) / 20):.5f}:ratio=2:attack=80:release=900[h];"
               "[g][h]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=false[a]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vao, "-i", str(nhac), "-filter_complex", loc,
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", ra], check=True)
    print(f"Đã trộn nhạc nền: giọng {giong:.1f} LUFS, nhạc nhỏ hơn {NHO_HON} dB")


if __name__ == "__main__":
    if sys.argv[1] == "tao":
        tao(float(sys.argv[2]), sys.argv[3])
    else:
        tron(sys.argv[2], sys.argv[3])
