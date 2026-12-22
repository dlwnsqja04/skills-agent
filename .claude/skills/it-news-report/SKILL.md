---
name: it-news-report
description: 오늘 날짜의 IT 뉴스를 웹에서 검색해 모으고, 한국어 브리핑 보고서를 PDF 파일로 만들어 저장한다. 사용자가 "오늘 IT 뉴스", "IT 브리핑", "테크 뉴스 정리해 줘", "/it-news-report"처럼 요청할 때 사용한다.
allowed-tools: WebSearch, WebFetch, Write, Read, Bash(date *), Bash(python3 *), Bash(mkdir *)
---

# 오늘의 IT 뉴스 → PDF 브리핑

오늘 나온 IT 뉴스를 모아 한국어 보고서로 정리하고 PDF로 저장한다.
이 파일이 있는 폴더를 `SKILL_DIR`이라 부른다(`.claude/skills/it-news-report`).

## 0. 날짜 확인

`date "+%Y-%m-%d %a"`로 오늘 날짜를 확인한다. 이후 "오늘"은 이 날짜다.

## 1. 뉴스 수집

WebSearch를 **한 번에 여러 개 병렬로** 호출한다. 검색어에 오늘 날짜(예: `2026년 12월 22일`, `December 22 2026`)를 넣는다.

| 분야 | 검색어 예시 |
|---|---|
| AI | `AI 뉴스 {날짜}`, `AI news {date}` |
| 반도체·하드웨어 | `반도체 뉴스 {날짜}`, `semiconductor news {date}` |
| 빅테크·플랫폼 | `빅테크 {날짜}`, `Apple Google Microsoft news {date}` |
| 보안 | `보안 해킹 개인정보 {날짜}`, `cybersecurity news {date}` |
| 국내 IT·스타트업 | `IT 업계 {날짜}`, `네이버 카카오 삼성 SK {날짜}` |

규칙:
- **오늘(또는 최근 24시간) 기사만** 쓴다. 날짜를 확인할 수 없거나 이전 날짜면 버린다.
- 검색 결과 요약만으로 내용이 불분명하면 WebFetch로 원문을 열어 확인한다. 기사에 없는 내용을 지어내지 않는다.
- 같은 사건을 다룬 기사는 하나로 묶는다.
- 중요도 순으로 **7~10건**을 고른다. 결과가 부족하면 있는 만큼만 쓰고 `note`에 그 사실을 적는다.

## 2. 보고서 데이터 작성

보고서 내용을 JSON으로 `reports/it-news-{YYYY-MM-DD}.json`에 저장한다(현재 작업 폴더 기준, 폴더가 없으면 만든다). 디자인은 스크립트가 맡으므로 내용만 쓴다. HTML이나 마크다운 문법은 넣지 않는다.

```json
{
  "date": "2026-12-22 (월)",
  "highlights": ["가장 중요한 소식 한 줄", "두 번째 소식 한 줄", "세 번째 소식 한 줄"],
  "sections": [
    {
      "name": "AI",
      "items": [
        {
          "title": "기사 제목을 한국어로",
          "summary": "무슨 일이 있었는지 2~3문장 요약. 수치·회사명·발표 내용 등 구체적인 사실 위주.",
          "why": "왜 중요한가를 한 문장으로.",
          "source": "언론사명",
          "url": "https://원문링크"
        }
      ]
    }
  ],
  "insight": "오늘 뉴스들을 관통하는 흐름을 2~3문장으로.",
  "note": "선택: 수집 관련 참고 사항 (없으면 생략)"
}
```

- 분야(`sections`)는 `AI`, `반도체·하드웨어`, `빅테크·플랫폼`, `보안`, `국내 IT·스타트업` 순서로 쓰고, 기사가 없는 분야는 넣지 않는다.
- 영어 기사도 한국어로 요약한다.
- 모든 기사에 원문 링크를 단다.

## 3. PDF 만들기

```sh
python3 .claude/skills/it-news-report/scripts/make_pdf.py reports/it-news-{YYYY-MM-DD}.json
```

- 같은 폴더에 `it-news-{YYYY-MM-DD}.pdf`가 만들어진다(A4, Chrome 헤드리스로 인쇄).
- 실패하면 오류 메시지를 사용자에게 그대로 보여 준다. JSON 형식 오류라면 고쳐서 다시 실행한다.

## 4. 마무리

사용자에게 짧게 알린다: 수집한 기사 수, 한눈에 보기 3줄, PDF 파일 경로.

## (보류) 텔레그램 전송

텔레그램 전송은 나중에 연결할 예정이라 지금은 실행하지 않는다. 준비된 스크립트:
- `scripts/get_chat_id.py`: 봇에게 온 메시지에서 chat_id를 찾아 `SKILL_DIR/.env`에 저장
- `scripts/send_telegram.py <파일> | --test`: 텍스트를 HTML 모드로 전송(4096자 단위로 나눔)

설정 방법: `@BotFather`에서 `/newbot`으로 토큰 받기 → 봇에게 메시지 한 번 보내기 → `.env.example`을 `.env`로 복사해 토큰 넣기 → `get_chat_id.py` 실행 → `send_telegram.py --test`로 확인.
토큰은 비밀번호와 같다. `.env`는 git에 올라가지 않는다. 토큰을 대화나 보고서에 출력하지 않는다.
