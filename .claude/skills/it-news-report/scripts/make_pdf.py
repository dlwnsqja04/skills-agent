"""보고서 JSON을 A4 PDF로 만든다. Chrome 헤드리스로 HTML을 인쇄한다.

사용법:
  python3 make_pdf.py <보고서.json> [출력.pdf]
출력 경로를 생략하면 JSON과 같은 폴더에 같은 이름의 .pdf로 저장한다.

JSON 형식:
{
  "date": "2026-12-22 (월)",
  "highlights": ["한 줄", "한 줄", "한 줄"],
  "sections": [
    {"name": "AI", "items": [
      {"title": "...", "summary": "...", "why": "...", "source": "언론사", "url": "https://..."}
    ]}
  ],
  "insight": "...",
  "note": "선택: 수집 관련 참고 사항"
}
"""
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome",
    "chromium",
]

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm; }
* { box-sizing: border-box; }
body { font-family: "Apple SD Gothic Neo", "Noto Sans KR", "Malgun Gothic", sans-serif;
       color: #1f2328; font-size: 10.5pt; line-height: 1.6; margin: 0; }
header { border-bottom: 3px solid #1d4ed8; padding-bottom: 10px; margin-bottom: 18px; }
header .kicker { color: #1d4ed8; font-weight: 700; font-size: 9pt; letter-spacing: .08em; }
header h1 { font-size: 22pt; margin: 2px 0 0; }
header .date { color: #57606a; font-size: 10pt; }
.box { background: #eff6ff; border-left: 4px solid #1d4ed8; padding: 10px 14px; border-radius: 4px; }
.box h2, .insight h2 { font-size: 12pt; margin: 0 0 6px; }
.box ul { margin: 0; padding-left: 18px; }
.box li { margin: 2px 0; }
section { margin-top: 20px; }
section > h2 { font-size: 13pt; color: #1d4ed8; border-bottom: 1px solid #d0d7de;
               padding-bottom: 4px; margin: 0 0 10px; break-after: avoid; }
article { margin-bottom: 14px; break-inside: avoid; }
article h3 { font-size: 11pt; margin: 0 0 3px; }
article p { margin: 0 0 3px; }
article .why { color: #0f5132; }
article .src { font-size: 8.5pt; color: #57606a; word-break: break-all; }
article .src a { color: #1d4ed8; text-decoration: none; }
.insight { margin-top: 22px; background: #f6f8fa; padding: 12px 14px; border-radius: 4px; break-inside: avoid; }
.note { margin-top: 14px; font-size: 8.5pt; color: #57606a; }
"""


def esc(s):
    return html.escape(str(s or ""))


def build_html(data):
    parts = [
        '<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">',
        f"<title>오늘의 IT 브리핑 {esc(data.get('date'))}</title><style>{CSS}</style></head><body>",
        '<header><div class="kicker">DAILY IT BRIEFING</div>',
        f"<h1>오늘의 IT 브리핑</h1><div class=\"date\">{esc(data.get('date'))}</div></header>",
    ]
    if data.get("highlights"):
        lis = "".join(f"<li>{esc(h)}</li>" for h in data["highlights"])
        parts.append(f'<div class="box"><h2>한눈에 보기</h2><ul>{lis}</ul></div>')

    n = 0
    for sec in data.get("sections", []):
        items = sec.get("items", [])
        if not items:
            continue
        parts.append(f"<section><h2>{esc(sec.get('name'))}</h2>")
        for it in items:
            n += 1
            parts.append(f"<article><h3>{n}. {esc(it.get('title'))}</h3>")
            parts.append(f"<p>{esc(it.get('summary'))}</p>")
            if it.get("why"):
                parts.append(f'<p class="why"><b>왜 중요한가</b> · {esc(it["why"])}</p>')
            url = it.get("url", "")
            parts.append(
                f'<p class="src">출처: {esc(it.get("source"))} · '
                f'<a href="{esc(url)}">{esc(url)}</a></p></article>'
            )
        parts.append("</section>")

    if data.get("insight"):
        parts.append(f'<div class="insight"><h2>오늘의 인사이트</h2><p>{esc(data["insight"])}</p></div>')
    if data.get("note"):
        parts.append(f'<p class="note">※ {esc(data["note"])}</p>')
    parts.append("</body></html>")
    return "".join(parts), n


def find_chrome():
    for c in CHROME_CANDIDATES:
        if Path(c).exists() or shutil.which(c):
            return c
    sys.exit("오류: Chrome을 찾을 수 없습니다. PDF를 만들려면 Google Chrome이 필요합니다.")


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("사용법: python3 make_pdf.py <보고서.json> [출력.pdf]")
    src = Path(sys.argv[1])
    if not src.exists():
        sys.exit(f"오류: 파일을 찾을 수 없습니다: {src}")
    try:
        data = json.loads(src.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"오류: JSON 형식이 잘못됐습니다 - {e}")
    out = Path(sys.argv[2]) if len(sys.argv) == 3 else src.with_suffix(".pdf")
    out = out.resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    page, count = build_html(data)
    with tempfile.TemporaryDirectory() as tmp:
        html_path = Path(tmp) / "report.html"
        html_path.write_text(page, encoding="utf-8")
        result = subprocess.run(
            [find_chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={out}", html_path.as_uri()],
            capture_output=True, text=True, timeout=120,
        )
    if not out.exists() or out.stat().st_size == 0:
        sys.exit(f"오류: PDF를 만들지 못했습니다.\n{result.stderr.strip()[-500:]}")
    print(f"PDF 저장 완료: {out} (기사 {count}건)")


if __name__ == "__main__":
    main()
