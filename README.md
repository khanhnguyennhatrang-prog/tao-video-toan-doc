# tao-video-toan-doc

Làm video toán **dọc (9:16)** bằng Manim, có giọng đọc, rồi gửi vào Telegram bằng GitHub Actions. Video luôn xuất 1080x1920.

## Chạy một video
1. Vào tab **Actions** > **Dung video va gui Telegram** > **Run workflow**.
2. Chọn `video`, `giong`, `chat_luong`, `nhac` (`co` để thêm nhạc nền tự tạo), và `tieu_de` nếu muốn.
3. Chạy xong, video và lời đọc được gửi vào Telegram.

Mỗi lần chạy gửi một video vào Telegram.

## Thêm bài mới
1. Thêm mục vào `github/bai.json`.
2. Thêm tên bài vào `options` trong `.github/workflows/dung_video.yml`.
3. Viết cảnh theo bố cục dọc (xem `construct` trong `bai_hoc/gioi_han_day_so.py`).

Hướng dẫn chi tiết: `.claude/skills/video-toan-co-giong/SKILL.md`.
