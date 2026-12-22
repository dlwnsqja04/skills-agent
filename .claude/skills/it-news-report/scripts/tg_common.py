"""텔레그램 스크립트 공용 함수: .env 읽기와 Bot API 호출."""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = SKILL_DIR / ".env"


def load_env():
    """SKILL_DIR/.env를 읽어 dict로 돌려준다. 환경변수가 있으면 그것이 우선이다."""
    values = {}
    if ENV_PATH.exists():
        for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            values[key.strip()] = val.strip().strip('"').strip("'")
    for key in ("TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"):
        if os.environ.get(key):
            values[key] = os.environ[key]
    return values


def require_token(env):
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    if not token or token.startswith("여기에"):
        sys.exit(f"오류: 봇 토큰이 없습니다. {ENV_PATH} 에 TELEGRAM_BOT_TOKEN을 넣어 주세요.")
    return token


def call_api(token, method, params=None):
    """Bot API를 호출하고 (성공 여부, 응답 dict)를 돌려준다."""
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = urllib.parse.urlencode(params or {}).encode("utf-8")
    try:
        with urllib.request.urlopen(url, data=data, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode("utf-8"))
        except Exception:
            body = {"ok": False, "description": f"HTTP {e.code}"}
    except urllib.error.URLError as e:
        body = {"ok": False, "description": f"네트워크 오류: {e.reason}"}
    return body.get("ok", False), body
