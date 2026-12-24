"""Gửi file, tin nhắn và lấy bản thu âm mới nhất qua Telegram.

    python telegram.py gui <tệp> <chú thích>
    python telegram.py tin <nội dung>
    python telegram.py lay_thu_am <tệp ra>
"""

import os
import sys
import time

import requests

TOKEN = os.environ.get("BOT_TOKEN", "").strip()
CHAT = os.environ.get("CHAT_ID", "").strip()
if not TOKEN or not CHAT:
    sys.exit("::error::Chua co secret BOT_TOKEN hoac CHAT_ID.")


def goi(cach, **kw):
    # Không in lỗi của requests: trong đó có địa chỉ chứa token.
    # Mạng chập chờn thì thử lại; hiếm khi có thể làm tin bị gửi hai lần.
    for lan in range(4):
        try:
            r = requests.post(f"https://api.telegram.org/bot{TOKEN}/{cach}", timeout=(20, 120), **kw).json()
            break
        except Exception as e:
            if lan == 3:
                sys.exit(f"::error::Telegram {cach} loi: {type(e).__name__}")
            print(f"Telegram {cach} loi {type(e).__name__}, thu lai", flush=True)
            time.sleep(10 * (lan + 1))
    if not r.get("ok"):
        sys.exit(f"::error::Telegram {cach} tu choi: {r.get('description')}")
    return r["result"]


lenh = sys.argv[1]
if lenh == "tin":
    goi("sendMessage", data={"chat_id": CHAT, "text": sys.argv[2]})
elif lenh == "gui":
    tep, chu_thich = sys.argv[2], sys.argv[3]
    cach, truong = ("sendVideo", "video") if tep.endswith(".mp4") else ("sendDocument", "document")
    with open(tep, "rb") as f:
        noi_dung = f.read()  # đọc sẵn để lần thử lại gửi đủ tệp
    goi(cach, data={"chat_id": CHAT, "caption": chu_thich}, files={truong: (os.path.basename(tep), noi_dung)})
elif lenh == "lay_thu_am":
    moi = None
    for u in reversed(goi("getUpdates")):
        m = u.get("message", {})
        am = m.get("voice") or m.get("audio")
        if am and str(m.get("chat", {}).get("id")) == CHAT and time.time() - m.get("date", 0) < 86400:
            moi = am
            break
    if not moi:
        sys.exit("::error::Khong thay ban thu am nao gui cho bot trong 24 gio qua.")
    duong = goi("getFile", data={"file_id": moi["file_id"]})["file_path"]
    try:
        r = requests.get(f"https://api.telegram.org/file/bot{TOKEN}/{duong}", timeout=300)
        r.raise_for_status()
    except Exception as e:
        sys.exit(f"::error::Khong tai duoc ban thu am: {type(e).__name__}")
    with open(sys.argv[2], "wb") as f:
        f.write(r.content)
