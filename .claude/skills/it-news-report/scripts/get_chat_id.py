"""봇에게 온 최근 메시지에서 chat_id를 찾아 .env에 적는다.

먼저 텔레그램에서 내 봇과의 대화방을 열고 아무 메시지나 한 번 보낸 뒤 실행한다.
"""
import re
import sys

from tg_common import ENV_PATH, call_api, load_env, require_token


def main():
    token = require_token(load_env())
    ok, body = call_api(token, "getUpdates")
    if not ok:
        sys.exit(f"오류: 업데이트를 가져오지 못했습니다 - {body.get('description')}")

    chats = {}
    for upd in body.get("result", []):
        msg = upd.get("message") or upd.get("edited_message") or upd.get("channel_post") or {}
        chat = msg.get("chat")
        if chat:
            name = chat.get("title") or " ".join(
                filter(None, [chat.get("first_name"), chat.get("last_name")])
            )
            chats[chat["id"]] = name or chat.get("username", "")

    if not chats:
        sys.exit("봇에게 온 메시지가 없습니다. 텔레그램에서 봇에게 아무 메시지나 보낸 뒤 다시 실행해 주세요.")

    for cid, name in chats.items():
        print(f"chat_id: {cid}  ({name})")

    chat_id = list(chats)[-1]  # 가장 최근 대화
    text = ENV_PATH.read_text(encoding="utf-8")
    if re.search(r"^TELEGRAM_CHAT_ID=.*$", text, flags=re.M):
        text = re.sub(r"^TELEGRAM_CHAT_ID=.*$", f"TELEGRAM_CHAT_ID={chat_id}", text, flags=re.M)
    else:
        text = text.rstrip("\n") + f"\nTELEGRAM_CHAT_ID={chat_id}\n"
    ENV_PATH.write_text(text, encoding="utf-8")
    print(f".env에 TELEGRAM_CHAT_ID={chat_id} 를 저장했습니다.")


if __name__ == "__main__":
    main()
