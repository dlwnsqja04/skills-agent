# 팩트체크: 생성형 AI의 전력 소비
확인일: 2026-12-22

## 요약
✅ 3개 · ⚠️ 3개 · ❌ 0개 · ➖ 3개 (핵심 메시지 포함, 총 9개 항목)
수치(0.24Wh, 40Wh, 485→950TWh, +25%, 1/33)는 모두 원문과 맞다. 다만 "데이터센터 전체" 전력을 "AI 전력"처럼 쓴 곳(핵심 메시지, 5장 headline)과, 4장에 모델명(GPT-4o)이 빠진 점은 고쳐야 한다.

## 핵심 메시지
- 판정: ⚠️
- 확인한 주장: "질문 한 번은 작아져도, AI 전력의 합계는 5년 새 2배로 는다"
- 문제: IEA의 485→950TWh(약 2배)는 AI 전용이 아니라 **데이터센터 전체** 전력이다. IEA는 같은 기간 AI 특화 데이터센터 전력이 **약 3배**로 는다고 본다. 지금 문구는 대상(AI)과 배수(2배)가 어긋난다. 또 485→950은 1.96배라서 "약 2배"가 더 정확하다.
- 수정안: "질문 한 번은 작아져도, 데이터센터 전력은 5년 새 약 2배로 는다"
  (AI를 꼭 넣고 싶다면 "질문 한 번은 작아져도, AI 데이터센터 전력은 5년 새 3배로 는다". 단, 이 경우 5장 수치도 함께 바꿔야 한다)
- 근거: [B] "consumption from data centres roughly doubling from 485 TWh in 2025 to 950 TWh in 2030 … AI-focused data centres … tripling in this period"; [C] "AI-focused data centres … expected to triple between 2025 and 2030"

## 카드별 판정
### 1장
- 판정: ➖
- 확인한 주장: "작아진 한 번, 커지는 합계" / "숫자로 보는 생성형 AI의 전력 소비"
- 근거: 표지 문구라 사실 주장이 아니다. 내용 방향은 3·5·7장과 맞는다.

### 2장
- 판정: ➖
- 확인한 주장: "AI에 묻는 질문 하나" / 질문형 훅 문장
- 근거: 사실 주장이 없는 질문이다.

### 3장
- 판정: ✅
- 확인한 주장: "구글 Gemini 짧은 질문 1회의 중앙값(2025년 5월) 0.24Wh, TV를 9초 안 되게 보는 정도, 회사 자체 발표"
- 근거: [D] "the median Gemini Apps text prompt uses 0.24 watt-hours", "equivalent to watching TV for less than nine seconds", 각주 1 "considering data from May 2025", 각주 2 "have not been verified by an independent third-party". 같은 수치를 [A] OWID에서도 확인했다.

### 4장
- 판정: ⚠️
- 문제: 40Wh는 Epoch AI가 **GPT-4o**를 기준으로 10만 입력 토큰과 500 출력 토큰을 넣어 낸 추정치다. 그런데 본문에 모델명이 없어, 바로 앞 3장(Gemini)과 같은 모델 이야기로 읽힌다. highlight "최대"는 Epoch 원문 표현이 아니다(원문은 "around 40 watt-hours"이고, OWID가 "최대 길이 질문"으로 소개했을 뿐이다). 수치와 날짜는 맞다.
- 수정안: headline "길게 물으면 달라진다"(유지) / body "긴 문서(약 10만 토큰)를 넣으면 GPT-4o 질문 1회에 약 40Wh로 추정된다(Epoch AI, 2025년 2월)."(67자) / highlight "약 40Wh"
- 근거: [E] "100k input tokens and 500 output tokens would cost around 40 watt-hours"(GPT-4o 기준, 2025-02-07). [A] OWID도 "Maximum-length query(75,000 words) 약 40Wh(Epoch AI)"로 인용했다.

### 5장
- 판정: ⚠️
- 문제: 본문 수치는 맞다(485TWh→950TWh, IEA 2026). 하지만 headline "합치면 2배가 된다"는 AI 질문을 합친 양이 2배가 된다는 뜻으로 읽힌다. 실제로는 AI가 아닌 부분까지 들어간 **데이터센터 전체** 수치이고, 정확히는 1.96배다. 참고로 출처1(OWID)은 2030년 값을 945TWh(2025년 IEA 첫 보고서 값)로 적어 950TWh와 다르다. 950TWh를 직접 뒷받침하는 출처는 출처2다.
- 수정안: headline "데이터센터 전력 거의 2배"(14자) / body 유지 "전 세계 데이터센터 전력은 2025년 약 485TWh에서 2030년 약 950TWh로 늘 전망이다(IEA, 2026년)." / highlight 유지
- 근거: [C] 485TWh(2025)→950TWh(2030), 2030년 세계 전력 수요의 약 3%. [B] IEA 보고서 원문 PDF 요약에서도 "roughly doubling from 485 TWh in 2025 to 950 TWh in 2030". [A] 2025년 약 485TWh(1.5%), 2030년 945TWh.

### 6장
- 판정: ✅
- 확인한 주장: "마이크로소프트 총배출은 FY2025에 1년 만에 25% 늘었다. 회사는 데이터센터 확장을 주된 원인으로 꼽았다."
- 근거: [F] "Our total emissions (Scopes 1, 2, and 3) increased 25% year over year … driven primarily by the expansion of our datacenter infrastructure", "This report covers our fiscal year 2025". 참고로 원문은 비추가적 REC(재생에너지 인증서) 구매 중단도 요인으로 든다. 그래도 "주된 원인"이라는 표현은 정확하다.

### 7장
- 판정: ✅
- 확인한 주장: "질문 1회 에너지는 1년 새 33분의 1로 줄었다(구글). 그래도 쓰는 양이 늘어 전체 전력은 커진다."
- 근거: [D] "over a recent 12 month period, the energy … of the median Gemini Apps text prompt dropped by 33x"(2024년 5월→2025년 5월, 구글 자체 수치이고 외부 검증은 받지 않음). 전체 전력이 늘어난다는 점은 [B][C]에서 확인했다. 2025년 데이터센터 전력은 17%, AI 특화 데이터센터는 50% 늘었고 2030년까지 계속 늘 전망이다. "효율보다 빠른 수요"는 이 두 사실을 묶어 해석한 말로, 근거 범위 안에 있다.
- 참고: 33배는 구글 Gemini 한 회사의 수치다. 이것을 전 세계 수요와 맞대는 것이라는 점은 본문의 "(구글)" 표기로 드러나 있으므로 그대로 둬도 된다.

### 8장
- 판정: ➖
- 확인한 주장: "필요할 때, 짧고 분명하게" / "작은 한 번이 모여 큰 합계가 된다. 숫자를 알고 쓰면 쓰는 방식이 달라진다."
- 근거: 권유와 의견 문장이라 사실 판정에서 뺐다.
- 출처 점검: 출처1·2·4·6·9를 모두 직접 열어 확인했다. 각 출처는 인용한 카드 내용을 뒷받침한다. 단, 출처1은 2030년 값을 945TWh로 적고 있다(5장 참고). 출처 제목, 기관, 날짜, URL은 원문과 같다.

## 확인에 쓴 출처
[A] How much energy do data centers and artificial intelligence use? — Our World in Data, 2026-07-20, https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use
[B] Key Questions on Energy and AI (보고서 PDF, 검색 요약으로 확인) — IEA, 2026, https://iea.blob.core.windows.net/assets/3179f7f8-01f6-4dd6-bffa-c9f7b73f1dc9/KeyQuestionsonEnergyandAI.pdf (iea.org 페이지는 403으로 직접 열지 못함)
[C] AI's energy appetite is outpacing deployment of AI-based climate solutions: IEA — Eco-Business, 2026-05-11, https://www.eco-business.com/ms/news/ais-energy-appetite-is-outpacing-deployment-of-ai-based-climate-solutions-iea/
[D] Measuring the environmental impact of AI inference — Google Cloud Blog, 2025-08-22, https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference
[E] How much energy does ChatGPT use? — Epoch AI, 2025-02-07, https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use
[F] Responsibly building the AI future (2026 Environmental Sustainability Report) — Microsoft On the Issues, 2026-07-09, https://blogs.microsoft.com/on-the-issues/2026/07/09/responsibly-building-the-ai-future/
