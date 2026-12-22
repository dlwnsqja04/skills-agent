"""cards.html의 카드 8장을 각각 PNG로 저장한다 (Chrome 헤드리스).

사용법:
  python3 render_cards.py <cards.html> [출력폴더]
출력 폴더를 생략하면 cards.html과 같은 폴더에 card-01.png ~ card-08.png로 저장한다.

cards.html 규칙:
  - 카드마다 data-card="1" ~ data-card="8" 속성을 가진 요소 하나
  - 카드 크기는 1080x1350 (CSS로 고정)
렌더링할 때 해당 카드만 남기고 나머지는 숨긴 뒤, 창 크기 1080x1350으로 캡처한다.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WIDTH, HEIGHT = 1080, 1350
EXPECTED = 8

CHROME_CANDIDATES = [
    os.environ.get("CHROME_PATH", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
]

# 캡처용으로 덧붙이는 CSS: 선택한 카드만 화면 왼쪽 위에 딱 맞게 보이게 한다
ISOLATE_CSS = """
<style id="__render__">
  html, body {{ margin: 0 !important; padding: 0 !important; width: {w}px !important;
               height: {h}px !important; overflow: hidden !important; }}
  [data-card]:not([data-card="{n}"]) {{ display: none !important; }}
  [data-card="{n}"] {{ margin: 0 !important; position: relative !important;
                      left: 0 !important; top: 0 !important; transform: none !important; }}
  body > *:not(:has([data-card="{n}"])):not([data-card="{n}"]):not(style):not(script):not(link) {{
      display: none !important; }}
  /* 카드를 감싼 요소의 여백·간격·배경을 없애 카드가 (0,0)에 오게 한다 */
  :not(html):has([data-card="{n}"]) {{ margin: 0 !important; padding: 0 !important; gap: 0 !important;
      display: block !important; transform: none !important; border: 0 !important; }}
</style>
"""


def find_chrome():
    for c in CHROME_CANDIDATES:
        if c and (Path(c).exists() or shutil.which(c)):
            return c
    sys.exit("오류: Chrome을 찾을 수 없습니다. Google Chrome을 설치하거나 CHROME_PATH 환경변수에 경로를 지정하세요.")


def inject(html, css):
    if "</head>" in html:
        return html.replace("</head>", css + "</head>", 1)
    return css + html


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("사용법: python3 render_cards.py <cards.html> [출력폴더]")
    src = Path(sys.argv[1]).resolve()
    if not src.exists():
        sys.exit(f"오류: 파일을 찾을 수 없습니다: {src}")
    out_dir = Path(sys.argv[2]).resolve() if len(sys.argv) == 3 else src.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    html = src.read_text(encoding="utf-8")
    numbers = sorted({int(n) for n in re.findall(r'data-card\s*=\s*["\']?(\d+)', html)})
    if numbers != list(range(1, EXPECTED + 1)):
        sys.exit(f"오류: data-card=\"1\"~\"{EXPECTED}\" 카드가 모두 있어야 합니다. 찾은 번호: {numbers}")

    chrome = find_chrome()
    extra = ["--no-sandbox"] if hasattr(os, "geteuid") and os.geteuid() == 0 else []
    saved = []
    # 임시 HTML은 원본과 같은 폴더에 만들어 상대 경로(이미지·폰트 파일)가 그대로 동작하게 한다
    for n in numbers:
        with tempfile.NamedTemporaryFile("w", suffix=".html", dir=src.parent,
                                         prefix=".render-", delete=False, encoding="utf-8") as f:
            f.write(inject(html, ISOLATE_CSS.format(w=WIDTH, h=HEIGHT, n=n)))
            tmp = Path(f.name)
        out = out_dir / f"card-{n:02d}.png"
        out.unlink(missing_ok=True)
        try:
            result = subprocess.run(
                [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                 "--force-device-scale-factor=1", f"--window-size={WIDTH},{HEIGHT}",
                 "--virtual-time-budget=6000", f"--screenshot={out}", *extra, tmp.as_uri()],
                capture_output=True, text=True, timeout=90,
            )
        except subprocess.TimeoutExpired:
            sys.exit(f"오류: {n}장 캡처가 90초 안에 끝나지 않았습니다.")
        finally:
            tmp.unlink(missing_ok=True)
        if not out.exists() or out.stat().st_size == 0:
            sys.exit(f"오류: {n}장 이미지를 만들지 못했습니다.\n{result.stderr.strip()[-500:]}")
        saved.append(out)
        print(f"{n}/{EXPECTED} 저장: {out.name}")
    print(f"이미지 저장 완료: {out_dir} (PNG {len(saved)}장, {WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
