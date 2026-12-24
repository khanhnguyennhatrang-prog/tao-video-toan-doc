---
name: video-toan-co-giong
description: Làm video bài giảng toán tiếng Việt bằng Manim, có giọng đọc khớp từng đoạn. Dùng khi người dùng muốn video giải thích định nghĩa, công thức hay bài toán (đạo hàm, tích phân, giới hạn, hình học...), muốn ghép giọng đọc Vbee hoặc tự thu vào hoạt hình toán, hoặc muốn làm thêm một video theo kiểu bài đạo hàm, kể cả khi họ không nhắc tới Manim.
---

# Video toán có giọng đọc

Làm theo thứ tự. Lời đọc được chốt trước khi dựng hình, vì giọng đọc quyết định thời lượng, và sửa chữ sau khi tạo giọng làm người dùng tốn credit lần nữa.

## 1. Hỏi và viết lời đọc

Cần biết: chủ đề, lớp, độ dài. Chưa rõ lớp thì nêu giả định.

Viết `loi_doc_<chu_de>.md`:
- Chỉ có lời đọc, không tiêu đề, bảng hay ký hiệu, để chép thẳng vào Vbee.
- Số và công thức viết thành chữ ("sáu phẩy một", "h bình phương").
- Mỗi đoạn là một cảnh, các đoạn cách nhau một dòng trống.
- Khoảng 900 ký tự cho một phút giọng đọc.

Mạch bài: câu hỏi đời thường, ví dụ bằng số để người xem tự tính, định nghĩa, hình ảnh hình học, bài tập có đáp án, câu hỏi mở. Tự kiểm tra lại mọi phép tính.

Gửi file cho người dùng duyệt. Kiểm tra toán xong mới gửi, để chốt trong một lượt. Video đúng/sai: mở bằng câu đố "chỉ một mệnh đề sai", một đoạn mời tạm dừng, mỗi ý một đoạn, đoạn cuối ghi nhớ và nhắc đáp án (mẫu: `bai_hoc/loi_doc_gioi_han_day_so.md`).

Đề là file Word có công thức MathType thì pandoc làm mất công thức. Chuyển sang ảnh rồi đọc: `soffice --headless --convert-to pdf de.docx` và `pdftoppm -r 110 -png de.pdf trang`. Nhắc người dùng: gửi đề và lời giải dạng chữ thì đỡ tốn hơn ảnh chụp.

## 2. Giọng đọc

Người dùng tự tạo (Vbee hoặc thu âm) rồi gửi mp3. Dặn họ nghỉ khoảng 2 giây giữa các đoạn và dưới 1 giây giữa các câu, để khỏi phải dò mốc bằng tay. Không tự gọi công cụ tạo giọng tốn credit khi chưa được đồng ý.

## 3. Cắt giọng

```bash
python3 <thư mục skill>/scripts/cat_giong.py giong.mp3 loi_doc.md giong_doan
```

Script báo lỗi nếu số đoạn cắt được khác số đoạn trong lời đọc. Khi đó chỉnh `--nghi` (mặc định 0.8 giây) theo khoảng lặng thật, đừng đoán mốc. Nếu nghỉ giữa đoạn và giữa câu gần bằng nhau (hay gặp ở giọng nhân bản), đối chiếu số ký tự từng câu với các khoảng lặng rồi truyền `--bien giây1,giây2,...`.

## 4. Dựng hình (video dọc 9:16)

Trong kho này, lấy `bai_hoc/gioi_han_day_so.py` làm mẫu; chỉ đọc tệp đó, không đọc các script. `assets/canh_mau.py` là khung tối giản cho bài làm ngoài kho.

- Khung rộng 8, cao 14,22 đơn vị (`logo_thay.py` đặt sẵn). Nội dung nằm trong x từ -3,6 đến 3,6 và y từ 4,3 đến -6. Logo ở góc phải trên, tiêu đề ở đáy. Dùng `self.dat(m, y)` để tự thu vừa chiều rộng.
- Mỗi đoạn lời đọc là một khối `with self.doan(n):`. `self.khi("cụm chữ")` chờ tới lúc giọng đọc tới cụm chữ đó. Cụm chữ phải có đúng nguyên văn trong đoạn; nếu lặp lại thì lấy chỗ đầu tiên.
- Sau câu hỏi cho người xem, để `nghi=4` đến `8`.
- Chữ tiếng Việt dùng `Text` với font DejaVu Sans, không đưa vào `MathTex`.
- Đã thay số vào thì không viết "lim" phía trước nữa.

Cài đặt để xem thử (ghi nhật ký ra tệp, chỉ xem phần cuối khi lỗi):

```bash
(sudo apt-get update && sudo apt-get install -y ffmpeg pkg-config libpango1.0-dev libcairo2-dev python3-dev fonts-dejavu texlive-latex-base texlive-latex-extra texlive-fonts-recommended texlive-science dvisvgm cm-super
python3 -m venv /tmp/venv && /tmp/venv/bin/pip install -q -U pip setuptools wheel && /tmp/venv/bin/pip install -q manim==0.22.1) > /tmp/cai.log 2>&1 || tail -20 /tmp/cai.log
```

## 5. Kiểm tra trước khi giao

Bài đã có trong `github/bai.json` thì dựng thử bằng giọng câm rồi xem ảnh lưới (dưới một phút, chạy ở gốc kho):

```bash
/tmp/venv/bin/python .claude/skills/video-toan-co-giong/scripts/xem_thu.py day_so /tmp/luoi.png "Tiêu đề"
```

Bài làm ngoài kho: ghép khung cuối mỗi đoạn vào một ảnh rồi xem ảnh đó, không mở từng khung 720p:

```bash
python3 <thư mục skill>/scripts/ghep_khung.py video.mp4 khung.json luoi.png
```

`canh_mau.py` tự ghi `khung.json` khi dựng. Cảnh viết theo mẫu cũ thì truyền mốc giây, ví dụ `8.5,20,31.2`. Không xóa hình bên trong khối `self.doan`, nếu không khung cuối sẽ trống.

Xem: chữ chồng nhau, tràn mép, sai dấu, sai số. Chỉ khi một ô khó đọc mới trích riêng khung đó ở cỡ lớn. Claude không nghe được âm thanh, nên nói rõ điều đó và nhờ người dùng xem một lượt.

## 6. Sau mỗi video

Luôn làm hai việc:
1. Gửi file lời đọc cho người dùng.
2. Hỏi họ muốn tự thu âm hay dùng giọng AI cho bản tiếp theo, rồi dựng video có tiếng theo lựa chọn đó. Giọng AI tốn credit (Vbee) thì nói rõ và chờ đồng ý.

## 7. Dựng bản cuối trên GitHub

1. Thêm bài vào `github/bai.json` và vào `inputs.video.options` của `.github/workflows/dung_video.yml`. Thư mục giọng phải có sẵn trong kho (đặt một `GHI_CHU.txt`).
2. Đẩy lên nhánh rồi chạy workflow. Mỗi lần chạy gửi một video vào Telegram, nên chỉ chạy khi người dùng đã duyệt lời đọc:

```bash
gh api -X POST repos/khanhnguyennhatrang-prog/tao-video-toan-doc/actions/workflows/dung_video.yml/dispatches -f ref=<nhánh> -f 'inputs[video]=day_so' -f 'inputs[giong]=ai_nam' -f 'inputs[nhac]=co' -f 'inputs[chat_luong]=1080p' -f 'inputs[tieu_de]=...'
```

- `giong`: `ai_nam`, `ai_nu` (edge-tts, miễn phí), `thu_am` (tin nhắn thoại gửi bot Telegram), `co_san` (`toan_bo.mp3` trong thư mục giọng).
- `nhac`: `co` thêm nhạc nền êm, mặc định `khong`. Nhạc do `github/nhac_nen.py` tự tạo bằng mã, không dùng bản ghi của ai. Nhạc to hay nhỏ quá thì sửa `NHO_HON` (số dB nhạc nhỏ hơn giọng). Không cam đoan tuyệt đối về bản quyền, vì YouTube quét tự động.
- Mỗi lần chạy khoảng 4 phút. Video cũng nằm ở mục Artifacts trong 14 ngày.

## 8. Khi đăng

Gợi ý người dùng gắn nhãn giọng AI trên YouTube và Facebook, và kiểm tra gói giọng đọc có cho dùng thương mại không. Chính sách thay đổi, nên tra lại khi được hỏi.
