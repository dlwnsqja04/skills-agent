# 자료조사: 생성형 AI의 전력 소비
조사일: 2026-12-22

## 한 줄 요약
AI 질문 한 번에 드는 전력은 0.24~0.34Wh 정도로 작아졌지만(기업 자체 발표), 이용량과 데이터센터가 빠르게 늘면서 전 세계 데이터센터 전력은 2030년까지 약 2배(약 950TWh)로 늘 전망이고, 빅테크 배출량과 물 사용도 함께 늘고 있다.

## 핵심 사실
1. 전 세계 데이터센터 전력 소비는 2025년 약 485TWh였다. 전 세계 전력의 약 1.5%이며, 암호화폐 채굴은 빠진 수치다. — 2025년 기준, IEA 2026년 보고서 [출처1][출처2]
2. IEA는 데이터센터 전력이 2030년 약 950TWh로 거의 두 배가 되고, 전 세계 전력 수요의 약 3%를 차지할 것으로 본다. — 2026년 업데이트 기준 [출처2][출처1]
3. AI 특화 데이터센터의 전력 소비는 2025년 한 해에만 50% 늘었다. 데이터센터 전체 증가율은 17%였다. — 2025년 기준 [출처2][출처3]
4. AI 특화 데이터센터는 2025년 약 155TWh를 써서 전 세계 전력의 약 0.5%를 차지했다. 2030년에는 약 465TWh로 늘 전망이다. — 2025년 기준, IEA 수치를 OWID가 정리 [출처1]
5. 구글이 측정한 Gemini 텍스트 질문 1회(중앙값)는 0.24Wh를 쓴다. TV를 9초 안 되게 보는 정도이고, 물은 0.26mL(약 5방울)가 든다. — 2025년 5월 데이터 [출처4]
6. 샘 올트먼은 ChatGPT 평균 질문 1회가 약 0.34Wh를 쓴다고 밝혔다. 오븐을 1초 남짓 켜는 정도이며, 산출 근거는 공개하지 않았다. — 2025년 6월 [출처5][출처1]
7. 예전 구글 검색 1회는 약 0.3Wh(0.0003kWh)로 알려져 있다. 다만 2009년 구글이 낸 아주 오래된 수치다. — 2009년 기준 [출처7][출처6]
8. 질문 길이에 따라 전력은 크게 달라진다. 긴 문서(약 1만 토큰)를 넣으면 약 2.5Wh, 약 10만 토큰이면 약 40Wh로 추정된다. — 2025년 2월 추정 [출처6]
9. 구글에 따르면 Gemini 질문 1회의 에너지는 1년 사이에 33분의 1로, 탄소는 44분의 1로 줄었다. — 2024년 5월~2025년 5월 [출처4]
10. 구글의 전력 수요는 2025년 37% 늘어 회사 역사상 가장 크게 증가했다. 운영 배출은 2% 줄었지만 공급망 배출은 25% 늘었다. — 2025년 실적, 2026년 6월 발표 [출처8]
11. 마이크로소프트의 총 배출량(Scope 1~3)은 1년 만에 25% 늘었다. 회사는 데이터센터 확장을 주된 원인으로 들었다. — 회계연도 2025(FY25), 2026년 7월 발표 [출처9]
12. 마이크로소프트는 2019년 문을 닫은 스리마일섬 원전 1호기(835MW) 전력을 20년 동안 사들이기로 했다. — 2024년 9월 계약, 2027년 재가동 예정 [출처10][출처12]
13. 빅테크 원전 계약은 모두 합쳐 최대 약 13GW다. 전부 실현돼도 2035년 예상 수요의 20%가 안 된다는 분석이 있다. — 2026년 6월 분석 [출처12]
14. 한국 상업용 데이터센터 전력 용량은 2020년 398MW에서 2025년 1,000MW를 넘었고, 2029년에는 1,569MW로 늘 전망이다. — 2026년 6월 보고서 [출처14]
15. 국내 민간 데이터센터의 73.4%가 수도권에 몰려 있다. 그런데 수도권 전력 자립도는 66%(서울 11.6%)로 전국 평균 108%보다 낮다. — 2024~2026년 보도 [출처14][출처15]

## 눈에 띄는 수치
- 485TWh → 950TWh: 전 세계 데이터센터 전력, 2025년에서 2030년 사이 약 2배 — IEA 2026 [출처2]
- 945TWh: 2025년 4월 IEA 첫 보고서의 2030년 전망. 현재 일본 전체 전력 수요와 비슷한 규모다 — 2024년 415TWh 기준 전망 [출처1][출처3]
- 미국 약 45~50%, 중국 25%, 유럽 15%: 데이터센터 전력 소비의 지역별 비중 — 2024년 기준 [출처3]
- 0.24Wh / 0.34Wh / 약 0.3Wh: Gemini 중앙값 / ChatGPT 평균(올트먼) / GPT-4o 추정(Epoch AI) — 2025년 [출처4][출처5][출처6]
- 약 3Wh: 2023년 널리 인용된 ChatGPT 질문 1회 추정치(de Vries). Epoch AI는 과대 추정으로 본다 — 2023년 추정 [출처6]
- 18.35Wh(최대 40Wh): 미국 로드아일랜드대 연구실이 추정한 GPT-5 중간 길이 응답 1회. GPT-4는 2.12Wh — 2025년 8월, 제3자 추정 [출처13]
- 0.10Wh: 같은 Gemini 질문을 GPU·TPU 전력만으로 계산한 값. 구글은 이 방식이 실제보다 낮다고 지적한다 — 2025년 5월 [출처4]
- 1,287MWh: GPT-3 학습 1회에 든 전력 추정치(배출 약 552tCO2e) — 2021년 논문 [출처11] (원문 표는 직접 확인하지 못함, 아래 주의점 참고)
- 약 0.31TWh: Grok 4 학습 전력 추정치(Epoch AI). 2025년 AI 전체 수요의 약 0.2%다 — 2025년 [출처1]
- 70만 L: GPT-3 학습 때 마이크로소프트 미국 데이터센터에서 직접 증발한 것으로 추정되는 담수 — 논문 2025년 3월 개정판 [출처16]
- 42억~66억㎥: 2027년 전 세계 AI의 물 취수량 전망 — 같은 논문 [출처16]
- 109억 갤런(+34%): 구글의 2025년 물 소비량. 2021년의 2배가 넘는다 — 2025년 실적, Axios 보도 (회사 원문으로는 직접 확인하지 못함) [출처8 관련 보도]
- 4,000억 달러 초과: 2025년 빅테크 자본지출. 2026년에는 75% 더 늘 전망이다 — IEA, 2026년 5월 보도 [출처2]
- 15~27GW: 2030년까지 데이터센터에 붙여 지을 수 있는 현장 가스발전 용량. 가스터빈 주문은 2025년 70% 늘었다 — IEA 2026 [출처2]
- 906MW → 7,343MW: 한전에 들어온 데이터센터 전기 사용신청 용량, 2023년에서 2027년 사이 약 8배. 실제로 공급 가능한 양은 그 절반이 안 된다 — 제11차 전력수급기본계획 인용 [출처15]
- 5.0TWh → 15.5TWh: 국내 데이터센터 실제 전력 소비 전망, 2023년에서 2038년 사이 — 파이낸셜뉴스 보도, 원출처 미명시 [출처15]

## 사례·인용
- 올트먼 블로그 원문: "the average query uses about 0.34 watt-hours, about what an oven would use in a little over one second, or a high-efficiency lightbulb would use in a couple of minutes." 물은 "about 0.000085 gallons ... roughly one fifteenth of a teaspoon" [출처5]
- 구글은 AI 질문당 에너지를 줄인 방법으로 다음을 든다. 전문가 혼합(MoE) 모델, 양자화, 추측 디코딩, 소형 모델(Flash), 자체 칩(Ironwood TPU는 첫 공개 TPU보다 에너지 효율 30배), 데이터센터 평균 PUE 1.09 [출처4]
- 마이크로소프트·Constellation: 2019년 경제성 문제로 닫은 스리마일섬 1호기를 'Crane Clean Energy Center'로 이름을 바꿔 다시 돌린다. 약 16억 달러가 들며, 이 가운데 미국 에너지부(DOE) 대출이 10억 달러다 [출처10][출처12]
- 구글·Kairos Power: 소형모듈원전(SMR) 여러 기에서 최대 500MW를 사기로 한, 세계 첫 기업 계약이다. 첫 원자로는 2030년, 나머지는 2035년까지 들어설 예정이다. TechCrunch는 2030년 일정이 "매우 낙관적"이라고 평가했다 [출처17]
- 메타: Constellation의 클린턴 원전 전력 1,121MW를 20년 동안 사기로 했다. Vistra(2.6GW), TerraPower(최대 2.8GW), Oklo(1.2GW)와도 계약했다 [출처12]
- 아마존: Talen Energy와 1.9GW 계약을 맺었다. X-energy와는 2039년까지 SMR 5GW 이상을 짓는 것이 목표다 [출처12]
- 데이터센터 업계(KDCC) 분석: 초고압 송전망과 변전소를 짓는 데 보통 10년 넘게 걸려, 단기 전력 병목을 서둘러 풀어야 한다 [출처14]

## 논쟁점·주의할 점
- **2030년 전망 945TWh와 950TWh**: 945TWh는 2025년 4월 IEA 첫 보고서(2024년 415TWh 기준) 수치이고, 950TWh는 2026년 업데이트(2025년 485TWh 기준) 수치다. OWID는 2026년 자료를 인용하면서도 945TWh로 적었다. 카드에는 최신값 "약 950TWh(약 2배)"를 쓰고 기준 시점을 함께 적을 것을 권한다.
- **데이터센터 전력 추정치는 기관마다 크게 다르다**: 2025년 기준 IEA는 약 485TWh(1.5%), Energy Institute(S&P Global 데이터)는 약 790TWh(2.5%)로 약 60% 차이 난다. 차이의 약 3분의 2는 암호화폐 채굴(150~200TWh)을 넣었느냐에서 나온다 [출처1].
- **질문 1회당 전력은 서로 바로 비교할 수 없다**: 구글 0.24Wh는 '중앙값', 올트먼 0.34Wh는 '평균'이다. 둘 다 회사가 직접 발표했고 외부 검증을 받지 않았으며, 질문 길이도 공개하지 않았다. 구글도 각주에서 독립 검증을 받지 않았다고 밝혔다 [출처4].
- **오래된 수치가 아직 돌아다닌다**: "ChatGPT는 검색보다 10배 많이 쓴다(3Wh 대 0.3Wh)"는 비교는 2023년 ChatGPT 추정치와 2009년 구글 검색 수치를 맞댄 것이다. 최신 추정으로는 둘 다 0.2~0.3Wh 수준이라 "10배"라는 표현은 낡았다. 다만 오늘날 구글 검색의 전력 수치는 공개되지 않았다(미확인).
- **추론형·최신 모델은 훨씬 더 쓸 수 있다**: GPT-5 18Wh 추정은 제3자 연구실의 추정이고, 방법론에 한계가 있다는 지적이 있다(Tom's Hardware). IEA는 AI 에이전트 요청을 약 1.1Wh, 추론까지 포함하면 약 50Wh로 본다(OWID 인용) [출처1][출처13]. 따라서 "질문 한 번은 아주 적은 전력"이라는 말은 짧은 텍스트 질문에만 맞는다.
- **학습보다 추론이 더 크다**: 기업들이 학습 전력을 거의 공개하지 않지만, AI 전체 에너지는 학습보다 추론(사용)이 대부분을 차지하는 것으로 보인다 [출처1].
- **GPT-3 학습 1,287MWh**: Patterson 외(2021) 논문 본문의 표 수치다. 논문 PDF를 직접 열지 못해 2차 인용(검색 결과, 2026년 리뷰 논문 표)으로 확인했다. 배출량은 PUE를 반영하기 전 502t, 반영하면 552t으로 자료마다 다르게 쓴다. 일부 언론이 쓴 "1,287메가와트"는 단위 오류다.
- **"100% 재생에너지"는 연간 상쇄 기준이다**: 구글과 마이크로소프트의 "전력 100%를 재생에너지로"는 연간 총량을 구매로 맞췄다는(matched) 뜻이다. 매 시간 실제로 무탄소 전력을 쓴다는 뜻이 아니므로 홍보 문구와 구분해야 한다.
- **구글 물 소비량이 출처마다 다르다**: Axios는 2025년 소비량을 109억 갤런(+34%)으로 보도했다. 구글 원문의 "77억 갤런 보충 = 소비량의 78%"로 역산하면 약 99억 갤런이다. 범위(담수만인지 등) 차이로 보이지만 미확인이다.
- **구글 총배출 증가율**: 원문에는 운영 -2%, 공급망 +25%만 나오고 총배출 증가율은 없다. 일부 언론은 "+18%"로 보도했다(미확인).
- **마이크로소프트의 2020년 대비 증가율**: 공식 블로그 본문에는 없다. 데이터 팩트시트 수치(FY20 1,288만t, FY25 2,029만t)로 계산하면 약 57% 늘었다는 검색 요약이 있었지만, 원문을 직접 확인하지 못했다(미확인). 카드에는 확인된 "전년 대비 25%"를 쓸 것을 권한다.
- **원전 일정은 불확실하다**: Crane 재가동은 출처에 따라 2027년(Carnegie 2026) 또는 2028년(2024년 TechCrunch)이다. 미국에서 상업 운전 중인 SMR은 아직 없다. 원전 계약은 대부분 2030년대 공급이 목표라 당장의 AI 전력 수요를 채우지 못한다 [출처12][출처17].
- **한국 수치는 기준이 제각각이다**: '전기 사용신청 용량'(7.3GW, 49GW 등 신청 기준에는 허수가 많다는 지적), 'IT 전력 공급 가능량'(1.5GW), '실제 소비량'(TWh)은 서로 다른 지표라 섞어 비교하면 안 된다. 2024~2025년 국내 데이터센터 실제 전력 소비량과 국가 전체 대비 비중은 공식 자료로 확인하지 못했다(미확인).
- **IEA 원문 접근 실패**: IEA 웹사이트는 접근이 차단돼(403) 직접 열지 못했다. IEA 수치는 IEA 보고서를 인용한 OWID, Carbon Brief, Eco-Business 원문으로 교차 확인했다.

## 출처
[출처1] How much energy do data centers and artificial intelligence use? — Our World in Data (Hannah Ritchie), 2026-07-20, https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use
[출처2] AI's energy appetite is outpacing deployment of AI-based climate solutions: IEA — Eco-Business, 2026-05-11 (IEA "Key Questions on Energy and AI" 인용), https://www.eco-business.com/ms/news/ais-energy-appetite-is-outpacing-deployment-of-ai-based-climate-solutions-iea/
  - 참고 원문(접근 차단): IEA, Key Questions on Energy and AI, 2026, https://www.iea.org/reports/key-questions-on-energy-and-ai / IEA, Energy and AI, 2025-04, https://www.iea.org/reports/energy-and-ai
[출처3] AI: Five charts that put data-centre energy use – and emissions – into context — Carbon Brief, 2025-09-15, https://www.carbonbrief.org/ai-five-charts-that-put-data-centre-energy-use-and-emissions-into-context/
[출처4] Measuring the environmental impact of AI inference — Google Cloud Blog, 2025-08-22 (기술 논문 arXiv:2508.15734), https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference
[출처5] The Gentle Singularity — Sam Altman 블로그, 2025-06-10 (게시일은 보도 기준), https://blog.samaltman.com/the-gentle-singularity
[출처6] How much energy does ChatGPT use? — Epoch AI (Josh You), 2025-02-07, https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use
[출처7] Powering a Google search (0.0003kWh, 약 0.2gCO2) — Google 공식 블로그, 2009-01-11 (원문은 직접 열지 못했고 eWeek 등 보도와 Epoch AI 인용으로 확인), https://www.eweek.com/news/green-minded-google-gets-red-faced-over-search-energy-consumption-claims/
[출처8] Read our 11th annual Environmental Report — Google 블로그, 2026-06-30, https://blog.google/company-news/outreach-and-initiatives/sustainability/2026-environmental-report/
  - 관련 보도(물 109억 갤런, 직접 열지 못함): Google's AI boom sends emissions, power use soaring — Axios, 2026-06-30, https://www.axios.com/2026/06/30/google-ai-boom-emissions-power-use
[출처9] Responsibly building the AI future — Microsoft On the Issues (Brad Smith, Melanie Nakagawa), 2026-07-09, https://blogs.microsoft.com/on-the-issues/2026/07/09/responsibly-building-the-ai-future/
[출처10] Constellation to Launch Crane Clean Energy Center, Restoring Jobs and Carbon-Free Power to the Grid — Constellation 보도자료, 2024-09-20, https://www.constellationenergy.com/news/2024/Constellation-to-Launch-Crane-Clean-Energy-Center-Restoring-Jobs-and-Carbon-Free-Power-to-The-Grid.html
[출처11] Carbon Emissions and Large Neural Network Training — Patterson 외 (Google·UC Berkeley), arXiv, 2021-04-21, https://arxiv.org/abs/2104.10350
[출처12] Beyond the Hype: Assessing Hyperscaler Nuclear Commitments Against U.S. Energy Realities — Carnegie Endowment for International Peace, 2026-06-02, https://carnegieendowment.org/research/2026/06/beyond-the-hype-assessing-hyperscaler-nuclear-commitments-against-us-energy-realities
[출처13] ChatGPT 5 power consumption could be as much as eight times higher than GPT 4 — Tom's Hardware, 2025-08 (로드아일랜드대 AI 연구실 추정 인용, 검색 요약으로 확인), https://www.tomshardware.com/tech-industry/artificial-intelligence/chatgpt-5-power-consumption-could-be-as-much-as-eight-times-higher-than-gpt-4-research-institute-estimates-medium-sized-gpt-5-response-can-consume-up-to-40-watt-hours-of-electricity
[출처14] "韓데이터센터 전력 수요 폭증…3년뒤 1.5GW 돌파" — 전자신문, 2026-06-01 (전자신문·한국데이터센터연합회 '한국 데이터센터 시장 2026~2029'), https://www.etnews.com/20260601000377
[출처15] 파이낸셜뉴스 데이터센터 전력 기사 — 파이낸셜뉴스, 2026-01-05 (제11차 전력수급기본계획 인용), https://www.fnnews.com/news/202601051811393187
[출처16] Making AI Less "Thirsty": Uncovering and Addressing the Secret Water Footprint of AI Models — Li, Yang, Islam, Ren, arXiv (v5), 2025-03-26, https://arxiv.org/abs/2304.03271
[출처17] New nuclear clean energy agreement with Kairos Power — Google 블로그, 2024-10-14, https://blog.google/outreach-initiatives/sustainability/google-kairos-power-nuclear-energy-agreement/ (일정 평가: TechCrunch, 2024-10-14, https://techcrunch.com/2024/10/14/google-signed-a-deal-to-power-data-centers-with-nuclear-micro-reactors-from-kairos-but-the-2030-timeline-is-very-optimistic)
