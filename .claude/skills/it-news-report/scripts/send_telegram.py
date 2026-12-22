"""보고서 파일을 텔레그램으로 보낸다.

사용법:
  python3 send_telegram.py <보고서.txt>   # HTML 모드로 전송, 실패 시 일반 텍스트로 재시도
  python3 send_telegram.py --test          # 테스트 메시지 한 통
"""
import re
import sys
from pathlib import Path

from tg_common import call_api, load_env, require_token

LIMIT = 4000  # 텔레그램 한도는 4096자. 여유를 둔다.


def split_message(text):
    """빈 줄(문단) 단위로 LIMIT 이하 조각으로 나눈다. 문단 하나가 너무 길면 줄 단위로 자른다."""
    chunks, cur = [], ""
    for para in re.split(r"\n\s*\n", text.strip()):
        pieces = [para] if len(para) <= LIMIT else _split_long(para)
        for piece in pieces:
            candidate = f"{cur}\n\n{piece}" if cur else piece
            if len(candidate) <= LIMIT:
                cur = candidate
            else:
                chunks.append(cur)
                cur = piece
    if cur:
        chunks.append(cur)
    return chunks


def _split_long(para):
    out, cur = [], ""
    for line in para.split("\n"):
        while len(line) > LIMIT:
            out.append(line[:LIMIT])
            line = line[LIMIT:]
        candidate = f"{cur}\n{line}" if cur else line
        if len(candidate) <= LIMIT:
            cur = candidate
        else:
            out.append(cur)
            cur = line
    if cur:
        out.append(cur)
    return out


def strip_html(text):
    text = re.sub(r'<a href="([^"]*)">(.*?)</a>', r"\2 (\1)", text)
    text = re.sub(r"</?(b|i|u|s|code|pre)>", "", text)
    return text.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


def send(token, chat_id, text):
    base = {"chat_id": chat_id, "disable_web_page_preview": "true"}
    ok, body = call_api(token, "sendMessage", {**base, "text": text, "parse_mode": "HTML"})
    if ok:
        return True, ""
    # HTML 파싱 오류 등으로 거절되면 태그를 걷어내고 일반 텍스트로 다시 보낸다
    first_err = body.get("description", "알 수 없는 오류")
    ok, body = call_api(token, "sendMessage", {**base, "text": strip_html(text)})
    if ok:
        return True, f"(HTML 전송 실패로 일반 텍스트로 보냄: {first_err})"
    return False, body.get("description", first_err)


def main():
    if len(sys.argv) != 2:
        sys.exit("사용법: python3 send_telegram.py <보고서.txt> | --test")

    env = load_env()
    token = require_token(env)
    chat_id = env.get("TELEGRAM_CHAT_ID", "")
    if not chat_id:
        sys.exit("오류: TELEGRAM_CHAT_ID가 없습니다. get_chat_id.py를 먼저 실행해 주세요.")

    if sys.argv[1] == "--test":
        text = "<b>✅ 연결 성공</b>\nIT 뉴스 브리핑 봇이 준비됐습니다."
    else:
        path = Path(sys.argv[1])
        if not path.exists():
            sys.exit(f"오류: 보고서 파일을 찾을 수 없습니다: {path}")
        text = path.read_text(encoding="utf-8")

    chunks = split_message(text)
    for i, chunk in enumerate(chunks, 1):
        ok, note = send(token, chat_id, chunk)
        if not ok:
            sys.exit(f"오류: {i}/{len(chunks)}번째 메시지 전송 실패 - {note}")
        print(f"{i}/{len(chunks)} 전송 완료 {note}".rstrip())
    print(f"텔레그램 전송 완료: 메시지 {len(chunks)}개")


if __name__ == "__main__":
    main()
