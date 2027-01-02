# 시니어 방송국 홈페이지 — 작업 기록

사용자와 함께 정한 내용을 모아 둔 문서입니다. 작업 전에 이 문서를 먼저 읽고, 새로 정한 것이 있으면 여기에 덧붙입니다.

## 일하는 방식
- 사용자는 초보 프로그래머입니다. 답은 **한국어**로, 쉽게 설명합니다.
- 사이트 수정, GitHub 올리기, 연결 스크립트 작성은 **Claude가 직접** 합니다. 사용자에게 파일을 고치라고 넘기지 않습니다.
- 사용자가 직접 해야 하는 일은 계정·설정처럼 Claude가 할 수 없는 것만 안내합니다 (예: GitHub Pages 켜기, 애드센스 가입, 도메인 구매).

## 전체 구조
- 저장소: `miwoon74/senior-broadcast-sites` (Public). `main`에 올리면 GitHub Actions가 사이트를 만들어 GitHub Pages에 게시.
- **도메인 (2026-10-29 구매, Cloudflare): 브랜드마다 따로** — `seniornewsbureau.com`(snb) · `todayspastnews.com`(tm) · `grandmawellnessrecipes.com`(gw). 주소 = 도메인/나라/ (예: grandmawellnessrecipes.com/kr/).
- 게시: Cloudflare Pages 프로젝트 3개(같은 이름)가 이 저장소 `main`을 보고 `python build.py --property=<브랜드>`로 각각 만듦. GitHub Pages(miwoon74.github.io/senior-broadcast-sites/)는 새 도메인으로 보내는 안내 페이지만(`tools/make_redirects.py`) — 같은 글이 두 주소에 있으면 검색에 불리.
- Cloudflare 키: 사용자 PC Windows 자격 증명 `SeniorNewsAutomation/CLOUDFLARE_API_TOKEN` (영역 DNS 편집 + Pages 편집). 설정 스크립트 `C:\Users\user\ControlTower\tools\cf_setup.py`, 상태 `cf_status.py`.
- 사이트끼리 이동: 모든 사이트 위 띠·아래 카드에 같은 언어의 다른 브랜드 링크("함께 운영하는 사이트").
- 생성기: `build.py` (Python + Jinja2 + Markdown). 설정은 `sites.json`, 기사는 `content/<사이트>/<코너>/`.

## 사이트별 결정 (2026-10-21 두 브랜드로 분리)
브랜드가 둘 → 도메인도 둘로 나눌 예정 (사용자 확인).

| 브랜드 | 사이트 | 이름 / 로고 | 코너 |
|---|---|---|---|
| ① SNB `snb` | 미국 `snb/us` | Senior News Bureau, SNB 로고 | 시니어 뉴스만, 신문 1면형, 헤더 노부부 사진(CC BY 2.0) |
| ① SNB | 일본 `snb/jp` | シニア放送局 (시니어 방송국 유지), SNB 로고 + 일본어 이름 | シニアニュース만, 정보 정리형, 헤더 1985년 노부부 사진(CC BY 4.0) |
| ② 타임머신 `tm` | 한국 `tm/kr` | 오늘의 과거 뉴스 | 과거 뉴스 |
| ② 타임머신 | 미국 `tm/us` | Today's Past News | Past News |
| ② 타임머신 | 일본 `tm/jp` | 今日のなつかしニュース | なつかしニュース |
| ③ 할머니 `gw` | 한국·일본·미국 `gw/kr` `gw/jp` `gw/us` | 할머니 건강레시피 / おばあちゃんの健康レシピ / Grandma Wellness Recipes | 레시피 (하루 1편) |

- 타임머신 3개 사이트는 같은 화면 구성(`home_tm.html`): 타임머신 헤더 → 오전 편성 → 오후 편성 → 지난 방송 필름 → 목록. 흑백TV 로고(화면 ◀◀, 특정 연도 없음), 나라별 글자판 로고 `static/tm-logo-<ko|en|ja>-<light|dark>.png`.
- 기사 폴더: `content/<브랜드>/<나라>/<코너>/`. 예전 주소 `/us/ /jp/ /kr/`는 새 주소로 자동 이동.
- `python build.py --property=snb` 또는 `--property=tm`으로 브랜드 하나만 만들 수 있음(도메인별 배포용). 도메인을 사면 각 브랜드를 따로 배포(Cloudflare Pages 2개 또는 저장소 분리 중 그때 결정).
- 일본 연호(昭和45年 등)는 서기로 자동 변환해 연도 표시.
- 예시 기사는 모두 범위(1970–2006) 안의 사건으로 교체. 범위 밖 사진(1969 여의도, 아폴로, 비틀스, 신칸센)은 제거.

## SNB 시니어 뉴스 영상 (2026-10-21)
- 미국·일본 시니어 뉴스 방송 영상은 매일 유튜브에 올라감. 2026-09-01 방송분부터 유튜브에도 쌓을 예정.
- 사이트 연결: 기사 파일의 `youtube: 영상ID` → 기사에 영상(눌러서 재생), 목록 썸네일·SNS 미리보기 이미지로 영상 썸네일 사용, 구글 영상 검색용 VideoObject 정보 자동 추가.
- `sites.json`의 `youtube_channel`에 채널 주소를 넣으면 사이트 아래쪽에 유튜브 채널 링크 표시 (채널 주소 받으면 Claude가 입력).
- 연결 스크립트에서 정할 것: 기사와 영상 ID를 짝짓는 방법(방송국 프로그램이 업로드 후 영상 ID를 기록하는지, 채널에서 날짜·오전/오후로 찾아오는지), 유튜브 설명란에 사이트 기사 주소 넣기(유튜브 → 사이트 → 상품 흐름).

## 오늘의 과거 뉴스 (타임머신) 규칙
- **2026-11-05 사용자 결정: 하루 6편·회차 1개** (나라마다). 아래 "하루 12개, 오전 6·오후 6"은 옛 규칙.
- **원고 기준(2026-11-05 사용자 승인)**: 그때를 추억하게 만드는 뉴스. ① 첫머리 "N年前の今日、YYYY年M月D日。"+사건 한 문장 ② 그 시절: 왜 특별했나·왜 열광했나(핵심 하나, 기록은 그 이유를 받침) ③ 이날: 무슨 일이 있었나, 궁금증이 커지게 ④ 지금: "今も" 지금까지 남은 것, 사실로 끝맺음. 아라비아 숫자, "その日" 금지, 지어낸 장면·시키는 말("胸に刻んで") 금지, 백과사전식 나열 금지. 극적인 부분은 자료 속 실제 이야기로(예: 왕정치-아라카와 첫 만남).
- **원고 작성자 = Claude 예약 작업**(사전 제작, 맥스 요금제 안). 무료 GPT-OSS는 기준을 못 따라 원고용으로 쓰지 않음. 원고는 영상 만들기 전에 사용자에게 먼저 보여 줌.
- **2026-11-05 자동화 설계**: 엔진이 자료 준비 후 `CLAUDE_TM_WRITE.json`에 올리고 대기 → Claude 예약 작업(03:37·15:37, PC `config\CLAUDE_TM_WRITER.md`)이 원고(**약 2분**, JP 560~640자)+사이트 글(`NN_blog.json`, JP 1,600~2,200자)을 씀 → 엔진이 음성·사진·영상·블로그. 방송 전날까지 없으면 엔진 AI. 예약 작업은 주간 한도 때문에 아직 꺼 둠(다음 대화에서 시험 확인 후 켬). 자세한 것·남은 일은 PC `ControlTower\AI_ROLES.md` 2026-11-05 16:00 항목.
- 선정: 연대를 억지로 채우지 않고 사건 크기 기준. 후보 출처(위키·위키데이터·'오늘은 무슨 날' 달력 5곳)가 빠지면 고르지 않음.
- **오늘로부터 56년 전 ~ 20년 전**의 같은 날짜 뉴스. 2026년 = 1970–2006, 2027년 = 1971–2007. 연도는 `sites.json`의 `years_back: [56, 20]`로 매번 자동 계산 (`{from}`, `{to}`).
- 하루 12개: **오전 6개, 오후 6개**. 파일 이름 `YYYY-MM-DD-am-01.md` … `am-06`, `pm-01` … `pm-06`.
- 기사 사진은 방송국에서 **검수를 거친 상업 사용 가능 사진**으로 들어옴 → 그대로 사용.
- 헤더 배경 = 지금 방송(오후가 있으면 오후)에서 사진이 있는 첫 기사. 타임머신 숫자는 그 방송 첫 기사의 연도까지 거꾸로 돈다.
- 지금 들어 있는 12개는 화면 확인용 예시(`sample: true`, 검색 제외). 실제 그날 뉴스가 아님.

## ③ 할머니 건강레시피 `gw` (2026-10-29 추가)
- 사이트 3개: `gw/kr` 할머니 건강레시피 · `gw/jp` おばあちゃんの健康レシピ · `gw/us` Grandma Wellness Recipes (유튜브 채널 이름과 같음). 로고·파비콘 = 유튜브 채널 프로필 그림(`static/gw-icon-<ko|ja|en>.png`).
- 화면(`home_gw.html`, `layout-gw`): 오늘의 레시피 카드(영상 + 제목 + 요약 + 레시피 보기) → 지난 레시피 목록, 옆에 추천 재료·광고. 색은 부엌의 녹색·주황.
- 코너 `recipe`, 하루 1편: `content/gw/<나라>/recipe/YYYY-MM-DD-am.md`.
- 사용자 결정(2026-10-29): 영상(쇼츠)은 이야기·전해 내려온 효능을 말하고 만드는 법은 캡션으로만 → **자세한 레시피는 사이트에서**. 유튜브 설명란·고정 댓글에 사이트 글 주소를 넣어 방문을 유도(쇼츠 화면에는 외부 링크 버튼을 넣을 수 없음).
- 2026-10-30 확인: **쇼츠는 설명란·댓글 링크가 눌리지 않음**(유튜브 고객센터). 눌리는 길 = 채널 프로필 링크·관련 영상. → 8개 채널 프로필에 각 브랜드 사이트 링크를 걸어 둠(할머니 "자세한 레시피", 과거·시니어 "기사 전문"). 영상 마지막 대사 = "자세한 레시피는 채널 프로필 링크에서".
- 영상은 레시피를 간단히(몇 인분 + 주재료), **사이트 글은 상세히**(모든 분량·단계·준비법·옛 책·연구·출처) — 사용자 결정 2026-10-30.
- 자동 게시: PC `YouTubePublisher\publisher\site_publish.py` — 업로드 승인(UPLOAD_APPROVED.json)된 회차의 blog_*.md 를 GitHub API 로 `content/gw/<나라>/recipe/<날짜>-am.md` 에 올림(prepare·upload 때 실행, 올라간 뒤 영상 ID 도 붙임). 키: Windows 자격 증명 `SeniorNewsAutomation/GITHUB_SITE_TOKEN`(이 저장소만, Contents 읽기·쓰기, 사용자가 `ControlTower\SAVE_GITHUB_KEY.cmd`로 저장). 유튜브 설명란에는 그 글 주소, 글이 아직 없으면 올리기 직전 사이트 첫 화면 주소로 자동 교체.
- 가져오기 도구: `tools/import_grandma.py <GrandmaWisdom\OUTPUT\REVIEW> [--preview] [--days=…] [--outbox=<YouTubePublisher\outbox>]` — 회차 폴더의 `blog_ko/ja/en.md`를 기사로 변환. 업로드 승인(UPLOAD_APPROVED.json)된 언어만 넣고, `--preview`면 검수 대기 표시(검색·RSS 제외). 미리보기는 저장소에 올리지 않음.

## 광고·제휴 자리
- 홈: 오전 편성 끝 / 오후 편성 끝마다 광고(`slot_top`, `slot_bottom`) + 추천 상품.
- 기사 페이지: 본문 바로 아래 **기사별 상품**(`product_name`, `product_url`, `product_note` — 연결 스크립트가 넣음) → 광고 → 공유 → 사이트 공통 추천 상품 → 사이드 광고.
- 나라별 광고 표기 문구 포함 (미국 FTC, 일본 【PR】, 한국 공정위).
- 운영 시작 전 `sites.json`의 `show_placeholders`를 `false`로 바꿔 점선 자리 표시를 끈다.

### 기사별 상품 추천 (결정, 2026-10-21)
- 사용자 결정: 기사를 확인하고 어울리는 상품을 골라 자연스럽게 유도. 어려우면 기본 상품을 넣어도 됨.
- 도구: `tools/pick_products.py` — Claude(Haiku)가 기사를 읽고 ① 상품을 붙일지(사고·참사·사망 등은 건너뜀) ② 검색어·상품 이름 ③ 한 줄 유도 문구를 정해 기사 파일에 `product_*` 필드로 기록. 방송국 연결 스크립트가 기사를 넣은 뒤 이 도구를 실행.
- AI 키가 없으면: 무거운 단어가 있는 기사는 건너뛰고, 나머지는 사이트별 기본 추천 상품(`affiliate_program.default_product`).
- 나라별 제휴 프로그램: 미국 Amazon.com, 일본 Amazon.co.jp, 한국 쿠팡 파트너스. 각 프로그램의 필수 고지 문구는 `affiliate_program.disclosure`.
- 링크가 없으면 상품 칸은 "제휴 링크 연결 대기"로 표시(자리 표시 켜진 동안만). 사용자가 제휴 프로그램에 가입하면 Amazon tag, 쿠팡 키를 받아 Claude가 설정.
- 예시 기사 3개(1980 컬러TV, 1982 프로야구, 1993 엑스포)에 고른 결과를 넣어 둠.

## 사진 규칙
- 실제 사진만, AI 그림은 피함. 퍼블릭 도메인이나 상업 사용 가능한 라이선스만 사용, 출처 표시.
- 과거뉴스 영상 사진 찾기(2026-11-05 하나로 정리): PC `HistoricalNews_1970\hn1970\shot_pool.py` 만 사용(사건 나라 기준 모든 출처 동시 검색 → 격자 확인 → 장면 배치, 빈 장면만 삽화). 일본 지역 기록관(adeac.jp)은 한국에서 막혀 Cloudflare 중계 `tm-image-relay`로 받음. 자세한 규칙은 PC `ControlTower\AI_ROLES.md` 2026-11-05 항목.
- 예외(2026-11-04 사용자 결정): **과거뉴스만** 쓸 수 있는 사진이 부족한 이야기에 AI 삽화(그 시절 신문 삽화풍, "AI 재현 일러스트" 표시) 허용. 공인은 공적 장면만, 사고·사건 피해자 얼굴 없음, 로고는 배경에 작게, 특정 사진 따라 그리기 금지(사진을 AI에 넣지 않음). 사이트 글에 들어갈 때도 같은 표시 유지.
- 지금 쓰는 사진 출처: 위키미디어 공용 (미 공군 1988 서울올림픽, 1971 광화문, CC BY 노부부 사진 2장).

## 9월분 기사 넣기 판단 (2026-10-22)
- 과거 날짜로 넣어도 구글은 실제 게시일 기준 → "운영 기간"이 늘어나는 효과는 없음. 메리트는 기사 양·내용.
- 오늘의 과거 뉴스: 적극 추천. 날짜별 기사는 매년 같은 날 다시 검색됨(날짜 사전이 핵심 자산). 나중에 나머지 날짜도 채우면 좋음.
- SNB 시니어 뉴스: 추천하되 선별. 유튜브 영상(9월부터 쌓임)과 짝이 되는 페이지, 기사 양에 도움. 시기가 지난 소식(기한·이번 주 변경 등)은 연결 스크립트에서 AI가 골라내 제외하거나 "○월 ○일 기준 정보" 안내를 붙임.

## 일정 (2026-10-21 정리, 라이브 날짜는 미정)
사용자 계획: 2026-09-01 방송분부터 기사를 쌓다가, 라이브 직전에 도메인·제휴 등을 준비. 제휴 링크(쿠팡·Amazon)는 라이브 직전에 넣음.
Claude 제안: 도메인만은 기사 쌓기 시작 시점으로 앞당기기 (검색 이력·애드센스 심사에 유리, 주소 이전 손실 방지). 사용자 결정 대기.
2026-10-21 갱신: 사용자가 지난 기사(9월 1일~) 한 달치를 2~3일 안에 넣을 수 있다고 함 → 도메인은 몰아넣기 전에 바로 구매 권장(.com 하나, /us /jp /kr). 애드센스는 몰아넣은 뒤 2~3주 매일 업데이트가 이어진 다음 신청. 기사 전달 방법(폴더 연결 또는 zip 업로드)은 사용자 답변 대기.

1. 지금 ~ 방송국 프로그램 완성: 사이트 틀 완료. 대기.
2. 방송국 연결 (경로 받으면 바로): 연결 스크립트 작성 → 2026-09-01부터 쌓인 방송분 한꺼번에 가져오기 → 이후 매일 자동. 예시 기사 삭제. 상품은 "고르기만"(링크 없이) 미리 실행.
3. 기사 쌓기 기간: (제안) 도메인 구매·연결 → 구글 서치콘솔·네이버 서치어드바이저 등록, 사이트맵 제출 → 점선 자리 표시 끄기. 기사 품질 점검.
   - 애드센스: 도메인 연결 후 기사가 약 한 달(하루 12개 기준) 쌓이면 바로 신청 (기한 조건이 없고, 거절 시 재신청 시간이 필요하므로 라이브 전으로 앞당김). 신청 전 연락처 메일을 실제 주소로 교체(사용자에게 받기), 기사 품질 점검.
4. 라이브 2~4주 전: 쿠팡 파트너스 가입, Amazon.co.jp 어소시에이트 신청(사이트 심사 있음).
5. 라이브 직전: Amazon.com 어소시에이트 가입(가입 후 180일 안에 판매 3건 조건이 있어 마지막에). 받은 tag·키로 Claude가 링크 연결, 광고 번호 입력.
6. 라이브 후: 클릭·수익 확인하며 상품 추천 개선, 한국어 시니어뉴스 추가 여부 결정.

## 방송국(타임머신) 인계 (2026-10-22)
- 최종 인계 문서: `C:\Users\user\HistoricalNews_1970\reports\TIME_MACHINE_CLAUDE_MANUAL_IMPORT_20260901.md` (사용자 PC, 이 문서만 보면 됨)
- 기본 폴더: `C:\Users\user\HistoricalNews_1970\data\timemachine`
- 9월 1일분: 한국·일본·미국 블로그 각 12편, 사진 관련 JSON·Markdown 국가별 12편 생성 완료. **공개 게시 승인 전(검수 대기)** → 승인 전에는 사이트에 공개하지 않음.
- 운영 규칙: 라이브 전 국가별 12편씩 수동 픽업 / 라이브 후 오전 6·오후 6 각각 수동 픽업 / 사진은 실제 파일이 있고 사용 승인된 경우만 / 업로드는 파일 준비 확인 후 수동 진행.
- 2026-10-22: PC 연결됨 → Claude가 PC 폴더에서 직접 파일을 가져옴.

### 수동 픽업 도구 (2026-10-22)
- `tools/import_timemachine.py <날짜 폴더> [--preview] [--slot=am|pm|all]` — 목록 JSON(`CLAUDE_SITE_MANUAL_IMPORT_*.json`) 기준으로 `NN_website_illustrated.md` + `NN_visuals.json`을 `content/tm/<kr|jp|us>/past/YYYY-MM-DD-am|pm-NN.md`로 변환.
- 안전장치: 파일 하나라도 없으면 중단 / 공개 승인(`publication_ready`·`publication_approval`) 전이면 `--preview` 없이는 중단 / 같은 `source_id` 중복 등록 안 함 / 사진은 파일이 있고 `publish_ready=true`인 것만(대체 없음), 실제 사진·AI 삽화 캡션 구분 / "공개 보류" 표시 줄 제거 / 출처 URL을 "참고 자료"로 붙임.
- `--preview`로 넣은 원고는 `review:` 표시 → 기사 위 "검수 대기" 문구, 검색 제외(noindex), RSS 제외.
- 기사 파일 `year:` 필드 추가(제목에 연도가 없어도 타임머신 숫자·연도 표시).
- **미리보기는 저장소에 올리지 않음** (main에 올리면 바로 공개됨). 비공개 Claude 페이지로만 보여 줌.
- 2026-09-01분 미리보기 완료(36편). 사진 사용 가능 1장(미국 오전 1). 한국 06 사진(1973 지하철 공사 시찰)은 publish_ready=false라 제외. 검수 경고 붙은 원고 다수 → 사용자 검수·승인 대기.

## 남은 일
1. **방송국 프로그램 연결** — 사용자 프로그램이 아직 미완성(2026-10-21). 완성되면 사용자가 폴더 경로를 알려줌 → Claude가 기사·사진·기사별 상품을 위 형식으로 `content/`에 넣고 GitHub에 올리는 스크립트를 작성.
   - 그때 확인할 것: 기사 저장 형식, 사진 위치와 라이선스 정보 위치, 미국·일본 과거 뉴스도 하루 12개인지.
2. ~~도메인 구매 및 연결~~ — 완료(2026-10-30): 세 도메인 모두 Cloudflare Pages로 공개, www 포함, 예전 github.io 주소는 새 도메인으로 이동 확인.
   - 구글 서치콘솔 완료(2026-11-03): 세 도메인 '도메인 속성'으로 소유 확인(Cloudflare TXT, `ControlTower\tools\cf_verify_txt.py` — TXT 지우면 확인 풀림), 사이트맵 8개 제출(snb us·jp / tm kr·us·jp / gw kr·jp·us, 모두 '성공').
   - 네이버 서치어드바이저(2026-11-03): Claude 브라우저에서는 열 수 없음(안전 제한) → 사용자가 사이트 3개 등록, 'HTML 태그' 값을 받아 `sites.json` properties[].naver_site_verification 에 넣음(첫 화면 root.html 메타 태그, 세 도메인 실제 반영 확인) → 사용자가 소유확인·사이트맵 제출(나라별 전체 주소 https://<도메인>/<kr|jp|us>/sitemap.xml) — 2026-11-03 사용자 완료.
   - IndexNow(2026-11-04): 열쇠 `sites.json indexnow_key` → 빌드 때 각 도메인 맨 위에 `<열쇠>.txt`. `.github/workflows/indexnow.yml` 이 content/ 에 글이 올라오면 `tools/indexnow.py` 로 새 글·첫 화면·목록·사이트맵 주소를 Bing·네이버·Yandex 등에 바로 알림(예시·검수 대기 글 제외, Cloudflare 게시 확인 뒤 보냄).
   - Bing 웹마스터 도구(2026-11-04 완료): 사용자가 로그인·구글 허락 → 서치콘솔에서 세 도메인 가져옴, 사이트맵 8개 Claude가 제출. IndexNow 첫 전송(할머니 30주소) 202 받음.
   - 일본 야후 = 구글 검색 엔진 사용 → 서치콘솔로 충분. 라쿠텐은 검색이 아니라 일본 제휴(楽天アフィリエイト) 후보.
   - SNS 미리보기 그림: 사진 없는 글은 사이트 헤더 사진 → 없으면 사이트 아이콘(전에는 깨진 주소였음).
3. 제휴 프로그램 가입(사용자 명의: Amazon 어소시에이트 미국·일본, 쿠팡 파트너스) → 받은 tag·키를 Claude가 설정
4. 애드센스 신청 → `ads` 번호 입력, 구글 서치콘솔·네이버 서치어드바이저 등록.
5. 한국어 시니어뉴스 추가 여부 결정.

## 사이트 글 자동 게시 — 세 브랜드 (2026-10-30)
- 사용자 결정: 시니어·과거뉴스도 블로그 원고가 있다 → 과거뉴스는 처음 방식(website 원고+사진)을 살리고, 시니어는 **공식 통계·그래프로 자세하고 충실하게**.
- 게시 도구(PC): `YouTubePublisher\publisher\site_publish.py` v2 — 업로드 승인(UPLOAD_APPROVED.json)된 회차만, 바뀐 파일을 모아 **커밋 1개**로 main 에 올림(Git Data API). 영상이 올라가면 영상 ID를 넣어 다시 올림. `--dry-run --all` 은 시험(올리지 않음).
  - 할머니: `content/gw/<kr|jp|us>/recipe/<날짜>-am.md`
  - 과거뉴스: `content/tm/<kr|jp|us>/past/<날짜>-<am|pm>-NN.md` + `images/`. 원고 = HistoricalNews `hn1970/tm_blog.py`(daily_pipeline 의 blog 단계, AI 없음): 보정 원고 4단 + 방송과 같은 자동 검수 통과 사진(사건 당시 사진 아니면 캡션에 표시) + 자체 그래픽(지도·숫자) + 추억 기사만 '그때 vs 지금' 물가표(출처 포함) + 그날 다른 신문 제목 + 참고 자료. **보정 안 된 엔진 초안은 올리지 않음.** 제목은 Claude 보정 때 `blog_title`.
  - 시니어: `content/snb/<jp|us>/senior/<날짜>-<am|pm>-NN.md`. 원고 = `LOCAL_BRIEF\<JP|WEST>\<YYYYMMDD>\<SLOT>\BLOG_FINAL\ARTICLE_NN.md` — 엔진 `snb_blog_final.py`(2026-10-30 확정): 방송 원고(Gemini + 구글 검색으로 쓴 사실·숫자·출처)를 Gemini가 넓혀 씀(따로 검색 안 함, 원고에 없는 숫자 금지, 그래프 숫자도 원고와 대조) → Groq gpt-oss가 검수 헌법 기준으로 검사(원고와 일치한 숫자는 손대지 못함). 기준 `LOCAL_BRIEF\BLOG_FINAL_GUIDE.md`. 사진 = 블로그 꾸러미의 Pexels 사진(“イメージ写真” 표시).
- 그래프: 기사 본문에 ```chart {json}``` 블록 → `tools/charts.py` 가 SVG로(넓은 화면 세로 막대 / 휴대폰은 가로 막대, 다크 모드 색 따로, '표로 보기' 포함). 색 --chart-1/--chart-2 (검증 통과).

## 시청자 유도 흐름 (2026-11-01 사용자 결정 "추천대로")
- 설계 문서: Claude 문서 「시청자 유도 흐름 설계 (세 방송국)」(9절 GPT 보완 반영, 10절 실행 순서).
- 결정: 엑스는 **일본어 계정 1개로 먼저**(일본이 인구 대비 엑스 이용률 최고) → 성과 보고 영어 추가. 엑스 한 달 시험 **한다**(월 약 80달러 상한, 방문 1명당 0.5달러 넘으면 2주 만에 중단). 첫 시험 = 일본 과거뉴스 완결형 맛보기 + 일본 시니어뉴스 숫자 1개 맛보기. 받아보기(LINE부터, 주 2~3회)는 2~3주 뒤.
- 페이스북 페이지(2026-11-04 사용자 생성): Senior News Bureau https://www.facebook.com/seniornewsbureau (방송 및 미디어 회사, 웹사이트 seniornewsbureau.com/us/). `sites.json` snb/us `facebook_page` → 아래쪽 Facebook 링크. 인스타그램 비즈니스 계정 연결·자동 게시(Meta 앱)는 다음 단계. 프로필·커버 그림 PC `Downloads\SNB_facebook`.
- 인스타그램(2026-11-04): **@seniornewsbureau** (snbheadquater@gmail.com, 비즈니스 계정, 페이스북 페이지에 연결). `sites.json` snb/us `instagram` → 아래쪽 Instagram 링크.
- Meta 자동 게시 연결(2026-11-04 완료): Meta 앱 「SNB Social Publisher」(id 1605837300708384, 권한 pages_manage_posts·pages_read_engagement·pages_show_list·business_management·instagram_basic·instagram_content_publish). 페이지 토큰은 PC Windows 자격 증명 `SeniorNewsAutomation/META_PAGE_TOKEN_SNB_US`, 페이지·인스타 ID는 `ControlTower\config\meta_pages.json`. 연결 도구 `ControlTower\tools\meta_connect.py`(값은 사용자가 창에 직접 붙여 넣음). 다음: 게시 스크립트(사용자 승인 후 게시, 첫 글은 미리보기).
- 나머지 SNS(2026-11-04 사용자 결정): 사이트 1개 = 페이스북 페이지 1개 + 인스타 1개(인스타 자동 게시는 페이지 연결 필수). 남은 7세트(snb/jp, tm kr·jp·us, gw kr·jp·us)는 **사용자가 시간 날 때** 만듦 → 말하면 Claude가 그때 프로필·커버 그림을 만들고 안내, `meta_connect.py <사이트> "<페이지 이름>"`으로 연결. 새 계정은 하루 1~2개 게시로 시작.
- 일본 시니어 SNS(2026-11-04): 페이스북 페이지 **シニア放送局** (페이지 id 1461963686999930, 주소 facebook.com/profile.php?id=61595950992970, 카테고리 방송 및 미디어 회사, 「詳しくはこちら」 버튼 → seniornewsbureau.com/jp/, 그림 PC `Downloads\SNB_facebook_jp`) ↔ 인스타 **@seniornewsbureau_jp** (가입 메일 snbheadquater+jp@gmail.com) 연결 확인. 미국 연결 그대로. 자동 게시 열쇠 저장 완료(`SeniorNewsAutomation/META_PAGE_TOKEN_SNB_JP`, meta_pages.json snb_jp, 인스타 id 17841471861229119). sites.json snb/jp 에 facebook_page·instagram 링크. 주의: Claude 앱 브라우저에 로그인된 인스타 계정을 페이스북이 가져가므로, 새 인스타 연결 전 그 브라우저 인스타를 새 계정으로 로그인해 둘 것(로그인 창은 사용자가 직접 눌러야 열림).
- 일본 과거뉴스 SNS(2026-11-04): 페이스북 페이지 **今日のなつかしニュース** (주소 facebook.com/profile.php?id=61595917694630, 카테고리 TV 방송사, 「더 알아보기」 버튼 → todayspastnews.com/jp/, 그림 PC `Downloads\TM_facebook_jp`). ↔ 인스타 **@todayspastnews_jp** (가입 메일 snbheadquater+tmjp@gmail.com, 비즈니스 계정·TV 방송사, 연결 확인). sites.json tm/jp `facebook_page`·`instagram`. 자동 게시 열쇠 저장 완료(`SeniorNewsAutomation/META_PAGE_TOKEN_TM_JP`, meta_pages.json tm_jp, 페이지 id 1337606066114035, 인스타 id 17841431330945466). 2026-11-05 Meta 앱 권한을 '모든 현재 및 향후 페이지·비즈니스·인스타'로 바꿈 → 앞으로 만드는 페이지는 탐색기 설정 수정 없이 열쇠만 받으면 됨. 인스타 프로필 사진·소개 글은 Claude가 웹에서 넣음(링크 칸은 휴대폰 앱에서만 → 사용자가 넣음).
- 미국 과거뉴스 SNS(2026-11-05): 페이스북 페이지 **Today's Past News** (주소 facebook.com/profile.php?id=61596370224932, 카테고리 TV 방송사, 「더 알아보기」 버튼 → todayspastnews.com/us/, 그림 PC `Downloads\TM_facebook_us`). ↔ 인스타 **@todayspastnews_us** (가입 메일 snbheadquater+tmus@gmail.com, 비즈니스 계정·TV 방송사, 연결 확인). sites.json tm/us `facebook_page`·`instagram`. 자동 게시 열쇠 저장 완료(`SeniorNewsAutomation/META_PAGE_TOKEN_TM_US`, meta_pages.json tm_us, 페이지 id 1363492880188494, 인스타 id 17841472471951302). 인스타 프로필 링크 칸은 휴대폰 앱에서 사용자가 넣음.
- 한국 과거뉴스 SNS(2026-11-11): 페이스북 페이지 **오늘의 과거 뉴스** (facebook.com/profile.php?id=61596578845363, TV 방송사, 「더 알아보기」→ todayspastnews.com/kr/, 그림 노예2 ControlTower\SNS_SETUP·jeff Downloads\SNS_SETUP) ↔ 인스타 **@todayspastnews_kr** (snbheadquater+tmkr@gmail.com, 비즈니스·TV 방송사, 연결 확인). sites.json tm/kr facebook_page·instagram. 작업은 jeff 크롬 + Claude in Chrome 확장으로 함(노예2 앱 브라우저는 페이스북 로그인 없음). 자동 게시 열쇠 저장 완료(META_PAGE_TOKEN_TM_KR, 페이지 id 1342234105649743).
- 한국 할머니 SNS(2026-11-11): 페이스북 페이지 **할머니 건강레시피** (facebook.com/profile.php?id=61596066857745, 「더 알아보기」→ grandmawellnessrecipes.com/kr/, 그림 SNS_SETUP GW_KR_*) ↔ 인스타 **@grandmarecipes_kr** (snbheadquater+gwkr@gmail.com, 비즈니스·음식 및 음료, 연결 확인). sites.json gw/kr facebook_page·instagram. 자동 게시 열쇠 저장 완료(META_PAGE_TOKEN_GW_KR, 페이지 id 1422304997636706).
- 일본 할머니 SNS(2026-11-11): 페이스북 페이지 **おばあちゃんの健康レシピ** (facebook.com/profile.php?id=61596247989237, 주방/요리, 「더 알아보기」→ grandmawellnessrecipes.com/jp/, 그림 SNS_SETUP GW_JP_*) ↔ 인스타 **@grandmawellness_jp** (snbheadquater+gwjp@gmail.com, 비즈니스·음식 및 음료, 연결 확인). sites.json gw/jp. 자동 게시 열쇠 저장 완료(META_PAGE_TOKEN_GW_JP, 페이지 id 1374215745783330).
- 미국 할머니 SNS(2026-11-11): 페이스북 페이지 **Grandma Wellness Recipes** (facebook.com/profile.php?id=61596086476950, 주방/요리, 「더 알아보기」→ grandmawellnessrecipes.com/us/, 그림 SNS_SETUP GW_US_*) ↔ 인스타 **@grandmawellness_us** (가입 때 오타 garand… → 11-11 Claude가 고침, 가입 메일은 snbheadquater+guus@gmail.com(오타 그대로), 비즈니스·음식 및 음료, 연결 확인). sites.json gw/us. 자동 게시 열쇠 저장 완료(META_PAGE_TOKEN_GW_US, 페이지 id 1492852860570104).
- 2026-11-11 열쇠 옮기기: 페이스북은 jeff 크롬에만 로그인됨 → jeff `ControlTower\META_KEYS_EXPORT.cmd`(tools\meta_keys_move.py export: 시크릿·토큰 붙여 넣고 짧은 암호로 잠근 파일) → Claude가 노예2로 옮김 → 노예2 `META_KEYS_IMPORT.cmd`(암호 입력, 자격 증명 저장 후 파일 삭제). 8개 사이트 열쇠 모두 노예2에 있음(만료 없음 확인). 앱 권한이 모든 페이지라 탐색기에서 페이지 선택 창이 안 뜨는 게 정상. 앱 설정의 시크릿 칸은 복사가 막혀 있음.
- 2026-11-11 점검(Graph API): 인스타 8개 모두 페이지에 연결·프로필 사진·링크(각 사이트 주소) 확인 완료. 휴대폰 앱 계정 추가는 목록에 안 뜨면 "다른 프로필 사용"으로 직접 입력.
- 한국: **밴드** 2개 만듦(2026-11-11, snb 계정, 노예2 앱 브라우저에 로그인): **오늘의 과거 뉴스** https://band.us/band/105074467 · **할머니 건강레시피** https://band.us/band/105074530 — 둘 다 공개 밴드, 커버 `tools/band_assets/band_*_kr.jpg`(정사각형), 소개 글+대표 사이트(todayspastnews.com/kr/ · grandmawellnessrecipes.com/kr/). 밴드 Open API `/v2.2/band/post/create`로 자동 게시 가능(다음 단계: 밴드 개발자 앱 등록·열쇠). **네이버 블로그는 보류**(자동 글쓰기 API 종료, 사이트 글 복사는 중복 글로 불리 — 하더라도 짧은 소개+링크만).
- 엑스 계정(2026-11-03 사용자 생성): **@snb_newsbase** (일본어, 과거뉴스·시니어뉴스 공용). `sites.json` 사이트별 `x_account` — snb/jp·tm/jp 에 넣음 → 아래쪽 X 링크, `twitter:site` 메타, 공유 버튼 `via=`. 영어 계정 생기면 us 사이트에 넣음.
- 원칙: 쇼츠·릴스는 그 자체로 끝나는 내용, 사이트 유도는 링크가 실제로 눌리는 곳(긴 영상 설명란·고정 댓글, 페이스북·엑스 본문, 메일·LINE)에서만. 방송국 제작 코드는 건드리지 않고 완성물만 읽어 게시. 모든 외부 게시는 사용자 승인 후.
- P0 적용(2026-11-01): 기사 페이지에 **"이 회차의 다른 이야기"**(같은 날·같은 오전/오후 기사 목록, n/전체, 다음 이야기 버튼 — 기사 2개 이상일 때)와 **"함께 보면 좋은 다른 방송"**(같은 언어의 다른 브랜드, 태그 겹치는 글 → 없으면 그 브랜드 최신 글, 브랜드당 1개, 샘플·검수대기 제외, 각 도메인 절대주소). build.py `FLOW_LABELS`, `make_cross_index`, `cross_for`.
- 확인된 문제: 과거뉴스·시니어 사이트에 실제 글이 아직 안 올라옴(과거뉴스는 10/21 예시 글만, 시니어는 3개). 할머니만 자동 게시 중 → site_publish 연결 점검 필요(P0).

## 사이트 영상 = 맛보기 → 유튜브로 (2026-11-13 사용자 결정)
- 목적: 사이트에서 다 보지 않고 유튜브로 가게 해 조회·구독·추천을 유튜브 채널에 쌓기.
- 시니어·과거뉴스(긴 영상): 섬네일 누르면 사이트 안에서 **45초**만 재생(build.py `PREVIEW_SECONDS`, 앞으로 건너뛰어도 45초에서 멈춤) → 끝 화면 "전체 영상은 유튜브에서 보기"(45초부터 이어서) / "처음부터 다시 보기".
- 할머니(쇼츠): 끝까지 재생 → 끝 화면 "다른 레시피도 보세요" = 같은 사이트의 다른 영상 3개(최신순, 누르면 유튜브 쇼츠) + "채널에서 레시피 더 보기".
- 만든 곳: `templates/macros.html` video(끝 화면은 `<template class="video-end">`, 나라별 문구 build.py `VIDEO_LABELS`), `static/site.js` playVideo(유튜브 IFrame API, 못 받으면 예전처럼 end 초만 붙인 iframe), `style.css` 끝 '영상 맛보기 끝 화면'.
- `sites.json` youtube_channel 8개 채널 주소 넣음(@snbnews_en·_jp, @timemachinenews_kr·_jp·_en, @grandmarecipes_kr·_jp·_en) → 사이트 아래 YouTube 링크도 켜짐.
- 주의: 과거뉴스 영상은 유튜브 '퍼가기 허용'이 꺼져 있었음(2026-11-13 확인) → 꺼져 있으면 사이트 안에서 재생 안 됨.

- **2026-12-26 사용자 "사이트에서 봐도 유튜브 시청시간 올라가면 사이트로 보내자" → 바꿈**: 사이트 안에 넣은 영상 재생도 유튜브 조회·시청 시간(유입 경로 '외부')에 들어감 → 시니어·과거뉴스 긴 영상 45초 멈춤 없앰(`PREVIEW_SECONDS = 0`), 끝까지 재생. 끝 화면 = 같은 사이트 다른 이야기 3개(**사이트 기사 페이지로**) + 유튜브 구독 버튼 + 다시 보기. 할머니 쇼츠 끝 화면의 다른 레시피도 유튜브 대신 사이트 기사로. 8개 채널 최근 영상 퍼가기 모두 켜짐 확인. **사용자: 일주일만 보고 안 오르면 유튜브로 다시 연결** → 2027-01-02 10:10 판정 예약(유입 경로 '외부' 시청 시간 12/19~25 대 12/26~01/01, DJ 분리로 전체 시청 시간은 비교 기준 아님). 안 오르면 PREVIEW_SECONDS=45·끝 화면 유튜브로 되돌림.
- **2027-01-02 판정: 안 오름 → 되돌림.** 유입 경로 '외부'(사이트 등에서 본 것) 합계 — 시니어 일·미, 과거뉴스 한·일·미: 12/19~25 조회 65·시청 24분 → 12/26~ 38·12분(분석 자료는 12/30 까지라 5일치, 하루 평균으로도 9.3→7.6회). 할머니 3개 6→7회. 사이트 안 재생 자체가 하루 10회 안팎이라 시청 시간에 주는 영향이 거의 없음. build.py PREVIEW_SECONDS=45, macros.html 긴 영상 끝 화면 '전체 영상은 유튜브에서'(45초부터 이어서)·쇼츠 끝 화면 다른 레시피는 유튜브 쇼츠로(커밋 b3bb854 되돌림).

## 디자인 검사 도구 (2026-11-02)
- 2026-11-04 아래 메뉴 아이콘 → Lucide(ISC, 상업 사용 가능). 방송 그래프 예시: ECharts(Apache-2.0)로 실제 11/4 그래프 3개를 다시 그려 비교(순위를 막대 높이로 그리면 6위가 5위보다 커 보이는 문제, 출처 줄에 그래프와 관계없는 자료가 붙는 문제, 결론 문장 두 번 나오는 문제 발견) → 사용자 결정 대기.
- 사용자 요청: Taste Skill · Impeccable · Ponytail 이 방송국에 도움이 되는지 확인하고 필요하면 사용.
- **Impeccable 검사기 사용**(`npx impeccable detect <html>`, 무료·키 없음, 웹 화면 전용): 실제 브라우저(Playwright)로 다시 확인한 문제만 고침.
  - 할머니 '레시피 보기' 버튼 글자 대비 2.8:1(밝은 화면)·1.5:1(어두운 화면) — 원인 `.shell a { color: inherit }` 가 버튼 글자색을 덮음 → `a.gw-btn`.
  - 기사 아래 '다음 이야기' 버튼 2.8:1 — 같은 원인 → `a.edition-next`.
  - 과거뉴스 첫 화면 날짜 패의 '과거 뉴스' 10px·'오후 편성' 12.6px → 최소 13px·14px, 흐림 제거. 어두운 화면 로고 작은 빨간 글자 3.6:1 → #ec7a64.
  - 공유 버튼: LINE·네이버 초록 위 흰 글자 2.3:1 → 짙은 글자, 페이스북 파랑 한 단계 짙게.
  - 2026-11-02 사용자 요청 "AI 티 나는 디자인 다 수정(기능은 해치지 말고)" → 고침:
  - 사선 줄무늬(과거뉴스 썸네일 위 띠)·필름 구멍 줄무늬 → 단색 띠 / 로고 대체 동심원 그라데이션 → 단색 원.
  - 한쪽 굵은 색 테두리(상품 칸·샘플 안내·지난 레시피 머리·일본 기사 소제목·오늘의 레시피 카드·일본 옆 카드) → 없애거나 가는 선·밑줄로. 인용문 4px → 2px, 페이지 머리 밑줄 4px → 2px.
  - 사진 출처 10.4px → 13px, 사진 위 작은 글 자간 넓힘 제거, 기사 소제목 크기 단계 본문→h3→h2 각 1.25배.
  - 한국어·일본어 글의 줄표(—) → `build.py cjk_dashes`: 제목 줄은 가운뎃점, 문장 끝 뒤는 마침표, 쌍점이 이미 있으면 쉼표, 나머지는 쌍점. 원고 파일은 그대로, 화면에서만 바꿈.
  - 남은 경고는 검사기 오판(실제 화면에서 확인): 목록 줄 '여백 없음'(링크 안에 위아래 16px 이상 있음), 과거뉴스 '제목 크기 평평'(실제 40/29/24px), 일본 페이지 머리(일본은 밑줄 0).
  - 확인: 3개 브랜드 9개 사이트 첫 화면+기사, 밝은/어두운 화면에서 13px 미만 글자 0, 대비 미달 0(숨은 '본문 바로가기' 제외).
- 2026-11-04 모바일 확인: 9개 사이트 모든 페이지(89쪽)를 360·390·768·1024·1440 폭에서 옆으로 밀림 검사 → 기사 속 넓은 표만 문제 → 표 안에서만 옆으로 밀어 보게 고침, 0건.
- 2026-11-04 캐시: build.py `asset_version` — style.css·site.js 주소 끝에 내용 해시 `?v=` 를 붙여, 디자인을 고쳐 올리면 방문자도 바로 새 파일을 받음.
- 2026-11-04 사용자 "AI 티가 너무 난다, 기능은 그대로": taste-skill(Leonxlnx, 별 약 1.5만) 하우스 규칙 + ui-ux-pro-max(nextlevelbuilder, 별 약 7.4만) 참고해 `style.css` 끝에 '디자인 정리' 층만 덧붙임(HTML·기능 변화 없음 확인). 알약 표시 → 색 글자, 상자·색 띠 머리 → 굵은 제목+선, 떠오르는 카드 그림자 제거, 과거뉴스 카드 위 칸은 메인 사진 자리라 높이 유지(사진 섞여도 줄 맞음), 사진 없을 때만 파스텔 → 꺼진 흑백TV 같은 짙은 단색+연도, 빨간 숫자 배지 → 회색 숫자, 미국 첫 화면 파란 빈 상자 숨김, 모서리 3px. ui-ux-pro-max 의 자동 추천(랜딩 페이지형·클레이 스타일)은 시니어 뉴스에 안 맞아 쓰지 않음. 밝은/어두운 화면 13px 미만 0, 대비 미달 0.
- Taste Skill: 새 웹사이트를 처음 디자인하는 도구(웹 사진도 끌어옴) → 이미 정한 디자인이 있어 쓰지 않음.
- Ponytail: 코드를 짧게 쓰게 하는 규칙(검토는 '과한 코드'만 봄, 버그·보안 안 봄) → 방송국 코드는 안전장치가 핵심이라 기본 사용 안 함.

## 할머니 레시피 9개 언어 (2026-11-17 사용자 결정)
- 레시피 사이트만 9개 언어: 한·일·영(원래) + **중국어 간체 `gw/cn`(zh-CN)·번체 `gw/tw`(zh-TW)·스페인어 `gw/es`·프랑스어 `gw/fr`·독일어 `gw/de`·러시아어 `gw/ru`**. 시니어·과거뉴스는 그 나라 소식이라 늘리지 않음(사용자와 합의).
- 새 6개 판: 화면 글자는 Claude가 직접 번역해 `sites.json`에 넣음(비용 0), 영상은 영어 쇼츠, 아마존·페이스북·인스타 칸은 비움(나중에 정함). 사이트별 `lang_name`(언어 바꾸기 줄에 보이는 이름).
- 화면: 레시피 사이트 맨 위 **언어 바꾸기 줄**(🌐, 지금 언어가 맨 앞, 휴대폰은 한 줄로 옆으로 밀기). 기사 화면이면 그 기사의 번역판으로 이동, 번역판이 없으면 그 언어 첫 화면. 검색엔진용 hreflang 에 `x-default`(영어판) 추가.
- build.py: 6개 언어 날짜·요일 형식(`WEEKDAYS`, `MONTHS`, `fmt_date`, `fmt_short`), `FLOW_LABELS`·`VIDEO_LABELS` 6개 언어(전체 언어 코드 먼저 찾고 앞 두 글자로 대체), `lang_sites`. style.css: 중국어·러시아어 글꼴, 언어 줄.
- 번역(노예2 `YouTubePublisher\publisher\gw_translate.py`): 영어 글(`gw/us`)을 **GPT-4o-mini**로 6개 언어 번역, 1편 6개 언어 약 0.006달러. 엔진 검사(머리말 키·영상 ID·재료/단계 개수·소제목·표·링크 주소·g/ml 분량 숫자·길이·면책 문구) 통과한 것만 올림, 실패 시 2번 더. 하루 비용 상한 0.5달러, 비용 기록 `YouTubePublisher\logs\gw_translate_cost.jsonl`.
- 자동 게시(`site_publish.py` `gw_translations`): 영어 글이 올라갈 때 번역본도 같이. 번역본은 `YouTubePublisher\state\gw_translations\<언어>\` 에 저장 → 영어 원문(영상 ID 줄 빼고)이 그대로면 다시 번역 안 함. 한 번 실행에 새 번역 6개까지(업로드 작업을 오래 안 붙잡게). `pages/`(about·grades·privacy)도 같은 방식으로 번역.

## 과거뉴스 첫 화면 정리 (2026-11-18 사용자 "오전밖에 없는데 오전 표시 안 됨, 지난 뉴스는 날짜로")
- 하루 한 회차라 '오전 편성' 대신 **오늘의 방송 / Today's broadcast / 今日の放送** 하나(sites.json tm 라벨 `edition_day`). 오전·오후가 둘 다 있는 날만 예전처럼 나눔(home_tm.html `split`).
- 오전·오후 표시 전부 없앰: tm 사이트 `show_slot: false` → 목록·기사의 '오전' 표시 숨김, 썸네일 판 글자는 '오늘의 방송'(macros.html). 소개 문구·사이트 설명·about 의 '오전 6개·오후 6개' → '매일 6개'(한·일·미).
- 지난 방송 목록: 최근 8개 → **날짜별 묶음 4일치, 그날 이야기 전부**(build.py `earlier_days`, 키 `stories`). 날짜 머리 `.archive-day`.
- 하루 6편이 안 채워지던 원인: 노예2 `site_publish.py` 가 예전 12편 규칙대로 **1~6번 글만** 올림 → 방송에서 빠진 이야기 대신 들어간 예비 이야기(7·8·9번)가 사이트에 없었음(방송은 10/30 이후 매일 6편). 고침: `tm_lineup()` — 업로드 폴더 `source.json` 의 실제 방송 이야기 순서대로, 연도+제목 글자 겹침으로 글 번호를 찾아 올림(사이트 순서 = 방송 순서). '보정 전 초안 건너뜀' 규칙도 없앰(사용자: 방송된 건 전부 올림). 지난 날짜 모두 다시 올려 한·일·미 모든 날 6편 확인. 백업 `site_publish_backup_20261118_lineup.py`.

## 예약 공개 전 영상·빈 광고 자리 (2026-11-18 사용자 "할머니 영상이 비공개·로그인으로 뜬다", "광고 비어 있는 곳에 관련 사진")
- 원인: 영상은 유튜브 **예약 공개**(publish_at)로 올라가는데, 게시 프로그램이 업로드 승인되자마자 사이트 글(영상 ID 포함)을 올림 → 공개 전 영상이 '비공개 동영상·로그인'으로 보임(할머니 한·일 다음 날분, 미국 당일·다음 날분, 과거뉴스 미국 당일).
- 고침: 노예2 `site_publish.py` `not_out`·`outbox_items` — 공개 시각 전인 회차의 글은 `wait_video: true` 를 붙이고 영상 ID 를 뺌 → build.py 가 그 글을 숨김. 공개 시각이 지나면 다음 실행(5분마다)에 표시 없는 글로 다시 올라가 사이트에 나타남. 할머니·과거뉴스·시니어, 6개 번역판 모두. 백업 `site_publish_backup_20261118_waitvideo.py`.
- 빈 광고 자리: 광고 번호(sites.json ads)가 없는 자리 → **같은 사이트의 사진 있는 글 하나**(사진+제목, 누르면 그 글, 머리 "이런 이야기도 있어요" 9개 언어 `PROMO_LABELS`). 페이지마다 다른 글(`promo_seed`). 광고 번호를 넣으면 자동으로 광고. 2026-11-18 사용자 "추천 상품도 상품 말고 일반 사진": 사이트 공통 추천 상품·기사별 상품 자리도 링크가 없으면 같은 방식(macros.html `promo(off)`, 자리마다 다른 off → 한 페이지 안 같은 글 안 겹침, 1,125쪽 겹침 0). 제휴 링크가 들어오면 자동으로 상품. 넓은 자리는 사진 왼쪽·제목 오른쪽. 전 사이트(시니어·과거뉴스·할머니 9개 언어) 적용.

## 제목·요약 줄바꿈과 할머니 세로 영상 (2026-11-18 사용자 "영상 옆 글자가 한 글자만 다음 줄로, 단어 중간에서 끊김, 자동으로 맞게, 모바일도")
- build.py 필터 `tt`(보이는 제목)·`pt`(보이는 요약), 모든 사이트 첫 화면·목록·기사·추천 칸에 적용(메타 태그는 그대로):
  - 제목의 '｜'·' | ' 뒤 부제는 새 줄(`.t-sub`, 조금 작게).
  - 일본어 = BudouX(Google, Apache-2.0) 구절 + 긴 구절은 글자 종류 바뀌는 곳에서 한 번 더, 'おば|あちゃん' 같은 짧은 히라가나 조각은 붙임. 중국어(간체·번체) = jieba(MIT) 낱말. 구절 사이에만 `<wbr>` + `.px { word-break: keep-all }`. 문장부호는 앞 구절에 붙여 줄 첫머리에 안 옴. 한국어는 원래 keep-all.
  - CSS: 제목 `text-wrap: balance`, 요약 `text-wrap: pretty`(마지막 줄 한두 글자 방지).
  - requirements.txt 에 budoux·jieba (Cloudflare 빌드가 설치). 못 불러오면 예전처럼 그냥 글자.
- 요약이 160자에서 단어 중간에 잘려 있던 것('crunchy r', 미국 386개 중 134개): `tidy_summary` — 문장 끝까지(절반 이상 남으면), 아니면 낱말 경계 + '…'. 원고 파일은 그대로.
- 할머니 쇼츠 영상 자리 = 세로 9:16(`.video-short`), 썸네일은 유튜브 세로 그림 `oar2.jpg`(없으면 보통 썸네일). 첫 화면은 영상 왼쪽·글 오른쪽 가운데 맞춤, 휴대폰은 영상 폭 62% 가운데. 기사 화면 영상 최대 16rem.

## 컨트롤 판넬 웹사이트 사이트별 표시 (2026-11-18 사용자 "웹사이트가 여러 종류인데 왜 통합으로 나오냐, 분리해서")
- 전에는 각 방송국 창 '블로그·SNS'에 '최근 사이트 게시 결과 (전체)' = 세 브랜드 합친 GitHub 반영 줄(SITE_PUBLISHED 22 등)만 나옴.
- 노예2 `site_publish.py` `write_site_status` → 실행마다 `YouTubePublisher\logs\site_status.json`: 사이트(브랜드/나라)별 자동 게시 글 수·최신 글 날짜·공개 대기(예약 공개 전 숨긴 글) 수·마지막 반영 시각과 파일 수·문제 줄(건너뜀·없음·오류). 백업 `site_publish_backup_20261118_sitestatus.py`.
- 노예2 `station_status._blog` 가 `per_site` 로 넘김 → jeff·노예2 `console_ui._station_common` '사이트별 상태' 표(시니어 일·미 / 과거뉴스 한·일·미 / 할머니 9개 언어, 사이트 이름 누르면 그 사이트). 백업 `station_status.py.before_sitesplit`·`console_ui.py.before_sitesplit`(두 PC). jeff 판넬에서 세 창 모두 확인.
- 같은 날 사용자 "그게 아니라 몇 명 봤는지 페이지뷰·분석": 지표(노예2 `tools\metrics_collect.py`, 3시간마다)의 웹사이트는 도메인(브랜드) 합계뿐이었음 → `by_site()`: 클라우드플레어 `httpRequestsAdaptiveGroups`(무료 플랜, 표본 근사값)에서 주소 앞부분(/kr/ /jp/ …)별로 사람이 연 글 페이지(GET·HTML·200)의 오늘·어제·7일 방문·7일/28일 페이지뷰·28일 흐름·7일 많이 본 글 5개. 백업 `metrics_collect_backup_20261118_bysite.py`. jeff `metrics_ui.py`(백업 `.before_bysite`): 첫 화면 '웹사이트 7일 방문' 칸 아래 사이트별 7일 페이지뷰, 방송국 화면 '웹사이트'에 사이트별 표(넓은 칸). 오늘·어제는 UTC 날짜, 검색 로봇이 섞일 수 있음. (웹 분석 RUM 은 통계 열쇠에 계정 권한이 없어 못 씀.)
- 같은 날 사용자 "전날은 왜 없어? / 일별은 없는 거야? → 넣어줘": 시간별 숫자(15일)를 받아 **한국 시간 날짜**로 나눔(`kst_daily`, 오늘·전날도 한국 시간). 방송국 화면 '웹사이트'에 **일별 페이지뷰 표**(최근 15일, 줄 = 날짜·요일, 칸 = 사이트, 괄호 = 방문, 맨 끝 합계, 오늘은 '진행 중'), 사이트별 표 '어제' → '전날', 첫 화면은 사이트별 '전날/7일'.

## 유튜브 썸네일·채널 인증 (2026-11-17)
- 맞춤 썸네일·15분 넘는 영상은 채널 **전화 인증**이 있어야 함(API `longUploadsStatus` = allowed 면 인증됨, eligible 이면 안 됨). 번호 1개로 1년에 2채널까지.
- 상태(11-17): 인증됨 = 과거뉴스 일본, 시니어 일본·미국, 노래 모음(11-17 사용자). **안 됨 = 과거뉴스 한국·미국**(다른 번호 필요), 할머니 3개(쇼츠라 불필요).
- **2026-11-20 사용자가 과거뉴스 한국·미국 채널 전화 인증 완료**(Claude 앱 브라우저로 youtube.com/verify, 채널은 아바타 → 계정 전환으로 바꿈) → 두 채널 longUploadsStatus = allowed 확인 → 6시간 대기 기록(`logs\thumb_retry.json`) 비우고 retry_thumbs 바로 실행: 썸네일 53편 들어감, 실패 0, 남은 thumb_failed 0(기록 `logs\thumb_retry_20261120_verify.txt`). 이제 모든 채널 인증됨.
- 노예2 `upload.py`: 썸네일 실패 이유 기록(`THUMB_FAILED 403 forbidden …`), uploaded.json `thumb_failed` 표시 → `retry_thumbs()`가 업로드 실행 때마다 다시 넣음(채널이 아직 막혀 있으면 6시간마다 한 번만 시도, 기록 `logs\thumb_retry.json`). 과거뉴스 한국 19편·미국 18편 표시해 둠 → 인증되면 자동으로 들어감. 백업 `upload_backup_20261117_thumbretry.py`.

## 과거뉴스·시니어 썸네일 문구·사진 (2026-11-17 사용자 "썸네일에서 보고 싶게, 단어 한 개 이럼 안 된다", "시니어도 마찬가지")
- 문제였던 것: 큰 줄이 '연도+낱말'('1995년 비자금 수뢰', 'Geneva 1985', '1997年の衝撃', AI 실패 시 '1997년의 오늘'), 바탕은 완성 영상 아무 장면(그 시절 다른 사진·'NOT FROM THE EVENT'·출처 글씨가 뽑힘).
- 노예2 `autometa.py`(HOOK_V 5): 큰 줄 = 궁금하게 만드는 후크(질문·반전·숫자, 좋은/나쁜 예 지시), **연도 금지**(`WEAK_RX`, 금액 숫자는 허용), '○○년의 오늘' 대체 문구 없앰. 숫자 대조는 '1,000'='1000'. 시니어도 같은 규칙.
- 과거뉴스는 제작 엔진이 1번 기사 재료를 보냄: jeff·노예1 `tm_documentary\thumb_assets.py`(새 파일) + `episode_daily.py` → source.json `thumb_assets` = 원고 `title_hook`(영상 안 후크 카드 문구)·`title_what`·사건 사진 원본(`<회차>_thumb.jpg`). 사진 고르기: 주인공 인물 → 원고에 이름 나오는 주제·물건(사건 해 ±3년) / 'era'·장소·지도·AI·사건 뒤 사진 금지 / 맞는 사진 없으면 사진 없음. `tm_backfill.py send`가 사진도 노예2 `tm_from_jeff`로.
- 노예2 `thumbnail.py`: 사진 원본이 오면 바탕(세로 인물 사진은 '사진 왼쪽·글 오른쪽'), 없으면 영상 장면을 크게 흐리고 어둡게(분위기만, 넓은 배치).
- 백업: 노예2 `autometa_backup_20261117_hook.py`·`thumbnail_backup_20261117_photo.py`, jeff·노예1 `episode_daily_backup_20261117_thumb.py`·`tm_backfill_backup_20261117_thumb.py`.
- 2026-11-17 밤 점검(바뀐 코드 뒤 올라간 영상은 아직 없음 → 다음 업로드분 미리 확인, 기록 노예2 `ControlTower\CHANGES_20261117_THUMB_CHECK.md`):
  - 한국 11/18 이 옛 문구 '1997년의 오늘' → 원인: Gemini 후크 '1달러 1000원?'을 숫자 대조가 '1' 때문에 말없이 버림. `autometa.py` `_extra_numbers`('1'은 허용), `_thumb_why`(막힌 이유 로그 `HOOK_THUMB_REJECTED` + 이유 알려 주고 한 번만 다시 받기). 백업 `autometa_backup_20261117_numcheck.py`.
  - 썸네일 재료 도입 전 회차(한국 11/18, 미국 11/18~20)는 jeff·노예1 제작 폴더에서 thumb_assets 를 다시 뽑아 넣고 다시 만듦(백업 노예2 `ControlTower\backups\20261117_2300_thumb_assets_backfill\`).
  - 띠 모양 사진(미국 11/20 사다트 1656x5067 → 눈만 나옴): jeff·노예1 `thumb_assets._strip`(세로>가로×2·가로>세로×2.6 안 고름, 두 PC 같은 코드) + 노예2 `thumbnail.py` 안전장치(오면 흐린 바탕, `THUMB_RAW_PHOTO_STRIP`). 백업 `thumb_assets_backup_20261117_strip.py`·`thumbnail_backup_20261117_strip.py`.
  - 실제 유튜브 반영 확인은 11/18 11:00 한 번(예약).
  - 11/18 11:00 확인: 과거뉴스 일본 11/18 새 방식 그대로 반영(후크 '改札でタッチ？'+설명 줄). 시니어 일본 11/18 오전은 **Gemini 402(선불 잔액 없음)** 로 후크를 못 받아 규칙 문구(기사 제목)가 단어 중간에서 잘림('…見えた落') → `autometa._clean_fallback`: '…'·'、'·'!?' 같은 끊는 자리에서 자름. 같은 날 다른 감시가 `thumbnail.py` 에 '안 들어가면 넓은 배치로 다시' 안전장치 추가(11/08 오후 TEXT_DOES_NOT_FIT). Gemini 잔액은 사용자 충전 필요.
  - 채널 인증 대기 37편(한국 19·미국 18, 사용자 '새 방식으로 다시 만들기'): 제작 PC 폴더에서 원고 후크·사건 사진을 다시 뽑아 thumb.jpg 를 새 방식으로 다시 만들어 둠(제목·설명은 그대로, 원고 후크가 길거나 연도 든 2편은 Gemini 후크). 백업 노예2 `ControlTower\backups\20261117_2300_thumb37_newstyle\`. 인증되면 retry_thumbs 가 이 그림을 넣음.

## 할머니 쇼츠 9개 언어 (2026-11-17 사용자 결정)
- 새 채널 없이 단계적으로. 1단계(적용): 영어 쇼츠(gw_en) 올릴 때 **6개 언어 제목·설명**(유튜브 localizations)을 함께 붙임 — 노예2 `YouTubePublisher\publisher\yt_localize.py`(gpt-4o-mini 1번에 6개 언어, 영상 1편 0.1센트 미만, 비용 기록·하루 상한은 gw_translate 와 같음), `upload.py` 가 사용. 설명란 사이트 주소는 그 언어 사이트(/cn/ 등, 글 없으면 그 언어 첫 화면). 검사(제목 100자·설명 5000자·< > 없음·주소·g/ml 숫자·#shorts) 못 통과한 언어만 빠지고, 번역·업로드 문제가 생겨도 영어로는 올라감. 결과는 회차 폴더 `localizations.json`.
- 2026-11-17 사용자 "업로드 전에 확인하고 올려": 노예2 `config\LOCALIZE_REVIEW.flag` 가 있으면 gw_en 은 6개 언어 제목·설명을 먼저 만들고 Claude 가 확인해 회차 폴더에 `LOCALIZE_CHECKED.json`(use true/false)을 남길 때까지 업로드 대기(`LOCALIZE_CHECK_WAIT`). 12시간 넘게 확인이 없으면 영어만 올림. 플래그를 지우면 확인 없이 바로. 첫 확인 11/19분(11/18 03:40 예약). **사용자 결정(11/17 밤): 11/19·20·21분 3일만 확인**하고 문제 없으면 11/21분 뒤 플래그를 지워 확인 끔(예약 3개).
- 확인 2/3 (11/20분, 11/19 03:4x): 6개 언어 모두 '숫자 빠짐'으로 떨어져 있었음 → 원인: 11/18 넣은 '모든 숫자' 검사가 번역에서 빼라고 한 미국식 단위 괄호 '(about 5 oz)'·'(about 1⅔ cups)' 안 숫자까지 셈 → `check()` 에서 그 괄호 빼고 셈. 다시 받으니 중국어가 '两人份'(숫자 빠짐), 간체판이 번체 글자로 옴, 번체판 視頻 → 프롬프트에 '숫자는 아라비아 숫자'·'Evidence = 근거 수준(증명 아님)'·'bowl/cup 그릇 말 그대로'·'버섯 = setas' 추가, 검사에 간체·번체 섞임 검사 추가. 중국어 간체·번체는 Claude 가 직접 씀, 러 стакан→миска, 독 Beweis→Evidenz, 프 Preuve→Niveau de preuve, 스 champiñones→setas 고침. LOCALIZE_CHECKED 쓰고 업로드 완료(rRhceSWaULw, 6개 언어 포함, 11/20 12:00 미국 동부 공개). 백업 `yt_localize_backup_20261119_convnum.py`.
- 확인 3/3 (11/21분, 11/20 03:4x): 6개 언어 검사는 통과했지만 뜻 문제 — fr·ru 'Evidence ★' 를 '증명'(Preuve·Доказательства)으로(11/19 프롬프트 규칙을 또 어김), fr shellfish → crustacés(새우·게, 조개 알레르기와 다름), 간체판 蜆(번체), es 제목 물음표 두 번, fr·de·ru 작은 문법. 근본 고침: `yt_localize.fix_terms()` — 번역 뒤 코드로 고침(AI 다시 안 부름): 영어 줄이 ' — Evidence ★' 면 그 줄 이름표를 언어별 정해진 말(证据等级·證據等級·Nivel de evidencia·Niveau de preuve·Evidenz·Уровень доказательности), fr·ru '증명' 낱말 바꿈, fr crustacés → fruits de mer, 간체판 번체 글자 → 간체; 검사에 fr preuve·crustacés 추가, 프롬프트에 shellfish 규칙. 백업 `yt_localize_backup_20261120_terms.py`. 11/21분은 고쳐서 LOCALIZE_CHECKED → 업로드 완료(ybmVKVPoEgI, 7개 언어, 11/21 12:00 미국 동부 공개).
- **확인 플래그는 끄지 않음**: 3일 모두 고칠 것이 나옴(사용자 규칙 '문제가 계속 있었으면 끄지 말고 알림') → 사용자 결정 대기(`config\LOCALIZE_REVIEW.flag` 그대로).
- 2026-11-20 사용자 "몇일 더 확인해줘": 11/22·23·24분 3일 더 확인(예약 3개, 각 전날 03:40). 마지막 날 큰 문제 없으면 플래그 끌지 사용자에게 물어봄(답 전엔 안 지움).
- 추가 확인 1/3 (11/22분, 11/21 03:4x): 참고 자료 줄은 fix_terms 가 제대로 고쳤지만 **평가 줄 'Evidence ★ / Safety'·'📚 Evidence & references' 머리 줄은 안 봐서** fr 'Évidence'(=명백함)·ru 'Доказательства' 가 남음, es 가 chrysanthemum 을 manzanilla(카모마일)로, 대만판은 視頻/信息 로 통째로 빠짐, zh-CN 胶块(→胃石), ru намацу·Беозары. 근본 고침(`yt_localize.py`, 백업 `yt_localize_backup_20261121_ratings.py`): fix_terms 가 평가 줄·머리 줄 이름표도 언어별 정해진 말로(`EVID_HEAD`), 대만판 視頻→影片·信息→資訊 코드로 바꿈(빠지지 않게), 검사에 fr 'évidence'·식물 이름(`PLANT`: chrysanthemum 이면 crisantemo/chrysanth/Chrysanthem/хризантем/菊 있어야) 추가, 프롬프트에 chrysanthemum 규칙. 오늘분은 고치고 zh-TW 는 Claude 가 직접 써서 6개 언어 모두 LOCALIZE_CHECKED → 업로드 완료(ELvbOvBdHSA, 영어 포함 7개 언어 유튜브 반영 확인, 11/22 12:00 미국 동부 공개).
- 할머니 11/23분 옛 책 장면 빠짐(11/22 03:4x 발견): 클라우드 원고 작업이 data\menu_ledger.json 을 안 가져가 옛 책 인용 없이 원고를 씀(`CLASSIC_ATTACH_SKIP`) → 노예2 QC '옛 책 2권' 실패로 한·일·영 모두 업로드 대기열에 안 들어감. Claude 가 세 언어에 옛 책 장면(14–24초, 동의보감·본초강목 원문 그대로)을 넣어 QC 통과, 영상 다시 만듦(백업 `ControlTower\backups\20261122_gw1123_classic\`). **그러나 QC 통과 직후·다시 만들기 전에 한국·일본 11/23 이 옛 영상(옛 책 장면 없음)으로 먼저 올라감**(Gqd11EhNB10 1:53, aaxGe6YM90c 2:06 — 11/23 12:00 공개), 영어만 새 영상(N1gk057GwKg 2:15). 원인: attach 가 영상 상태(DONE)를 그대로 둬서 collect 가 옛 영상을 바로 가져감 → 엔진 고침 제안(대본이 바뀌면 영상 상태 비우기), 사용자 결정 대기. 원고 작업 예약 프롬프트에 data 전체 가져오기 추가하려 했으나 승인 창이 닫혀 적용 안 됨(11/21 이후 CLASSIC_ATTACH_SKIP 은 다시 안 나옴).
- 추가 확인 2/3·3/3 (11/23·24분, 11/23 03:4x 함께): **12시간 대기 기능이 안 돌고 있었음** — prepare 가 매일 final.json 을 다시 써서 '12시간 지나면 영어만' 시계가 계속 처음으로 돌아감 → 확인이 빠지면 영어 쇼츠가 안 올라감(11/23 영어가 그대로 대기 중이었음). 고침 제안(엔진, 사용자 결정 대기). 번역: fr 가 두 날 모두 검사에 떨어져 빠져 있었음 → 다시 받음, 이름 없는 근거 줄 'Evidence ★'(ru Доказательства·es Evidencia) → fix_terms 고침(백업 `yt_localize_backup_20261123_evidline.py`), ru 'Лекарство'(약)·'Ремедиум'(없는 말) → Средство, zh-TW 姜→薑 코드로, de Kaltes Hände·Traubenteller(포도 접시) 직접 고침. 두 편 모두 7개 언어로 업로드(N1gk057GwKg 11/23, Co-NiaeuGGQ 11/24, 12:00 미국 동부 공개) 확인. 추가 3일도 매일 뜻 문제가 나와 **확인 계속 제안**(플래그 그대로).
- 2026-11-24 사용자 결정: 11/23 한·일 옛 영상은 **그대로 둠**, 엔진 두 곳 **고침**, 번역 확인 **계속**(플래그 그대로). 고침(노예2, py_compile 통과, 지금 대기열 6편 막힘 없음 확인): ① `collect.py`(백업 `collect_backup_20261124_stalevideo.py`) — 대본(script_<lang>.md)이 영상보다 새것이면 가져가지 않음(video_maker 는 원래 대본이 새것이면 다시 만듦) ② `upload.py`(백업 `upload_backup_20261124_stale_wait.py`) — 할머니 영상이 대본보다 오래됐거나 3분 안에 쓰인 파일이면 `VIDEO_REMAKE_WAIT`·`VIDEO_WRITING_WAIT` 로 기다림, 6개 언어 확인 12시간 대기는 final.json 대신 처음 기다리기 시작한 때(`LOCALIZE_WAIT_SINCE.txt`)부터 셈. 다음 확인 11/24 12:10(11/25분) 예약.
- 확인 (11/25분, 11/24 12:1x): 영어 원본 면책 문구 중간이 두 번 들어감(원고 설명 파일 한 번 실수, 다른 날은 없음) → 설명 파일·final·meta 고침. snow fungus(은이버섯)를 영어 원문 'white mushroom' 그대로 옮겨 ru 'белые грибы'(포르치니)·zh 白蘑菇·es/fr/de '흰 양송이' → 6개 언어 고침. 근본(`yt_localize.py`, 백업 `yt_localize_backup_20261124_snowfungus.py`): 프롬프트에 snow fungus·rock sugar 정해진 말, 검사 `WRONG_PLANT`(snow fungus 인데 다른 버섯 이름이면 떨어뜨림, 옛 번역으로 걸리는 것 확인). 새 12시간 대기 파일(LOCALIZE_WAIT_SINCE.txt) 생긴 것 확인.
- 2026-11-25 03:4x (11/26분 확인): 라삼 회차가 outbox 에 없었음 — 11/23 원고 작업(CLASSIC_ATTACH_SKIP 시절)이 옛 책 없이 써서 노예2 QC 실패(한·일·영). 세 언어에 옛 책 장면(14–24초, 마늘: 동의보감 建脾溫胃 + 컬페퍼 원문) 넣고 뒤 장면 +10초, 한국어 원고의 깨진 시간 칸 '26–[구간]' 도 고침 → QC 통과, 영상 다시 만들기 시작(백업 `ControlTower\backups\20261125_gw1126_classic\`). 또 하나: 옛 책 풀이 문장 6개가 엔진 위험 표현 검사에 걸려 그 책을 고르면 **절대 통과 못 하는 구조**였음(컬페퍼 마늘 '만병통치약·万能薬·cure-all', 동의보감 모과·도라지·본초강목 도라지 일본어 '治す') → `data\classic_seed.json` 풀이만 '약·薬·medicine'·'和らげる·助ける' 로 바꾸고 build_classic 다시(149줄, 빠짐 0, 위험 표현 0). 11/24 이후 원고 작업에는 CLASSIC_ATTACH_SKIP 없음.
- 11/26분 이어서(11/25 04:5x): 영상 다시 만들기 완료(첫 실행은 시스템 python 이라 edge_tts 없음으로 실패 → **할머니 렌더는 `GrandmaWisdom\.venv\Scripts\python.exe` 로**), 한·일·영 outbox 들어감. 6개 언어: zh 가 'acid reflux' 를 '酸 reflux' 로 반만 옮김 → `yt_localize` fix_terms 가 胃酸反流/逆流 로, check 에 '한자 바로 뒤 영어 소문자 낱말' 검사(기관·학술지·원어 음식 이름은 안 걸림, 11월 회차 오판 0 확인, 백업 `yt_localize_backup_20261125_latin.py`). zh 소금 문장·'疗法'→'老方子', ru 제목 문법(Бабушкин перцовый суп)·горшок→кастрюля, es 제목 다듬어 LOCALIZE_CHECKED.
- 확인 (11/27분 사과계피차, 11/26 03:4x): 6개 언어 검사 통과, 뜻 문제 작게 — zh '代代相传的疗法'(치료법, 11/26 에 이어 두 번째) → fix_terms 가 '老方子' 로 바꾸게 함(백업 `yt_localize_backup_20261126_liaofa.py`), ru 해시태그 철자(Кориночный→Коричный), es 'No tengas'→'No tomes', de 꿀 문장 어순 → LOCALIZE_CHECKED. 11/26 영어(mMVcQapgQ7A) 유튜브 7개 언어 반영 확인. 한·일 11/26·27 업로드 완료.
- 확인 (11/28분 토요일 비교 '목 칼칼할 때' 3가지, 11/27 03:4x): ① **영어 원본** 근거 줄의 요리 이름이 중·일 글자(银耳汤·ペスク·大根あめ) — 원인 엔진 `gw_engine.source_block` 이 여러 항목일 때 영어판에 `name_of(r, "orig")`(원어 이름)를 씀 → 오늘분은 outbox final·meta·REVIEW youtube_description_en.txt 를 영어 이름으로 고침(백업 `ControlTower\backups\20261127_gw1128_loc\`). 엔진 고침(영어판은 영어 이름)은 사용자 확인 대기(다음 비교 회차 12/05). ② fix_terms 버그: 여러 항목 평가 줄에서 한 항목 규칙이 첫 항목 이름까지 지우고 둘째부터는 ru Доказательства·zh 证据 가 남음 → `EVID_WORD_RE`(★ 바로 앞 근거 낱말만 바꿈) 추가(백업 `yt_localize_backup_20261127_multirating.py`). ③ fr 는 'évidence' 로 빠져 있었음 → 6개 언어 다시 받아(0.1센트 미만) 모두 통과, zh 梨蜜蒸梨→蜂蜜蒸梨, ru 제목 '드라즈냐셰예 горло'→'Першит в горле', de·ru·fr 문장 다듬어 LOCALIZE_CHECKED. 11/27 영어(sBGWGVyJGyc) 유튜브 7개 언어 반영 확인.
- 확인 (11/29분 일요일 모아보기 5가지, 11/28 03:4x): 영어 원본 근거 줄 이름이 또 원어(姜撞奶·银耳汤·Apfel-Zimt-Tee) — 모아보기 회차도 같은 엔진 `gw_engine.source_block` 원인(두 번째, **엔진 고침 사용자 결정 대기 — 다음 비교 12/05·모아보기 12/06 전에**) → final·meta·REVIEW 설명 영어 이름으로, es/fr/de/ru 가 베낀 姜撞奶 → 그 언어 이름, 제목(es ¿Qué preparar?·de Was kochen?·zh 做点什么好·ru 문법)·zh 고혈압 문장 다듬음(백업 `ControlTower\backups\20261128_gw1129_loc\`). 되풀이라 `yt_localize.check` 에 es/fr/de/ru '중·일·한 글자 남음' 검사 추가(백업 `yt_localize_backup_20261128_cjkname.py`; 지난 회차 검사에서 11/21 しじみ汁·콩나물국도 같은 문제였음 확인, 이미 올라가 그대로). LOCALIZE_CHECKED. 11/28 영어(fDxdj6A5ewo) 7개 언어 반영 확인.
- 2026-11-28 사용자 "그렇게 해" → 엔진 고침(노예2, 백업 `ControlTower\backups\20261128_gw_en_names\`): `data\remedies.json` 영어 이름 없던 252개 중 206개에 `name.en` 넣음(나머지 46개는 원어가 이미 라틴 글자 영어식 이름: Rasam·Lassi 등, Claude 가 직접 씀·비용 0), `gw_engine.en_name()`(en → 라틴 원어 → 원어) 추가, `source_block` 영어판·`video_maker` 영어 영상 등급 카드(같은 원인, 영상 화면에도 원어가 나왔음)가 사용. 264개 모두 영어 이름이 라틴 글자인 것 확인, 11/29 항목으로 근거 줄 시험 통과.
- 확인 (11/30분, 11/29): 11/30 돈지루가 outbox 에 없었음 — 원고 예약 작업이 `alt_menu.py`·`data\menu_ledger.json`·`classic_ledger.json`·`classic_keys.json` 을 안 가져가 엔진이 `CLASSIC_ATTACH_SKIP No module named 'alt_menu'`(11/27~29 매일) → 옛 책 없는 원고 → 노예2 QC 실패. 같은 문제로 12/01 아브골레모노·12/02 다마고자케도 옛 책 없음(클라우드 QC 는 통과로 보임). 세 회차에 brief 의 classic_by_lang required 두 권 장면(14–24초, 뒤 +10초) 넣어 노예2 QC 통과(12/02 영어는 길이 282/280 → 한 문장 뺌), 11/30 영상 다시 만듦(백업 `ControlTower\backups\20261129_gw1130_classic\`·`…1201_classic`·`…1202_classic`). 근본: ① `gw_engine.attach_classics` 가 파일이 없으면(ModuleNotFoundError·FileNotFoundError) `CLASSIC_DATA_MISSING` 으로 멈추고 가져올 파일을 알림(노예2 는 파일이 있어 그대로, 빈 복사본으로 시험 확인) ② 원고 예약 작업 프롬프트에 그 4개 파일 가져오기·옛 책 장면 규칙 추가 — **노예2 연결 대화에서 사용자 승인 필요**(아직 안 바뀜). 11/29 영어(qkyCEZcKrW4) 7개 언어 반영 확인.
- 11/30분 이어서(11/29 11:4x): 영어 새 영상(옛 책 넣은 것) outbox 들어옴, 그런데 6개 언어가 비어 있었음 — **번역 하루 비용 상한($0.5)을 11/27~29 매일 다 씀**: `site_publish.gw_translations` 가 11/28 비교편 사이트 글(원문에 '0.3 g' 두 번 → 번역이 한 번만 써서 '분량 숫자 빠짐')을 5분마다 3번씩 다시 번역(하루 약 290번). 고침(`site_publish.py`, 백업 `site_publish_backup_20261129_trgiveup.py`): 같은 원문으로 3번 실행 실패하면 원문이 바뀔 때까지 그 언어는 다시 번역 안 함(`.fail` 파일, 한도 때문 실패는 안 셈, `GW_TRANSLATE_GAVE_UP` 로그). 11/30 쇼츠 6개 언어는 Claude 가 직접 써서 검사 통과 → LOCALIZE_CHECKED. 한·일 11/30(q5ta81DEc58 2:09·X1RKGKNDM4g 2:18)은 04:0x 에 첫 수정본(본초강목 무 + 양생훈 뿌리채소 문장, 장부 원문 그대로)으로 이미 올라감 — 내용은 맞아 그대로 둠. 11/28 비교편 사이트 번역 cn·de·fr·ru 는 내일 한도가 풀리면 3번 더 해 보고 안 되면 빠짐.
- 확인 (12/01분 아브골레모노, 11/30 03:4x): es·fr·de·ru 통과, zh-CN·zh-TW 는 'Serves 4' 를 한자 숫자로 써서 '숫자 빠짐'(11/20 두 사람분에 이어 두 번째) → Claude 가 직접 씀, `yt_localize.fix_terms` 가 '四人份'·'两人份' 을 영어 원문 숫자로 바꾸게 함(백업 `yt_localize_backup_20261130_servings.py`), ru 제목 Avgolemono→авголемоно·es 제목 문장부호 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\20261130_gw1201_loc\`). 12/01 영상은 아직 안 만들어짐(QC 통과, 영상 작업 차례). 11/30 영어(dXfagcM0MTE, 2:22) 7개 언어 반영 확인. 12/03~06 은 원고 대기(오늘 05:13 원고 작업 — 프롬프트 승인 전이면 CLASSIC_DATA_MISSING 으로 멈추고 06:00 대체 작성기가 노예2 에서 씀).
- 확인 (12/02·03·04분, 12/03 03:4x — 12/02 03:40 은 노예2 꺼져서 못 함): 12/02 계란술·12/03 오렌지 정향차는 검사 통과, de 제목 Kaltes Wetter→Kalte Nacht·Orangenstücken→Orangenscheiben, ru саке 성(яичное саке) 고침. 12/04 배도라지청은 zh 간체·번체가 'bae-doraji-cheong' 로마자를 남겨 빠짐 → Claude 가 직접 씀(梨桔梗膏), de 제목 Nachtschlucken(=밤에 삼키기)→Husten in der Nacht, ru 문법 고침. 근본: `yt_localize` 프롬프트에 '중국어는 로마자 요리 이름 대신 중국어 이름'(백업 `yt_localize_backup_20261203_romanname.py`). 세 편 LOCALIZE_CHECKED(백업 `ControlTower\backups\20261203_gw1202_1204_loc\`), 12/03(S0kLW6UY8Lo)·12/04(dovfYY4IblY) 7개 언어 업로드 확인.
- 12/02 영어가 안 올라가던 것: 원고 파일이 12/02 20:06 에 다시 저장돼 `VIDEO_REMAKE_WAIT` 인데, video_maker `pending()` 은 오늘부터 앞날만 만들어 지난 날짜는 영원히 대기 → Claude 가 `video_maker --day 2026-12-02 --lang en --force`(무료)로 다시 만들어 04:1x 업로드(78puyCzYdt4, 공개, 7개 언어). 한·일 12/02 는 이미 옛 영상으로 올라감(그대로). 같은 일이 또 나면 지난 날짜도 다시 만들게 할지 사용자 결정 필요.
- 12/02 사이트 글 6개 언어가 빠져 있던 것: `gw_translate.check` 가 재료표 'US measure' 칸('about 50 g (1.8 oz)')의 숫자까지 세어 번역이 그 칸을 빼면 '분량 숫자 빠짐' → 6개 언어 3번씩 실패 후 포기. 고침 `_drop_us_col`(그 칸만 빼고 셈, 백업 `gw_translate_backup_20261203_uscol.py`), .fail 지움 → 04:0x 6개 언어 번역·사이트 반영 확인.
- 확인 (12/05분 토요일 비교 '감기 기운' 콩나물국·치킨수프·메르지멕, 12/04 03:4x): 영어 원본 이름 모두 영어(11/28 엔진 고침 효과 확인). es·fr·de·ru 검사 통과, 여러 항목 평가 줄 이름표 정상. zh 간체·번체는 'mercimek' 로마자로 빠짐(로마자 요리 이름 세 번째) → Claude 가 직접 씀(土耳其红扁豆汤), es·de·ru 제목 다듬음(Brotes de soja·Erkältung im Anmarsch·Три бабушкиных супа), ru '가는 수프'→суп-пюре. LOCALIZE_CHECKED(백업 `ControlTower\backups\20261204_gw1205_loc\`). 12/04 영어(dovfYY4IblY) 7개 언어 반영 확인. 원고 옛 책 빠짐 없음(11/29 이후 CLASSIC_ATTACH_SKIP 없음), VIDEO_REMAKE_WAIT 없음, 번역 비용 정상, 사이트 번역 빠짐은 11/28 비교편 4개 언어(전에 정한 대로 포기)뿐.
- 확인 (12/06분 일요일 모아보기 5가지, 12/05 03:4x): 6개 언어 검사 통과. zh 첫 근거 줄 '豚汁（味噌汤）— 证据 ★' 가 '证据等级' 로 안 바뀜 — 원인 fix_terms 가 대시 앞 공백(' — ')만 봐서 → 공백 없어도 맞게(백업 `yt_localize_backup_20261205_dashspace.py`), zh 豚汁→猪肉味噌汤·문장 다듬음, 제목 es(¿ 두 번)·fr·de·ru 다듬음, fr 해시태그 아포스트로피, de 소문자 이름, ru тонжиру→тондзиру. LOCALIZE_CHECKED(백업 `ControlTower\backups\20261205_gw1206_loc\`). 12/05 영어(q0wHQpOfUyQ) 7개 언어 반영 확인. 사이트 글 12/06 es·fr 가 '분량 숫자 빠짐 50' 으로 포기돼 있었음 — 원문 'Egg | 1 (about 50 g)' 의 어림 괄호를 번역 지시대로 뺀 것 → `gw_translate.check` 가 '(about …)' 괄호 숫자는 세지 않게(백업 `gw_translate_backup_20261205_aboutparen.py`), es·fr .fail 지워 다시 번역되게 함.
- 확인 (12/07분 유도후, 12/06 03:4x): 6개 언어 검사 통과, 근거 줄 이름표 모두 정상, 실패 언어 없음. 작은 표현만 고침(zh '顶部葱'·'订阅这里'·'今天的等级', es 'Grado de hoy'·cebolla de verdeo, fr 'sur le dessus', de 'Kombu (…) Brühe' 어순, ru 'Машина Времени' 격). LOCALIZE_CHECKED(백업 `ControlTower\backups\20261206_gw1207_loc\`). 12/06 영어(m8HjU2-fVCI) 7개 언어 반영 확인. 12/05 고친 '(about …)' 규칙 뒤 사이트 글 12/06 es·fr 다시 번역돼 사이트에 올라감 확인. 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상, .fail 은 11/28 비교편 4개 언어(포기)뿐.
- 확인 (12/08분 글뤼바인, 12/07 03:4x): 6개 언어 검사 통과, 실패 언어 없음. 12/08 원고는 12/05 한 번 PARTIAL 였다가 12/06 07:56 다시 PASS — 세 언어 대본에 옛 책 장면(동의보감·본초강목) 있고 영상은 12/07 00:47 새로 만듦(대본보다 새것) 확인. 고친 것: ru 제목 성(теплый вино→тёплое вино), zh 제목·옛 책 문장, es·de·fr 술 주의 문장. 되풀이 표현 3가지(zh '今天的等级/评分'·es 'Grado de hoy'·ru 'Машина Времени')는 `yt_localize.fix_terms` 가 코드로 바꾸게 함(`DAY_WORDS`·RU_WORDS, 백업 `yt_localize_backup_20261207_fixedwords.py`, 시험 확인). LOCALIZE_CHECKED(백업 `ControlTower\backups\20261207_gw1208_loc\`). 12/07 영어(iAeD_Qii9nk) 7개 언어 반영 확인. 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상, .fail 은 11/28 4개(포기)뿐.
- 확인 (12/09분 무엿 daikon ame, 12/08 03:4x): fr 가 '증명(preuve)'으로 빠져 있었음 — 원인 fix_terms 평가 줄 규칙이 'Evidence ★ /'(별 1개)만 봐서 별 2개 '★★ /' 는 안 고침(ru Доказательства 도 남음) → 별 개수 상관없이(`yt_localize_backup_20261208_stars.py`), fr 는 Claude 가 직접 씀. 영어 원본 면책 문구 'disease.nose, treat…' 중복(11/24 에 이어 두 번째, 12/07 08:07 영어 원고 다시 붙일 때 생김) → `collect._dedupe_tail`(마침표 바로 뒤에 앞 문장 꼬리가 다시 붙으면 지움, 지난 REVIEW 설명란 전체에서 오늘 것만 걸림, 백업 `collect_backup_20261208_dupetail.py`), REVIEW·final·meta 고침. zh 养生君→养生训, ru 표현·Ёдзёкун, de·es 표현 다듬어 LOCALIZE_CHECKED(백업 `ControlTower\backups\20261208_gw1209_loc\`). 12/08 영어(657K4a6GsUM) 7개 언어 반영 확인(예약 공개 전). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상, .fail 은 11/28 4개(포기)뿐.
- 확인 (12/10분 엘더베리 시럽, 12/09 03:4x): 12/08 고친 별 2개 평가 줄 효과 확인(fr Niveau de preuve·ru Уровень доказательности, 실패 언어 0), 영어 면책 문구 중복 없음. zh 간체·번체가 elderberry 시럽을 '黑莓'(블랙베리)로 → 深色浆果糖浆·接骨木糖浆 고침, 검사 `WRONG_PLANT` 에 elderberry→黑莓 추가(옛 번역이 걸리는 것 확인, 다른 언어 없는 항목은 건너뛰게). 되풀이 표현 코드로(`yt_localize_backup_20261209_phrases.py`): es 'Por favor nota'→'Ten en cuenta', de 'Einige Forschungen'→'Einige Studien', 해시태그 안 아포스트로피 뺌(fr #RemèdesD'hiver). fr tu/vous 섞임·de·ru 명령형 다듬어 LOCALIZE_CHECKED(백업 `ControlTower\backups\20261209_gw1210_loc\`). 12/09 영어(CU9bcVa9RvA) 7개 언어 반영 확인(예약 공개 전). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상, .fail 은 11/28 4개(포기)뿐.
- 확인 (12/11분 무 간 것 daikon oroshi, 12/10 03:4x): 6개 언어 검사 통과, 12/09 넣은 고침(해시태그 아포스트로피·DAY_WORDS) 정상, 영어 면책 중복 없음. 뜻 문제: zh 가 Yojokun 을 《养生论》으로(12/09 养生君 에 이어 두 번째), ru 가 daikon 을 'редис'(래디시)로, zh-TW '擦成絲'(채썰기, 실제는 간 무), es·fr 조건법(rallaría·râperait). 근본(`yt_localize_backup_20261210_yojokun.py`): fix_terms 가 원문에 Yojokun 이 있으면 zh 养生训·養生訓, ru Ёдзёкун 으로 고정, 검사 `WRONG_PLANT` 에 daikon→ru редис(오늘 원래 번역이 걸리는 것 확인). zh 萝卜泥·磨好后, ru редька/дайкон, es·fr 반과거, de 과거형 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\20261210_gw1211_loc\`). 12/10 영어(SQTHLxCCthk) 7개 언어 반영 확인(zh 제목 接骨木糖浆 그대로 들어감). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상, .fail 은 11/28 4개(포기)뿐.
- 확인 (12/12분 토요일 비교 '기운 없을 때' 미역국·간장마늘·토마토달걀볶음, 12/11 03:4x): 6개 언어 검사 통과, 여러 항목 평가 줄 이름표·영어 이름·DAY_WORDS 정상. ① **출처 주소 깨짐**: FSANZ 갈색 해조류·요오드 자료가 `mta-sts.foodstandards.gov.au`(404, 메일 보안용 주소) → `www.`(200 확인) — 원인은 원본 자료 `GrandmaWisdom\data\remedies.json` 한 곳, 그것과 12/12 REVIEW 글·설명 8개·outbox 한·일·영 고침(백업 `ControlTower\backups\20261211_gw1212_loc\`). **한·일 12/12 는 이미 유튜브에 옛 주소로 올라감** → 2026-12-12 사용자 "고쳐": 유튜브 설명란 www 로 바꿈(한 j9qf68pOidg·일 PahicmkJxWU, 바꾼 뒤 다시 읽어 확인, 영어는 원래 정상, 백업 `ControlTower\backups\20261212_gw1212_ytdesc\`), 사이트 글은 고친 REVIEW 로 다시 게시됨. ② zh 가 'miyeok-guk' 를 한글 '미역국'으로 남기고 미역을 海带(다시마)로 → 裙带菜·海帶芽 고침, 검사에 '중국어판 한글·가나 남음' 추가(목록 점 ・ 은 제외, 지난 회차에서 11/21 しじみ汁 만 걸림 = 실제 문제, 백업 `yt_localize_backup_20261211_hangul.py`). es·fr·de·ru 제목 단어마다 대문자·fr 성 일치(Transmis)·de·ru 어순 다듬어 LOCALIZE_CHECKED. 12/11 영어(UqqTbcXkRxQ) 7개 언어 반영 확인(ru 제목 고친 대로). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상($0.017), .fail 은 11/28 4개(포기)뿐.
- 확인 (12/13분 콩나물밥, 12/12 03:4x): 6개 언어 검사 통과, 12/11 넣은 한글·가나 검사·근거 줄 이름표 정상, 영어 원본 면책 중복·이상한 출처 주소 없음. 12/12 영어(-pZd17rCxMU) 7개 언어 반영, FSANZ 주소 www 로 들어간 것·zh 裙带菜 확인. 되풀이: es·fr 조건법(pondría·mettrait, 12/11 에 이어 두 번째)·ru 미래형(положит)·es·fr 제목 단어마다 대문자(두 번째) → 프롬프트에 '할머니가 ~하곤 했다 = 반과거'·'제목은 첫 낱말만 대문자' 규칙, zh '今天的评价'·'#舒适食物'(두 번째) → DAY_WORDS, ru 'Средство, передаваемый'(성 불일치) → RU_WORDS(백업 `yt_localize_backup_20261212_tense.py`). zh '隔天早晨喝多了'(뜻 반대) → '前一晚喝多了，第二天早上', 제목 解酒(효능 주장) 대신 酒后早餐, de 문장 다시 씀, 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\20261212_gw1213_loc\`). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상, .fail 은 11/28 4개(포기)뿐.
- 확인 (12/14분 참마 도로로, 12/13 03:4x): 12/12 넣은 시제(es rallaba·fr râpait·ru натирала)·DAY_WORDS·근거 줄 이름표 정상, 영어 면책 중복 없음(출처 주소 없는 회차). 문제: fr·de·ru 가 yam 을 영어 'yam' 그대로(ru 'в яме' = 구덩이 속), es·fr·de·zh 제목에 'Mountain Eel'·Yam 영어·뜻 빠짐, zh 'Tororo' 로마자, ru «Горная угорь»(성) → igname·Yamswurzel·ямс·山药泥 로 고침. 근본(`yt_localize_backup_20261213_yam.py`): 검사 `PLANT` 에 yam(山药·山藥·ñame·igname·yams·ямс 있어야, 오늘 원래 번역 fr·de·ru 가 걸리는 것 확인), 프롬프트에 yam·영어 별명 번역 규칙. LOCALIZE_CHECKED(백업 `ControlTower\backups\20261213_gw1214_loc\`). 12/13 영어(mTNQEMr9uNA) 7개 언어 반영 확인(zh 酒后早餐 그대로, 예약 공개 전). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상($0.008), .fail 은 11/28 4개(포기)뿐.
- 확인 (12/15분 브라트아펠, 12/14 03:4x): 6개 언어 검사 통과, 시제·DAY_WORDS·근거 줄 이름표 정상, 영어 면책 중복 없음. 뜻 문제: 영어 'unsettled winter evenings'(배가 불편한 밤)를 6개 언어 모두 '불안한·어수선한 밤'(不安定的·inquietas·agitées·unruhig·неспокойные)으로 옮김 → '속이 불편한 겨울밤'으로 고침, de 제목 du(Probier)·본문 Sie 섞임 → Sie, es·fr 제목 다듬음, fr 근거 줄 'Transmise'(12/12 에 이어 두 번째) → `DAY_WORDS` fr 'Transmis' 코드로(백업 `yt_localize_backup_20261214_frtransmis.py`, 시험 확인). LOCALIZE_CHECKED(백업 `ControlTower\backups\20261214_gw1215_loc\`). 12/14 영어(ex06KYESzbw) 7개 언어 반영 확인(fr igname·ru ямс·zh 山药泥 제목 그대로, 예약 공개 전). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상($0.008), .fail 은 11/28 4개(포기)뿐.
- 확인 (12/16분 북엇국, 12/15 03:4x): 6개 언어 검사 통과, 시제·근거 줄 이름표(fr Transmis 코드 효과)·DAY_WORDS 정상, 영어 면책 중복 없음. 뜻 문제: zh 간체·번체가 pollock(명태)을 鳕鱼(대구)로 → 明太鱼干·明太魚乾, 'go easy on the broth'(국물을 적게 드세요)를 5개 언어가 '국물을 적게 쓰라'로 → 고침, fr 제목 96자 → 86자, de 'Koreanische Großmutters'·'getrockneter Seelachsuppe' 문법, ru 문장 문법, zh '轻轻调味'→'清淡调味'. 근본(`yt_localize_backup_20261215_pollock.py`): 검사 `WRONG_PLANT` 에 pollock→zh 鳕·鱈(오늘 원래 번역이 걸리는 것 확인), 프롬프트에 명태·'go easy on the broth' 규칙. LOCALIZE_CHECKED(백업 `ControlTower\backups\20261215_gw1216_loc\`). 12/15 영어(Y2pN0A2IZnw) 7개 언어 반영 확인(de 'Probieren Sie' 제목 그대로, 예약 공개 전). 옛 책 빠짐·VIDEO_REMAKE_WAIT 없음, 번역 비용 정상($0.008), .fail 은 11/28 4개(포기)뿐.
- 확인 (12/17분 사케카스지루, 12/16 03:4x): 6개 언어 중 es·de·ru 가 'sake lees'(酒粕)를 영어 그대로(es 'lees de sake'·de 'Sake-Lees'·ru 'леи саке'), zh 간체·번체가 daikon 을 일본 한자 '大根' 그대로, zh-TW 간체 '炖', 'go easy on the broth' 를 fr·de·ru·es 가 또 '국물을 조심히'(12/16 에 이어 두 번째), de 문법(An einer Nacht·cremige kasujiru)·Heilmittel, fr 제목 성(La→Le kasujiru). 근본(`yt_localize_backup_20261216_lees.py`): 검사 `PLANT` 에 sake lees(posos de sake·lie·Trester·жмых·酒粕), `WRONG_PLANT` daikon→zh 大根(오늘 원래 번역 걸림 확인, 지난 회차는 12/09 무엿 zh 도 같은 실수였음), `GO_EASY` 코드로 '국물 적게', TW_WORDS 炖→燉. 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261217_before.json`). 12/16 영어(uu9RlPjPIVE) 7개 언어 반영 확인(zh 明太鱼干汤 제목 들어감, 예약 공개 전). 12/18분 원고 옛 책 2권(동의보감·음선정요) 확인, VIDEO_REMAKE_WAIT 없음, 번역 비용 정상($0.0095), .fail 은 11/28 4개(포기)뿐.
- 확인 (12/18분 모과차, 12/17 03:4x): 6개 언어 검사 통과, 실패 언어 0, 12/17 고친 GO_EASY·sake lees 규칙 정상. 뜻·문법 문제: es 제목 96자·'Empaca'(포장)·manténlo, fr 'Emballer'(포장)·근거 줄 'Transmise à travers'(다른 꼴), de 'Koreanischer Großmutters'(12/16 에 이어 두 번째)·du 로 씀(다른 날은 Sie), ru 'Средство, передававшийся'(성, 12/12 와 다른 분사)·'Упакуйте'·Амидаллин 철자, zh '每天限制在1杯和1汤匙'(1잔에 1큰술 뜻). 근본(`yt_localize_backup_20261217_ruverb.py`): ru 'Средство, переда…' 는 분사 꼴과 상관없이 코드로 передаваемое, fr 'Transmise à travers' DAY_WORDS, 검사에 de '형용사 + Großmutters' 추가(오늘 원래 번역 걸림, 지난 회차 오판 0). 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261218_before.json`). 12/17 영어(Wbxro78kYf0) 7개 언어 반영 확인(es posos de sake·de Sake-Trester·ru жмыха 제목 들어감). 12/19 비교편은 원래 옛 책 없는 형식(12/12 비교편과 같음, QC 통과). VIDEO_REMAKE_WAIT 없음, 번역 비용 정상($0.0087), .fail 은 11/28 4개(포기)뿐. 노래 모음: Vol.2(wQIcHbvOKH0 1:16:50)·Vol.9(Ul5vkDQ5cZg 1:04:43) 공개, Vol.10(CRSe_2baG3o) 처리 완료·12/17 20:00 공개 예약, **Vol.11(aalr8rsHF9s) 12/15 18:27 올린 뒤 33시간째 '처리 중'·길이 0**(uploaded.json recovered_existing_same_title — 예전 Vol.2 와 같은 상태) → 지우고 다시 올릴지 사용자 결정 대기.
- 확인 (12/19분 토요일 비교 '속 불편할 때', 12/18 03:4x): **아직 영상이 없어 6개 언어 확인 못 함** — 할머니 영상 작업(gw_video, 00:10·10:00·18:00, 오늘과 내일만 만듦)이 12/18 00:10 에 줄을 섰지만 03:4x 까지 시작 안 함(다른 작업 대기, 12/17 도 01:21 에 시작). 원고는 QC 통과·옛 책 없는 비교편 형식(정상)·대본 74초. 12/20분(파티나 데 피리스)은 새 쇼츠 규칙대로 옛 책 장면이 만드는 법 뒤(36–44초)지만 실제 영상 80.7~84.2초(목표 60~75초보다 김). 사이트 번역: 12/20 글 6개 언어가 12/17 03:57 OpenAI **429(요청 너무 많음)** 로 3번씩 '실패'로 세져 포기돼 있었음 → 근본(`gw_translate_backup_20261218_transient.py`·`site_publish_backup_20261218_transient.py`): `gw_translate.LAST_TRANSIENT` — 429·5xx·시간 초과만으로 실패하면 포기 횟수에 안 셈, 429 면 20초 쉬고 다시(시험: 429 흉내 → 안 셈, 검사 실패 → 셈), 12/20 .fail 6개 지움. 12/18 영어(8qU8ZJKaUtk) 7개 언어 반영 확인(de 'Quittentee einer koreanischen Oma'). 노래 모음 Vol.10(CRSe_2baG3o) 공개됨, **Vol.11(aalr8rsHF9s) 아직 처리 중·길이 0(약 57시간)** — 사용자 결정 대기. 12/19분 확인은 12/18 11:40 다시.
- 확인 (12/19분 다시, 12/18 11:4x): gw_video 가 11:16 에 시작해 11:27 영상 완성(대기열이 길었음, 실패 아님), 11:41 6개 언어 받고 확인 대기. 검사 통과·실패 언어 0. 고친 것: 'use half the bouillon'(고형 육수 반 개)를 6개 언어 모두 '육수(국물) 반'으로 옮김(혈압 주의 문장이라 뜻이 중요) → 반 개로, de 제목·본문 du → Sie, es 제목 '¿Te duele el estómago?' → '¿Estómago revuelto?'·근거 줄 'Pasada'(성) → Transmitido, fr 와파린 문장, ru 문법·saunf 로마자. LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261219_before.json`). **영상 길이: 비교편 실제 86.0(ko)·89.6(ja)·94.7(en)초 — 대본은 74초인데 새 쇼츠 목표 60~75초보다 김**(12/20 새 레시피도 80.7~84.2초) → 사용자 결정 대기. 12/18 고친 번역 규칙으로 12/20 사이트 글 6개 언어 번역 완료(.fail 없음). 12/19 Pexels 검색 6번 HTTPError(이미 쓴 영상 다시 씀). 노래 모음 Vol.11 이 처리 멈춘 원인 후보: `upload.py _same_on_channel` 이 같은 제목 영상이 있으면 처리 상태를 안 보고 그대로 받아들임(recovered_existing_same_title) → 고칠지 사용자 결정 대기.
- 확인 (12/20분 파티나 데 피리스, 12/19 03:4x): 이미 12/17 03:58 다른 Claude 작업이 6개 언어 확인(429 로 비어 있던 것을 직접 씀)·LOCALIZE_CHECKED → 12/17 04:08 업로드됨(vMti-rOfXOA, 1:21, 12/20 12:00 미국 동부 공개 예약, 7개 언어 들어감 확인). 다시 읽어 보니 검사 통과·배(pear)·Apicius·옛 책 이름·꿀 1살 경고 모두 맞음, 작은 문제 하나 ru 'Тоный погам'(동의보감 음역 틀림) — 이미 올라가 그대로 둠. 12/19 영어(Z6y13zFMG1Q) 7개 언어 반영 확인(고친 '반 개'·de Sie 제목 그대로). 12/21분 원고 옛 책 2권(동의보감·본초강목), VIDEO_REMAKE_WAIT 없음, 번역 비용 12/18 $0.03(정상 범위), .fail 은 11/28 4개(포기)뿐. **노래 모음 Vol.11(aalr8rsHF9s) 12/18 20:00 예약대로 '공개'됐지만 여전히 처리 중·길이 0 — 공개된 채 재생 안 되는 상태**, 사용자 결정 대기.
- 확인 (12/21분 펀지스 중세 영국 버섯·리크 스튜, 12/20 03:4x → 영상이 대기열에 있어 12:1x 다시): gw_video 12/19 18:00 대기 → 12/20 11:05 시작·11:28 완성(대기열, 실패 아님), 원고 QC 통과·세 언어 옛 책 있음. 영상 길이 ko 81.4·ja 83.8·en 84.8초(목표 60~75초보다 김, 기록만). 6개 언어 검사 통과였지만 뜻 문제: **leek(리크)를 zh 韭菜(부추)·ru лук(양파)로** — 와파린 주의 문장이라 중요 → 韭葱·韭蔥·лук-порей. 근본(`yt_localize_backup_20261220_leek.py`): 검사 `PLANT` 에 leek(韭葱·韭蔥·puerro·poireau·Lauch·порей, 오늘 원래 번역 zh·ru 걸림 확인), 프롬프트에 leek 규칙. zh 책 이름 《Cury的形式》→《The Forme of Cury》·로마자 Funges 에 중국어 이름 붙임, ru гуляш→рагу, de 'Kalte Abend'→Kalter, es Transmitido 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261221_before.json`). 12/20 영어(vMti-rOfXOA) 7개 언어·공개 예약 확인. VIDEO_REMAKE_WAIT 없음, .fail 은 11/28 4개(포기)뿐. 노래 모음 Vol.11(aalr8rsHF9s) 여전히 공개·처리 중·길이 0 — 사용자 결정 대기.
- 확인 (12/22분 서여탕 1540년 수운잡방 소고기·마 국, 12/21 03:4x): 영상 12/21 01:42 완성(ko 84.2·ja 90.2·en 82.8초, 목표보다 김·기록만), 원고 QC 통과·옛 책 있음. 6개 언어 검사 통과였지만 뜻 문제: zh 가 Seoyeotang 을 '西洋汤'(서양 수프)·Suunjapbang 을 '顺子饭方'·Yojokun 을 '余食训'(12/09 养生君·12/11 养生论 에 이어 세 번째), ru 'Тоный погам' 류 책 이름 음역이 매번 다름 → 근본(`yt_localize_backup_20261221_books.py`): `BOOK_NAMES` — 영어 참고 자료 줄이 '・<책 이름> (' 이면 번역 줄 이름 자리를 정해진 이름으로(동의보감·본초강목·양생훈·음선정요·수운잡방, zh 간체·번체·ru; 오늘 원래 번역 zh 余食训 → 养生训 확인). zh 첫 줄 薯蓣汤·需云杂方·糖浆水·문장, ru Соёттан·문법, es Transmitido(세 번째)·제목 다듬어 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261222_before.json`). **사이트 글 12/22 6개 언어가 모두 '링크 주소 다름'으로 포기돼 있었음** — 원인: 번역이 표 안 링크 주소를 옆 줄 주소로 바꿔 씀(본초강목 菜之一 → 菜之二, 실제 번역 한 번으로 확인) → `gw_translate._restore_links`(링크 수가 같으면 원문 순서대로 주소를 되돌림, 글자만 번역, 백업 `gw_translate_backup_20261221_links.py`, 시험: 바뀐 주소 → 검사 통과·원문과 같음), 12/22 .fail 6개 지워 다시 번역. 12/21 영어(Q4_0sfPHYn0) 7개 언어·zh 韭葱 제목 반영 확인. Vol.11(aalr8rsHF9s) 여전히 공개·처리 중·길이 0 — 사용자 결정 대기.
- 확인 (12/23분 슬릿 소프스 중세 영국 리크 토스트, 12/22 03:4x): 영상 12/22 01:49 완성(ko 82.4·ja 83.8·en 84.8초, 기록만), 원고 QC 통과. 6개 언어 검사 통과, 12/20 leek·12/21 BOOK_NAMES 규칙 정상(zh 韭葱·养生训·东医宝鉴). 고친 것: zh 《Cury的形式》(12/21 에 이어 두 번째) → `BOOK_NAMES` 에 The Forme of Cury·본문 첫 줄도 코드로 원래 이름, de 제목 'Probier'·'Folge uns'(du, 12/15·12/18 에 이어 세 번째) → fix_terms 가 Sie 로(백업 `yt_localize_backup_20261222_forme.py`), zh Slete soppes 중국어 이름·FoodSafety.gov, es·de·fr·ru '리크 흰 부분' 문장 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261223_before.json`). 12/21 고친 링크 되돌리기 효과: 그 뒤 '링크 주소 다름' 없음, 12/22·12/23 사이트 글 6개 언어 모두 저장소에 있음. **사이트 글에도 같은 실수**: 12/21·12/23 중국어 간체·번체가 리크를 韭菜(부추)·葱(파)로, 책 이름 《Cury的形式》 → `gw_translate`(백업 `gw_translate_backup_20261222_plants.py`) `_fix_names`(책 이름 코드로) + `_plant_bad`(쇼츠와 같은 PLANT·WRONG_PLANT 표로 검사 → 다시 번역; 지금 캐시 zh 4편이 걸리고 es·ru 는 통과 확인), 그 4편 캐시 지워 다시 번역. 12/22 영어(XGhT94pugGk) 7개 언어·zh 薯蓣/牛肉山药汤 제목 반영 확인. Vol.11(aalr8rsHF9s) 여전히 공개·처리 중·길이 0 — 사용자 결정 대기.
- 확인 (12/24분, 12/23 03:4x): **노예2 연결 안 됨** — Desktop Commander 마지막 연결 약 2시간 전(12/23 01:4x 무렵), jeff 에서 집 안 주소 ping 은 응답하지만 receiver(8765) 닫힘, Tailscale(100.80.123.118) 8765 도 안 됨, 노예1 에서 ping 은 시간 초과 → 12/02 와 같은 모양(다시 시작 뒤 로그인 전이거나 멈춤으로 보임). 6개 언어 확인·12/22 사이트 번역 고침 효과 확인 못 함. 12:10 다시 시도 예약.
- 확인 (12/24분 동파두부 송나라 『산가청공』, 12/23 12:1x 다시 — 03:4x 는 노예2 꺼짐): 노예2 는 12/23 08:34 다시 켜짐(전날 17:55·12/21 두 번도 다시 시작 기록, 원인은 아직 모름). 영상 12/23 00:16~00:24 완성(ko 79.5·ja 88.1·en 89.9초, 기록만), 원고 QC 통과. 6개 언어: es·fr·ru 가 '13th-century' 를 siglo XIII·XIIIe siècle·XIII века 로마 숫자로 써서 '숫자 빠짐'으로 떨어져 있었음(맞는 번역) → `yt_localize.check` 가 'N세기' 숫자는 로마 숫자가 있으면 통과(`_roman`), 다시 받음. scallion(쪽파)을 es cebollino·fr ciboulette·de Schnittlauch(차이브)로 → 고침 + 검사 `WRONG_PLANT`·프롬프트 규칙(사이트 번역 프롬프트도), zh 调味要清淡, es·fr·ru 문장 다듬어 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261224_before.json`, 코드 백업 `yt_localize_backup_20261223_century.py`·`gw_translate_backup_20261223_plantre.py`). 12/22 고친 사이트 식물 검사 효과: zh 12/21·12/23 다시 번역돼 韭葱 들어감(韭菜 0, Cury的形式 0). 그런데 다시 번역해도 韭菜가 계속 나와 12/21·12/23 cn·tw, 12/22 cn·tw(yam)가 3번 실패로 포기돼 있었음 → 원문에 chive 가 없으면 韭菜→韭葱·韭蔥 코드로 바꿈(쇼츠·사이트 둘 다), yam 은 古名 薯蓣·薯蕷도 맞게(정규식), .fail 4개 지워 다시 번역. 12/23 영어(alxQq4eWTG0) 7개 언어·예약 공개 확인. Vol.11(aalr8rsHF9s) 여전히 공개·처리 중·길이 0 — 사용자 결정 대기.
- 확인 (12/25분 에도 시대 『요리 이야기』 남만 요리 닭·무 조림, 12/24 03:4x): 영상 12/24 02:37~02:49 완성(ko 81.5·ja 93.5·en 94.9초, 기록만), 원고 QC 통과. 12/23 고친 것 효과: es·fr·de·ru 통과(숫자·쪽파 검사 걸림 없음), 'go easy on the broth' 코드 정상. zh 간체·번체가 daikon 을 일본 한자 '大根' 그대로 써서 빠짐(12/09·12/17 에 이어 세 번째) → 코드로 白萝卜·白蘿蔔(쇼츠 `yt_localize.fix_terms`·사이트 `gw_translate`, 대근あめ·おろし 같은 일본어 이름은 그대로, 백업 `yt_localize_backup_20261224_daikon.py`·`gw_translate_backup_20261224_daikon.py`), 다시 받음. zh-TW 南蚌(조개)→南蠻, es·fr·de·ru 제목·문장 다듬어 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261225_before.json`). 사이트 글: zh 12/21·12/23 간체 韭葱, 12/22 山药 들어감 확인(韭菜 0). 남은 실패 12/25 cn·tw(大根)·12/23 tw → .fail 지워 다시 번역. 12/24 영어(jYsPbRlCtPc, 1:30) 7개 언어·예약 공개 확인. 번역 비용 12/23·24 하루 $0.06. **노예2 는 다시 켜진 적 없음**(마지막 부팅 11/09 01:04, 41·6008·1074·42 기록 0) — 12/22·23 기록은 Windows 시각 맞춤(Kernel-General 1)이었음 → 12/23 새벽 끊김은 네트워크·연결 쪽(08:34 시각 맞춤 = 다시 연결된 때로 보임). Vol.11(aalr8rsHF9s) 여전히 공개·처리 중·길이 0 — 사용자 결정 대기.
- 확인 (12/26분 송나라 『산가청공』 옥삼갱(무·쌀 국), 12/25 03:4x): 영상 12/25 02:16~02:31 완성(ko 82.2·ja 88.8·en 87.3초, 기록만), 원고 QC 통과. 12/24 고친 zh 大根→白萝卜 효과 확인(쇼츠 zh 통과, 12/25 영어 545B2g7io3I 7개 언어에 白萝卜 들어감). ru 가 daikon 을 또 'редис'(래디시)로 써서 빠짐(12/11 에 이어 두 번째), de 는 Radieschen(작은 빨간 무), zh 가 玉糁羹(옥삼갱)을 玉笋羹(죽순국)으로 → `yt_localize.fix_plant_words`(ru 격 꼴별로 дайкон, de Rettich, zh 玉糁羹·玉糝羹; 쇼츠·사이트 `gw_translate._fix_names` 둘 다 사용, 백업 `yt_localize_backup_20261225_daikon2.py`·`gw_translate_backup_20261225_daikon2.py`), es 근거 줄 'Transmitida a través' 코드로, `BOOK_NAMES` 에 『산가청공』(ru Шаньцзя цингун). ru 다시 받고 제목·문장 다듬어 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261226_before.json`). 사이트 글: 12/25 cn 은 고친 코드로 시험 번역 통과(.fail 지움), 12/23 tw 는 리크를 대만식 '蒜苗'(맞는 말)로 써서 검사가 떨어뜨리고 있었음 → 검사 PLANT tw 에 蒜苗·青蒜 허용, 12/26 tw 는 '목록 수 다름 40→39'(번역이 목록 하나를 합침) — .fail 3개 지워 다시 번역(또 실패하면 그 언어만 빠짐). 번역 비용 12/24 $0.10·12/25 $0.05. Vol.11(aalr8rsHF9s) 여전히 공개·처리 중·길이 0 — 사용자 결정 대기.
- 확인 (12/27분 에도 시대 『요리 이야기』 다마고 후와후와(달걀찜), 12/26 03:4x): 영상 12/26 02:10~02:20 완성(ko 82.1·ja 83.5·en 87.3초, 기록만), 원고 QC 통과. 12/25 고친 fix_plant_words 효과 확인(사이트 글 12/26 ru дайкон·de Rettich·zh 玉糁羹, 12/26 영어 kum2Ad4fJMU 7개 언어에 그대로 들어감, 12/25 cn 사이트 글 번역 완료). 쇼츠: cn·tw·fr·ru 가 '160°F (71°C)' 의 화씨를 빼고 섭씨만 써서(맞는 번역) '숫자 빠짐'으로 떨어져 있었음 → `yt_localize.check` 가 섭씨가 있으면 화씨 숫자는 안 셈(백업 `yt_localize_backup_20261226_fahrenheit.py`), 4개 언어 다시 받음. 되풀이 표현 코드로: es 'a al menos'·'Por favor, habla'(두 번째), zh '请轻轻调味'(세 번째)→调味要清淡, fr 'à au moins', `BOOK_NAMES` 에 『요리 이야기』(ru Рёри моногатари), ru 제목·이름 다듬어 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261227_before.json`). 사이트 대만판 실패 2편 원인 찾음: 12/26 = 번역이 참고 자료 줄 하나(Yojokun, rice porridge)를 매번 빼먹음 → `gw_translate._restore_ref_lines`(목록 줄이 모자랄 때만, 주소가 빠진 원문 줄을 앞 줄 다음에 넣음, 책 이름은 정해진 이름, 백업 `gw_translate_backup_20261226_refline.py`; 실제 번역으로 시험 → 통과), 12/23 = 리크를 간체 '韭葱'·'青蔥'으로 → 대만판 韭葱→韭蔥, 원문에 파 종류가 없으면 葱·大蔥→韭葱/韭蔥(쇼츠·사이트 공통 fix_plant_words). .fail 2개 지워 다시 번역. 번역 비용 12/25 $0.11·12/26 $0.02(+시험 약 $0.02). Vol.11(aalr8rsHF9s) 여전히 공개·처리 중·길이 0 — 사용자 결정 대기.
- 확인 (12/28분 아피키우스 고대 로마 쿠민 당근, 12/27 03:4x): 영상 12/27 02:02~02:11 완성(ko 82.6·ja 81.5·en 88.1초, 기록만). 6개 언어 검사 통과·실패 언어 0, 12/26 고친 화씨 검사·zh 调味要清淡·근거 줄 이름표 정상. 사이트 대만판 12/23(韭蔥)·12/26(_restore_ref_lines) 다시 번역 성공(.fail 은 11/28 4개 포기분뿐). 고친 것: ru 가 cumin(쿠민)을 'тмин'(캐러웨이)으로·제목 'Римские моркови'(복수 틀림) → кумин·Римская морковь, es 근거 줄 다른 꼴 'Transmitida de generación en generación'. 근본(`yt_localize_backup_20261227_cumin.py`): `fix_plant_words` 에 원문 cumin 이면 ru тмин→кумин(격 꼴별)·de Kümmel→Kreuzkümmel·fr carvi→cumin·es alcaravea→comino(쇼츠·사이트 공통), es Transmitida 두 꼴 모두 코드로. zh 成分说明→食材说明, de·es 문법 고쳐 LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261228_before.json`). 12/27 영어(jGdaNe0tQh0, 1:28) 7개 언어·예약 공개 확인. 번역 비용 12/26 $0.08. Vol.11 다시 올린 것(upwJFM7xSio) 공개·처리 성공·1:50:52.
- 확인 (12/29분, 12/28 03:4x): **노예2 연결 안 됨** — Desktop Commander 마지막 연결 약 11시간 전(12/27 16시 무렵), 노예1 에서 집 안 주소 ping 은 '대상 호스트에 연결할 수 없음'(노예2 가 네트워크에 없음 — 꺼짐·잠듦), Tailscale 시간 초과, jeff 에서 8765·ping 모두 실패 → 11/30 전원 끊김과 같은 모양으로 보임. 6개 언어 확인·12/27 고친 것 효과·노래 모음 Vol.12·13 확인 못 함. 12:10 다시 시도 예약.
- 12/28 12:1x 다시 시도: 노예2 여전히 꺼짐(노예1 ping '대상 호스트에 연결할 수 없음'·Tailscale 시간 초과, Desktop Commander 마지막 연결 약 8시간 전 = 12/28 04시 무렵 잠깐 붙었다가 다시 끊김, jeff 도 이번엔 오프라인). 사용자에게 노예2 켜 달라고 알림, 12/29분·12/30분 함께 12/29 03:40 확인 예약.
- 확인 (12/29·12/30분, 12/29 03:4x — 노예2 다시 연결됨): **노예2 꺼진 원인 = 전원 끊김 아님, 화면이 꺼지면서 '모던 대기(S0 저전력 대기)'로 들어감**(이벤트 506 12/27 16:35 'SC_MONITORPOWER' → 12/28 18:56 마우스로 깨어남, 사이 잠깐 깨어남 3번, 다시 시작 없음, AC 연결 그대로) — 전원 설정 바꾸기는 사용자 승인 필요. 12/29 가지누르미(1670 음식디미방): zh 가 책 이름을 《饮食指南》으로·tw 간체 葱, de 문장 깨짐, es cepillada·fr brossée(솔질) → 고침. 12/30 수황독(산가청공, 토란): **zh 가 taro(토란)를 山药(참마)·es ñame 로**, zh 苏黄肚(이름 틀림), ru 성·Шаньцзя Циньгун → 고침. 근본(`yt_localize_backup_20261229_taro.py`): `BOOK_NAMES` 에 음식디미방(饮食知味方·飲食知味方·Ымсик тимибан), PLANT·WRONG_PLANT 에 taro, `fix_plant_words` 가 원문 taro 면 zh 山药→芋头·tw 山藥→芋頭·es ñame→taro(해시태그 안도), tw 葱→蔥 전체, zh 成分说明→食材说明(12/28·30 두 번), ru Шаньцзя цингун·'об ингредиентах'. 두 편 검사 통과·LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20261229_before.json`·`loc_20261230_before.json`). **사이트 글 12/29 6개 언어 중 5개 포기·12/30 es·ru 실패** 원인: 원문 재료표 '15 ml (1 Tbsp: 10 ml for brushing, 5 ml for the gravy)' 같은 미국식 단위 괄호를 번역 지시대로 통째로 빼면 그 안 '10' 이 빠짐으로 셈 → `gw_translate.check` 가 미국식 단위(tsp·Tbsp·cup·oz·inch…)로 시작하는 괄호도 '(about …)' 처럼 안 셈(백업 `gw_translate_backup_20261229_usparen.py`, 실제 번역 시험 12/29 es·12/30 es 통과), .fail 지워 다시 번역. 영상 길이 12/29 ko 83.1·ja 87.2·en 92.2, 12/30 ko 82.3·ja 89.4·en 92.2초(기록만). 12/28 영어(nRdopvf_NrE) 7개 언어 반영 확인. 번역 비용 12/28 $0.19. 노래 모음: Vol.12 공개·처리 성공, **Vol.13(12/17~20) NOT_BUILDABLE — 12/18~20 DJ 영상은 노예1 이 만들어 노예1 에만 있고(D:\SNB_REMAKE\home\SeniorNews_AssetVault\DJ_AKI\PRODUCTION_SYNC3\PROGRAM_CURRENT), 노예2 모음 엔진은 노예2 폴더만 봄**(완성 방송은 업로드 뒤 지워짐) → 고칠 계획 사용자 확인 대기, **Vol.14(12/21~24) 만들어짐·업로드 승인 대기**. 밀린 것: 과거뉴스 한·일·미 12/29 까지 올라감, 시니어 미국 12/28 오전까지·일본 12/27 오전까지(따라잡는 중).
- 확인 (12/31분, 12/30 03:4x): **6개 언어 확인 못 함 — 12/31 영상이 안 만들어짐. 원인: 노예2 외장 USB 하드 F:(F:\N2) 가 12/29 23:43 부터 연결 끊김**(System 로그 Disk 153 IO 재시도, 지금 F: 없음). F:\N2 를 쓰는 것 모두 멈춤: 할머니 `VIDEO_CACHE`(정션 → F:\N2\GW_VIDEO_CACHE) → 12/31 한·일·영 VIDEO_ERROR, 시니어 일·미 12/29 오전부터 제작 멈춤(APPROVED_STOCK·DJ 프로그램), 노예1 밀린 회차 stock.sqlite3 404 CRASH, 과거뉴스 노예2 로 보내기(tm_from_jeff) 실패. 밤사이 온콜이 코드를 '저장소 없으면 기다림'으로 고쳐 둠(video_maker·n1_queue·tm_backfill, 데이터 손실 0) → **사용자가 USB 하드를 다시 꽂아야 풀림**(하루에 두 번 끊김 → 케이블·포트 의심). 12/29 고친 것 효과: 12/29 영어(pI-svCcg7hw, 1:33) 7개 언어 반영(zh 醬汁烤茄子 제목 그대로), 사이트 글 12/29 6개 언어 모두 번역됨(미국식 단위 괄호 고침 효과), 12/30 은 5개 언어 됨. 12/30 ru 는 '목록 수 48→47' 로 포기 — 번역이 안전 문장 줄('밀 알레르기면 쌀가루') 하나를 3번 다 빼먹음 → `gw_translate._repair_lists`(같은 '## ' 칸끼리 목록 줄 수를 비교해 다른 칸만 그 칸 원문을 작게 다시 번역, 백업 `gw_translate_backup_20261230_listrepair.py`, 실제 시험: 빠진 줄 들어가고 검사 통과), .fail 지워 다시 번역. 번역 비용 12/29 $0.14. 노래 모음 Vol.14 승인 대기 그대로. 12/31분 확인은 12:10 다시.
- 12/31분 다시 확인(12/30 12:1x): F: 여전히 없음 → 12/31 영상 없음(10:26 gw_video WAITING_STORAGE_OFFLINE, 오류 없이 기다림), 노예1 n1_remake 여전히 CRASH(stock.sqlite3 404), 6개 언어 확인 못 함. 12/30 ru 사이트 글은 `_repair_lists` 고친 뒤 번역됨(.fail 없음). 사용자에게 휴대폰 알림. 1/1분 확인 12/31 03:40 예약(그때 12/31분도 함께).
- 확인 (12/31·1/1분, 12/31 03:4x): **F: 여전히 없음(약 28시간)** → 할머니 12/31·1/1 영상 없음(gw_video 10:26·18:01·00:10 모두 WAITING_STORAGE_OFFLINE), 노예1 n1_remake 계속 CRASH, 6개 언어 확인 못 함. outbox gw_en 은 12/30 까지. 사용자에게 휴대폰 알림 + 제안: 할머니만 임시로 `GrandmaWisdom\VIDEO_CACHE` 를 C: 새 폴더로 돌리면(배경 영상 캐시라 다시 받으면 됨, C: 여유 약 55GB) 할머니는 다시 돎 — 시니어는 F: 의 APPROVED_STOCK 이 있어야 해서 안 됨. 사용자 답 대기. 1/2분 확인 1/1 03:40 예약.
- 확인 (1/1·1/2분, 1/1 03:4x): **노예2 F: 다시 연결됨** → 할머니 1/1·1/2 영상 만들어짐(영어 68.1초 — 처음으로 목표 60~75초 안), 한·일 1/1·1/2 업로드 완료, 시니어 일본 12/31·미국 12/30 까지 올라감(따라잡는 중), 과거뉴스 한·일·미 1/1 까지. 1/1 이리토리(1643 『요리 이야기』): zh-TW 가 통째로 비어 있어 Claude 가 직접 씀, zh 伊利托里(음역)→煎鸡·제목, es·fr·ru 제목, ru минара→минари. 1/2 외화채(1670 음식디미방): **zh 가 책 이름을 또 《饮食指南》으로**(12/29 에 이어 두 번째)·오이화채를 黄瓜拌菜로, 컬페퍼 책 이름 《库尔佩珀的完整草药》, es ensalada de pepino, ru мунг→маш. 근본(`yt_localize_backup_20270101_booknames.py`): `BOOK_NAMES` 에 컬페퍼(《卡尔佩珀草药全书》·«Полный травник Калпепера»), `BODY_BOOK_FIX` — 원문에 그 책이 있으면 본문 어디든 틀린 책 이름(饮食指南·Эумсик Димибан)을 정해진 이름으로. 두 편 검사 통과·LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20270101_before.json`·`loc_20270102_before.json`). 사이트 글 1/1 cn·ru .fail 2·1번(포기 전, 다시 시도 중). 번역 비용 12/29 $0.14·12/30 $0.004·1/1 $0.05. **노예1 D: 가득 참(빈 공간 0)** → n1_remake `No space left on device` 로 멈춤. 원인: 노예1 에는 노예2 의 disk_guard 같은 정리가 없어 시니어 제작 폴더가 쌓임(SNB_REMAKE 481GB, 7일 넘은 제작 폴더 약 181GB = Daily_Output 94·WEST_V28 47·DJ BROADCAST_FINAL 40) → 지울지·노예1 자동 정리 넣을지 사용자 결정 대기. 노래 모음 Vol.14 승인 대기 그대로.
- 확인 (1/3분 아피키우스 오바 스퐁기아, 1/2 03:4x): 6개 언어 중 **es·fr·ru 가 비어 있었음** → Claude 가 직접 씀, zh 는 책·음식 이름을 로마자(Apicius·Ova Spongia)로 둠(12/20·12/28 에 이어 세 번째) → 《阿皮基乌斯食谱》·蛋奶海绵饼. 근본(`yt_localize_backup_20270102_leeklike.py`): `BOOK_NAMES`·`BODY_BOOK_FIX` 에 Apicius(cn·tw·ru, 주소 안 글자는 안 바꿈), '4th–5th century' 같은 범위를 로마 숫자(IV–V)로 쓰면 '숫자 빠짐'으로 안 셈. 6개 언어 검사 통과·LOCALIZE_CHECKED(백업 `ControlTower\backups\loc_20270103_before.json`). **사이트 글 1/1 cn·ru 가 포기돼 있던 원인**: 원문 재료 'a leek-like scallion'(리크 같은 파, 비유)을 리크로 보고 '리크 이름 다름'으로 3번 떨어뜨림 → 쇼츠·사이트 공통 리크 규칙이 'leek-like' 는 리크로 안 봄(`gw_translate_backup_20270102_leeklike.py`), .fail 지워 다시 번역. 1/1 영어(Pf8fwm8Tejg 공개)·1/2 영어(PabbzCoVYBk 예약) 7개 언어 반영 확인. 번역 비용 1/1 $0.11·1/2 $0.03. 시니어 일·미 1/1 까지 올라감(따라잡음), 과거뉴스 1/2 까지. 노래 모음 Vol.14(TPBs17cxwiQ, 1:31:47) 사용자 승인(1/1) → 공개·처리 성공, **Vol.15(12/25~28) 만들어짐·승인 대기**. 노예1 D: 가득 참·Vol.13 고치기는 사용자 답 대기(노예1 밀린 회차 대기열은 지금 0).
- 이미 올라간 영상은 그대로 둠(사용자). 자막 트랙은 다른 권한(영상 관리·자막) 로그인이 필요 → 아직 안 함. 언어별 목소리(다국어 오디오)는 API로 못 올림(스튜디오에서만, 쇼츠 지원 여부 확인 필요).
- 2단계(나중에): 반응 좋은 언어만 채널 따로.

## 할머니 레시피 「사 먹을 텐데…」 코너 (2026-11-17 사용자 결정)
- 설계도: Claude 문서 「할머니 레시피 「대신 사 먹는다면」 코너 설계도」. 코너 이름 **어차피 사 먹을 텐데…** / どうせ外で食べるなら / Eating out anyway?
- 내용: 오늘 레시피 주재료가 든 사 먹기·배달 메뉴 하나 → 메뉴를 재료로 나눠 재료마다 옛 책(동의보감·본초강목·컬페퍼) 효능 문장을 "책에 이렇게 쓰여 있다"로 소개(숙취·병명도 책 그대로, 사용자 결정) → "한번 드셔 보세요". 영상 끝 안내 바로 앞, 쇼츠·가로 둘 다, 월~금 새 레시피 + 일요일 모아보기(토요일 비교는 아직).
- 메뉴 고르는 순서: 그 나라 일반 메뉴 → 같은 재료 아시아 식당 메뉴(미국) → **효능이 비슷한** 재료가 든 메뉴(사용자: "대체가 아니라 효능·효과가 비슷한 것") → 없으면 그날 코너 빠짐. '비슷한 효능' = 원문 장부 tags 첫째(대표 효능)가 같은 재료 우선. 대사도 "옛 책에 ○○와 비슷한 효능이 적힌 △△". 오늘 레시피와 같은 음식(same_as)은 추천 안 함.
- 노예2 파일: `GrandmaWisdom\alt_menu.py`, `data\menu_ledger.json`, `data\classic_seed.json` → `build_classic.py`가 원문 사본(`data\classic_src\corpus.json`)과 글자 그대로 대조해 `data\classic_ledger.json`. AI 비용 없음. `video_maker.build_video`에 호출(START_DAY 2026-11-22 부터), 사이트 글은 `publisher\site_publish.py with_alt_menu`가 참고 자료 위에 표로 넣음.
- 2026-11-17 전환(사용자 결정 ①): 코너 시작에 **오프닝 영상** 4초 — 영화 배급사 오프닝 분위기(어두운 화면·빛줄기·금빛 "할머니 건강레시피 제공", 웅장한 소리, 특정 회사 로고·오프닝은 따라 하지 않음) → "띠링!" 반전 → 장난스러운 타이틀 롤 "어차피 사 먹을 텐데..."(글자가 통통 떨어짐, 색 점, 징글). 소리는 전부 직접 합성. 글꼴 OFL: Jua·Mochiy Pop One·Chewy / Nanum Myeongjo·Shippori Mincho·Cinzel Decorative. 만드는 도구 `GrandmaWisdom\make_stinger.py` → `assets\alt_stinger\stinger_<ko|ja|en>_<wide|short>.mp4`. video_maker 가 코너 맨 앞에 그대로 끼움(`clip` 장면), 코너 동안 위 큰 제목은 코너 이름, 끝 안내에서 레시피 제목으로 돌아옴. 코너 이름(한국어) **어차피 사 먹을 텐데…**.
- 2026-11-17 계화(木犀花, 본초강목 '生津辟臭化痰') 원문 추가 → 11/27 계화차도 세 나라 모두 코너(대표 효능 '가래'가 같은 생강·무·사과). 원문 장부 42줄.
- 2026-11-17 순서 고침: 코너는 영상 **맨 끝**(할머니 마지막 인사 → 오프닝 → 코너). 오프닝 타이틀 롤에 작은 글씨 "레시피 알려 드려도..." 추가.
- 2026-11-17 사이트 **'집에서 만들기'(menu) 코너**(사용자 승인): 코너 메뉴의 만드는 법 글 `content/gw/<나라>/menu/<첫 방송일>-am.md`(재료표·만드는 법·팁·옛 책 표, 구글 레시피 데이터). 9개 레시피 사이트 sections 에 `menu` 추가(아래 메뉴 아이콘 Lucide utensils). 영어 글 → 노예2 gw_translate 로 6개 언어.
  - `hold_until: YYYY-MM-DD` 머리말 → 그 날짜 전엔 사이트에 안 넣음(build.py). 둘째 코너부터는 글이 생겨야 탭·목록이 생김. 레시피 첫 화면의 '오늘' 날짜·지난 글은 첫 코너(recipe) 기준.
  - 메뉴 글에는 영상 자리 표시·'오늘의 레시피' 표시 없음(macros.html).
  - 노예2 `GrandmaWisdom\data\menu_pages.json` {나라: {메뉴: 글 날짜}} → `alt_menu.py` 가 ① 코너 마지막 대사에 "만드는 법은 채널 프로필 링크의 홈페이지에 있어요" ② 레시피 사이트 글 코너 단락에 `../menu/<날짜>-am.html` 링크. 새 메뉴가 나오면 글을 만들고 여기에 추가.
  - 11/22~27 메뉴: 한국 쌀국수·애플 시나몬 파이·수정과·버섯전골·카레라이스·대추차 / 일본 フォー·アップルパイ·チャイ·きのこの炊き込みご飯·カレーライス(11/26)·ぶり大根 / 미국 Pho·Apple pie·Chai latte·Mushroom risotto·Chicken tikka masala·Hot apple cider.
- 2026-11-17 배경 영상 고침(사용자 승인): `video_maker.stock_clip` — Pexels·Pixabay 모두 새 영상이 없으면 이미 쓴 영상을 다시 씀(전에는 무늬 배경만 나옴, 로그 `STOCK_REUSE`). 세 나라 공통. 백업 `backups\video_maker_20261117_reuseclip.py`.
- 남은 일: 시험 영상(노예2 `OUTPUT\ALT_TEST_20261117`) 사용자 확인 → 괜찮으면 시험 폴더·`LOGS\alt_test_run.py` 삭제.
- 2026-11-17 밤 시험 영상 점검: 가로 영상 코너 첫 2컷이 **초록 크로마키 영상**(pixabay_51927, 'apple pie' 검색) → `video_maker.green_screen()`: 앞·가운데·뒤 3장의 형광 초록 비율 25% 넘으면 안 씀(로그 `GREEN_SCREEN_SKIP`, 결과 `VIDEO_CACHE\green_check.json`), Pexels 캐시·Pexels 받기·Pixabay 세 곳. 최근 영상 93개 검사 오판 0. 백업 `backups\video_maker_20261117_greenscreen.py`. 19:02 시험 영상은 배경 재사용 고침 전 것이라 한·일·영 시험 영상을 다시 만듦(무료, 22:28~22:48).
- 2026-11-17 영어 영상의 옛 책 한자 원문이 □□□ 로 나옴(Segoe 에 한자 없음) → `video_maker.cjk_safe()`: 영어 글꼴로 한자·가나·한글이 든 줄은 그 줄만 한·일 글꼴(TextLayer.text·textlength·wrap). 백업 `backups\video_maker_20261117_cjkfont.py`.

## 시니어 밀린 회차 노예1 병행 제작 (2026-11-17)
- 노예2 타워 '시니어 시간' 대기 때문에 미국 밀린 회차(약 21편)가 하루 3편 정도만 처리됨 → 노예1(i7·32GB)에서 병행. 노예1 = 오래된 회차부터, 노예2 = 최신부터, 맡은 회차 표시(노예2 `ControlTower\state\n1_claims`)로 겹치지 않게.
- 노예2: `ControlTower\tools\n1_queue.py`(10분마다, 목록 `state\n1_remake_queue.json`, 노예1 장부·영상 DB 합치기), `us_remake.py` 가 노예1 몫 건너뜀.
- 노예1: `D:\SNB_REMAKE\tools\n1_remake.py`(예약 작업 SNB_N1_Remake 10분마다, `D:\SNB_REMAKE\ENABLED` 있을 때만 자동). 펙셀스 끔·픽사베이만(사용자). 시험 `--nosend` → 확인 → `--send <key>`.
- 사용자 결정(11-17): 11월 OpenAI 20달러 한도를 넘어도 밀린 회차는 **그냥 만든다**(엔진 한도 40달러 그대로).
- 2026-11-18 시험 통과 → **노예1 자동 켬**(`D:\SNB_REMAKE\ENABLED`). 시험편 일본 10/31 오후: 28분 36초·1080p30·DJ 포함, 노예2 업로드 대기열로 보냄.
  - 노예1 홈 = `C:\Users\miwoo`(일부는 `D:\SNB_REMAKE\home` 로 이어짐), `C:\Users\user` 폴더는 만들 수 없음(관리자 아님) → `tools\n2paths.py`: 받는 글자 파일은 노예2 경로→노예1 경로, 보내는 파일(`put`)은 노예1 경로·`D:\SNB_REMAKE\home` → `C:\Users\user`. 처음 복사본 3,156개 파일 경로 바꿈.
  - 같이 쓰는 기록(지역별): DJ 노래 순서 `DJ_SELECTION_STATE`·DJ 영상 조각 `DJ_AKI_CLIP_HISTORY`·`WORD_MEDIA_HISTORY`·broll_history·COSTS·MEDIA_PROVIDER_STATS·EDITOR_MEMORY·BROLL_KEYWORD_QUEUE (일본 = AssetVault·AppData\Local\SeniorNews, 미국 = WEST\V28_VAULT·V28_WEST_STATE). 회차마다 받아 가고, 만든 뒤 바뀐 부분만 노예2 `n1_queue.merge_jobs`(3방향 합치기)로 얹음.
  - Groq 열쇠: 노예2는 Chatbox 설정에서 읽음 → 노예1은 사용자 환경 변수 GROQ_API_KEY.
  - 펙셀스 끄기: `.venv\Lib\site-packages\sitecustomize.py` 가 urllib·requests·curl(엔진의 curl 대체 요청, 주소를 표준 입력으로 넘김)까지 막음 → 엔진이 펙셀스를 끄고 픽사베이로. (시험 첫 회는 curl 길로 새서 펙셀스가 불렸음, 고침.)
  - DJ에서 멈추면 다음 번엔 뉴스는 두고 `--project` 로 DJ만 다시.
- 2026-11-19 사용자 "미국 왜 느려, 일본 남은 2개는 왜 대기열에도 안 들어가": 노예1 이 11/18 17:13 부터 꺼져 있었음.
  - 원인 ① 엔진 `SeniorNewsGroqQuotaFailover.py` 가 OpenAI 대체 호출 하루 한도를 코드에서 **150 으로 깎음**(11/09 사용자 300 결정이 안 먹힘) → 두 PC 합쳐 183회에서 `OPENAI_FALLBACK_DAILY_CALL_LIMIT`. 고침: min(150)→min(300), 일본·미국 엔진 두 곳(노예1 은 코드 동기화), 백업 `SeniorNewsGroqQuotaFailover_backup_20261119_cap300.py`.
  - 원인 ② 노예1 `n1_remake.py` 가 한도 실패도 실패로 세서 3번 연속에 스스로 꺼짐(ENABLED 지움), 알림 없음, 다음 날도 꺼진 채. 일본 밀린 회차는 노예1 만 맡아 아무도 안 만듦. 고침(백업 `n1_remake_backup_20261119_quota.py`): 한도·예산 실패(`is_quota_fail`, 이번 실행 마지막 오류 줄)는 실패 수·연속 실패에 안 세고 그날은 쉬고 내일 다시(`quota_wait`). 실행마다 노예2 `ControlTower\logs\n1_remake_status.log` 에 상태(EXIT=0 정상 / 9 자동 꺼짐 / 8 이틀 연속 한도 / 1 오류).
  - 원인 ③ 타워 감시가 노예1 을 전혀 안 봄(노예1 기록은 노예1 안에만). 고침: 노예2 `config\watch.json` 감시 `n1_remake`(log_fresh, 4시간 넘게 소식 없거나 EXIT≠0 이면 장애·텔레그램), 백업 `watch.json.before_20261119_n1`.
  - 노예1 다시 켬(ENABLED), 한도 때문 실패 기록(미국 11/06 오후·일본 11/07 오전) 지움, 백업 `n1_state.json.before_20261119_quota`.
- 2026-11-20 사용자 "지난 회차 왜 이렇게 느려": 남은 6편 중 3편이 끝나지 않는 문제 + 노예1 11/19 13:19 부터 또 꺼짐.
  - 미국 10/31 오후: 11/16 원고를 새로 만들었는데 제작 넘김 칸(`SeniorNews\BROADCAST_STATION\LOCAL_BRIEF\PRODUCER_INBOX\WEST\20261031\AFTERNOON`)에 11/01 옛 원고가 남음(덮어쓰기 금지 안전장치) → `LOCAL_PRODUCER_INBOX_SHA_OR_EDITION_MISMATCH` 로 매번 멈춤. 고침: 옛 원고를 노예2 `ControlTower\backups\20261120_1100_stale_inbox\` 로 옮김 → WEST 접수 검사 READY 확인. 노예1 은 `D:\SNB_REMAKE\stale_inbox\` 로.
  - 일본 11/07 오전·오후(옛 형식 원고 '画面表示：…' 같은 줄): 11/19 13:50 온콜이 `SeniorNewsBriefFlexible.py`(일·미)를 고쳤지만 노예1 이 꺼져 있어 새 코드를 못 받음(코드 동기화는 제작 시작 때만).
  - 노예1 꺼짐: 온콜 규칙상 노예1 은 건드리지 않아 아무도 다시 안 켬. 고침(`n1_remake.py`, 백업 `n1_remake_backup_20261120_skip.py`): ① 회차마다 노예2 PRODUCER_INBOX 를 그대로 따라 함(`sync_inbox`, 노예2 에 없으면 노예1 옛 사본 치움, 정션 같은 폴더는 한 번만) ② 연속 실패는 '다른 회차가 같은 오류'일 때만 셈 → 한 회차 문제로는 안 꺼지고 그 회차만 건너뜀, 2번 실패한 회차는 12시간 뒤 다시(고친 코드로) ③ 건너뛴 회차가 있으면 상태 EXIT=7 → 타워 감시가 장애로 알림.
  - 2026-11-20 16:30 확인: 미국 11/07 오전·10/31 오후 완성·업로드(미국 밀린 회차 0). **일본 11/07 오전 13:29 다시 멈춤** — 자막 시간 맞춤 숫자 불일치(기사 2·6). 원인: 옛 형식 원고는 읽는 문장 안에 출처 괄호 「（ハフポスト日本版 2026/11/07）」가 있어 음성이 날짜를 읽고 받아쓰기가 '2026 1178' 이 됨. 사용자 "근본수리" → 노예2 `SeniorNewsGmailReady.py` `_topic`(세 리더 공통, 일본·미국 둘 다)에 `_spoken_clean`: 날짜가 든 짧은 괄호만 읽는 글에서 뺌(원문은 source_original_spoken_all 에 그대로). 「1）」 목록 번호는 그대로(11/08 은 통과했음). 시험: 저장된 일본 원고 1,793 문단 중 11/07 오전 6문단만 바뀜. 백업 `ControlTower\backups\20261120_spoken_cite\`. 노예1 은 다음 재시도(12시간 뒤) 때 코드 동기화로 받아 새로 만듦.
  - 노예2 n1_queue 의 '노예1 실패 회차 24시간 빼기'(11/19 온콜 추가)에 걸린 3편은 claim 을 retry 로 바꿔 바로 목록에 넣음(백업 같은 폴더 n1_claims). 노예1 다시 켬 → 10:43 미국 11/07 오전 시작, 이어서 미국 10/31 오후·일본 11/07 오전·오후. 미국 11/07 오후는 노예2 가 완성.

## 할머니 한국어 음성 숫자 읽기 (2026-11-17 사용자 "레몬 슬라이스 이장, 이작은술 — 엔진 고쳐야지")
- 원인: 로컬 음성(Supertonic)은 숫자를 한자어로만 읽음 → "2장"을 '이 장'.
- 노예2 `GrandmaWisdom\ko_numbers.py` `speak_ko()`: 세는 말(개·장·잔·큰술·작은술·송이·줄기·조각·번·시간·살…) 앞 숫자 → 고유어(두 장, 한 작은술), 1~2잔 → 한두 잔, 5~6송이 → 대여섯 송이, 1.5큰술 → 한 큰술 반, 1/3작은술 → 3분의 1 작은술, g·ml·L·℃ → 그램·밀리리터·리터·도. 개월·20대·2단계·2인분·연도 등 한자어로 세는 말은 그대로.
- `video_maker.py` 의 `tts()`·`tts_local_batch()` 에서 한국어일 때만 적용 → 음성만 바뀌고 자막·원고는 그대로. 백업 `backups\video_maker_20261117_konumbers.py`.
- 확인: 지금까지 원고 868줄(186가지)을 바꿔 보고 잘못 바뀐 것 0, 실제 음성으로 만들어 받아쓰기로 '한 작은술·한두 잔·대여섯 송이' 확인.
- 과거뉴스 한국은 이미 `tm_documentary\speakable.py` 에 같은 처리가 있음.

## Gemini 비용 줄이기 (2026-11-18 사용자 "2주에 8만원 너무 많다")
- 구글 청구서(11/1~17 ₩207,052): 출력(생각 포함) ₩93K · 구글 검색 ₩84K(11/7~11 몰림, 지금 하루 ₩450) · 입력 ₩30K. 요즘 하루 ₩1.5~1.8만.
- 프로그램별(장부 `ControlTower\logs\ai_ledger`, 노예2·jeff): 시니어 영상 소재 판정(Groq 한도 차면 Gemini) 하루 ~₩5천, 과거뉴스 원고(ai_editor) ~₩4천, 시니어 원고·블로그 ~₩2~3천.
- **1번 적용(사용자 "바로")**: `BrollSceneSearch._gemini_fit` → gemini-3.1-flash-lite·생각 끔(안 되면 3.8 Flash 생각 끔) + 판정 저장 `LOCALAPPDATA\SeniorNews\VISION_FIT_CACHE.json`(같은 영상·같은 장면이면 다시 안 부름). 실제 영상 20번 비교: 지금 18/20 ₩3.5 → Lite 18/20 ₩0.5. 일본·미국 엔진 같은 파일, 노예1은 코드 동기화로 받음. 백업 `BrollSceneSearch_backup_20261118_cost.py`. `ai_ledger.py` PRICE 에 lite 가격.
- 2번 확인(적용 전): 과거뉴스 ai_editor 생각 1024 제한 시험 4편 — 통과 4/4(지금 3/4), 1번 ₩38 → ₩19. 호출의 약 2/3가 지난 회차(11/02~06 등) 다시 쓰기, 한국 원고 약 40%가 '자료에 없는 숫자'로 다시 씀.
- 지난 회차 다시 쓰기 = 계획된 밀린 과거뉴스 첫 제작(11/10 사용자 결정, 10/30분부터) — 한국·일본 11/18까지 다 올라감, 미국 11/01 한 편만 남음 → 저절로 줄어듦.
- 장부는 11/11부터 검색 수(webSearchQueries)를 세어 1번 $0.014로 넣고 있었음(폭주는 그 전).
- 2026-11-18 사용자 승인: Google Cloud 결제 계정에 예산 알림 「Gemini monthly 200000 KRW alert」(월 ₩200,000, 실제 지출 50·90·100%에서 결제 관리자 메일, 제작은 안 멈춤). 11월은 이미 ₩207K라 이달 알림은 바로 옴.
- 3번 확인: 검색 폭주 = 과거뉴스 옛 `price_compare`(이야기마다 구글 검색) — 11/10 공공 물가표 방식으로 바뀌어 지금은 검색 안 함(함수만 남음). 장부는 검색 요금을 안 셈.
- 2026-11-18 사용자 승인: 과거뉴스 ai_editor 숫자 검사 고침 — 한국어 퇴짜 130번 중 절반은 AI가 지어낸 게 아니라 검사기가 옛 신문 표기("2백16억"·"1억9천1백만"·"6천여만")를 잘못 읽은 탓. `numbers()` 앞에 `_expand_mixed` 추가(같은 크기 단위가 다시 나오면 다른 수로 나눔: "4백7억 3백69억"). jeff·노예1 같은 파일(백업 `ai_editor_backup_20261118_mixednum.py`). 고친 검사기가 전에 놓친 실제 문제 7건 발견: 11/01 한국 현대 세금 "4백47억"(자료는 4백7억, 틀린 숫자 방송됨), 자료에 없는 "1천13km·2천5백 리"(11/14)·"5백 년"(11/15), 반올림 3건("1만 1천"←1만1천6백47 등). 사용자 결정: 11/01 영상은 다시 만들지 않음, 어림은 허용 → `grounding()` 끝 `_rounded`(자료 숫자를 유효숫자 1~3자리로 내림·반올림한 값 허용, 연도 1800~2100은 어림 안 함; 틀린 합계 447억·지어낸 숫자는 계속 걸림). 백업 `ai_editor_backup_20261118_round.py`.


## 컨트롤 타워 한도 경고 (2026-11-18 사용자 "모바일 메시지가 현 상황을 반영 안 한다")
- 원인: 텔레그램 'PEXELS 오늘 사용 481/600 (80%)'은 Pexels 계정 한도(월 2만·시간당 200)가 아니라 시니어 엔진 자체 하루 상한. 엔진은 11/14 Pexels 900·Pixabay 2000으로 올렸는데 노예2 `tower.py`·`config\limits.json` 은 옛 600 그대로. OpenAI 경고도 타워 결제표 예산 $10(엔진 실제 한도 $40).
- 고침(노예2 `tower.py`, 백업 `tower_backup_20261118_caps.py`): `engine_media_caps()` 가 엔진 `SeniorNews.py MEDIA_FREE_DAILY_CAP` 을 읽어 경고·화면에 씀(엔진만 바꾸면 타워도 따라감), `engine_openai_budget()` = 엔진 settings `api_month_limit_usd`. 경고 문구에 "엔진 자체 하루 상한, 계정 한도 아님" 표시. 13:10 타워 재시작.

## 시니어 자막 시간 맞춤 숫자 표기 (2026-11-18 사용자 "고쳐")
- 멈춘 회차: 미국 11/17 오후 기사 2(원고 "twenty-five thousand dollars", 인식 "$25,000" 등 + W-4V를 'Dambivi IV'로), 일본 11/07 오전(옛 형식 원고의 출처 날짜 "2026/11/05" vs 인식 2026年11月5日).
- 고침: `NewsSpeechAlignment.py` 두 곳(일본 `Downloads\SeniorNews_V28_INTEGRATED`, 미국 `C:\Users\user\SeniorNews\REGIONS\WEST\V28_WEST`) `_respell_heard` — 인식된 단어를 원고 표기로 바꿔 맞춤(원고에 바로 그 표기가 다음에 올 때만): 영어 숫자 말(쪼개진 "$25"+",000"도 합침, percent·dollars·hundred 꼴), "85"+percent, "ssa"+"gov"→dot gov, W→'Dambivi' 류, 로마 숫자 IV→4, 한 글자 빠진 약자(S B→SNB), 일본 년월일→빗금 날짜. 시간은 인식 그대로, 결과 words 는 원래 인식값, adjustments 에 기록.
- 시험: 저장된 정렬 68건 회귀 — 망가진 것 0, 새로 통과 7(미국 11/17 오후 기사 2·4·6, 일본 11/07 오전 기사 1 등). 숫자를 바꾼 원고(twenty-six·sixty percent·eighteen hundred·86 percent)는 계속 멈춤. 백업 `ControlTower\backups\20261118_1700_respell\`.
- 일본 11/07 오전 기사 4·5·6 은 옛 형식 원고(**메인타이틀**·출처 이름) 문제라 이어 만들기로는 안 풀림 → 새로 만들기 권장(사용자 결정 대기).
- 왜 안 잡혔나: 미국 11/17 오후는 12:45 장애 → 13:40 온콜이 W-4V 녹음 재확인(WestVoice)만 고치고 '숫자 검사 정상'으로 봄(숫자 말 표기 원인 놓침), 다시 만들기는 시니어 시간 대기열에서 대기. 일본 11/07 은 11/09·11/10 장애 1번씩 → 고치지 못한 채 닫힘, 타워 감시는 STATUS 가 바뀔 때만 알려 이후 9일 조용(노예1 대기열엔 11/17 들어감).
- 2026-11-18 사용자 "진행해": ① 일본 11/07 오전·오후 → 새로 만들기(STATUS.json project 비움, 옛 폴더는 old_project_kept, 백업 `backups\20261118_1700_respell\STATUS_JP_*`) → us_remake/노예1 대기열이 NEW 로 만듦. ② 노예2 `tower.py sn_runs_local`: 6시간 넘게 멈춘 최근 21일 회차를 "아직 멈춤 N일째 (노예1 대기열 있음/없음)"로 하루 한 번 다시 장애 기록(백업 tower.py.before_stale). ③ `ONCALL_PROCEDURE.md`: 못 고친 멈춘 회차는 cannot_fix 대신 need_approval(텔레그램 버튼)로, 같은 회차가 다시 오면 전 기록 보고 실패한 수리 반복 금지. 타워 재시작은 미국 11/17 오후 이어 만들기(16:48 시작) 끝난 뒤(19:00 예약).

## 컨트롤 판넬 과거뉴스 (2026-11-18 사용자 "과거뉴스도 멈춘 거 아니야? 판넬에 그렇게 나온다")
- 판넬이 옛 12단계 진행표(`_schedule/state.json`, 11/05 이후 안 씀)와 멈춘 옛 작업(tm_daily·tm_stock "정지 중")을 보여 주고 있었음 → 실제 제작(jeff 한국·일본, 노예1 미국 tm_backfill)은 안 보였음.
- 실제 문제: 미국 11/22·23·24 건너뜀(11/17 19:2x, 노예1 에 Cloudflare 열쇠 없음 + 사진 검사 15/15 실패), 미국 11/21 검사 보류(이야기 3 영상 조각 보류, clip_held [3]). 감시도 옛 진행표만 봐서 못 잡음.
- 고침: ① 노예1 `tm_backfill_state.json` 에서 11/22~24 SKIPPED 지움(백업 `.before_retry_20261118`) → 18:24 11/22 다시 제작 시작. ② jeff 의 Cloudflare 열쇠(HistoricalNews/CloudflareWorkersAI)를 임시 파일로 노예2 경유 노예1 에 넣고 파일 지움(값은 보지 않음). ③ 노예2 `station_status._hn`: tm_producing_<PC>.json 기준 방송일×국가 결과(완성·제작 중·검사 보류·건너뜀·아직 없음)·PC 상태·한/일/미 비축일, `console_ui` 문구. ④ `tower.py` tm_progress 감시: 앞 7일 검사 보류·건너뜀, 3일 안 방송인데 영상 없음, 40분 넘게 연락 없는 PC 알림(타워 재시작 후 적용, 19:00 예약). 백업 `ControlTower\backups\20261118_1830_hnpanel\`.
- 남은 것: 미국 11/21 검사 보류 처리 결정.
- 2026-11-18 19:40 남은 것 처리: 노예2 타워 재시작(19:40, tm_progress 새 감시 적용). jeff 판넬은 노예2 자료(station_status_n2)를 jeff `console_ui.py` 로 그림 → jeff console_ui 도 같은 문구로 고침(비축 한·일·미, 제작 PC 상태, 백업 `backups\20261118_1830_hnpanel\console_ui.py.jeff`), 화면 확인.
- 미국 11/21 검사 보류 원인 = 11/17 'GPT 사진 판정 하루 상한 4000원' 도달로 이야기 3 사진 1장을 못 봄(사진 문제 아님) → 이야기 3만 다시 검사 PASS, 원래 결과에 합침(백업 CLIP_QC.json.before_recheck_20261118), 상태 지워 다시 보냄 대기.
- 근본 고침(jeff·노예1 `tm_backfill.py`, 백업 `tm_backfill_backup_20261118_caphold.py`): AI 하루 상한으로만 HELD 된 날짜는 다음 날 `release_cap_holds` 가 풀고 `qc()` 가 그 이야기만 `clip_qc --only` 다시 검사해 합침(그날 상한은 우회 안 함). 진짜 사진 문제 보류(한국 11/13 등)는 그대로.
- 2026-11-18 20:00 사용자 "판넬에 과거뉴스 미국 11/01 검사 보류가 붉게": 원인 = 자막 검사 lead_punct — 이야기 2 자막이 "' Kay had spotted…" 로 시작. 나레이션 문장 나누기(`tm_documentary\narrate_v2.sentences`)가 영어 홑따옴표(')를 닫는 따옴표로 안 봐서 "…Mr. November!' Kay" 를 따옴표 앞에서 자름. 고침: 닫는 따옴표 묶음에 `'` 추가(jeff·노예1, 백업 `narrate_v2_backup_20261118_quote.py`, 한·일 문장 나누기 그대로 확인). 11/01 미국: 02_narration.json 문장 13 앞 따옴표를 문장 12 끝으로(백업 .before_quotefix), 이야기 2 영상·회차 묶음 옆으로 → tm_backfill 상태 RETRY(노예1이 그 이야기만 다시 만들고 검사).
- 2026-11-18 사용자 "그런 게 있는데 왜 자동복구에 안 걸리냐": ① 타워 과거뉴스 감시는 옛 진행표만 봤고(오늘 고침), 고친 감시도 앞 7일만 봐서 밀린 지난 회차(미국 11/01, 11/17부터 보류)는 여전히 못 봤음 → `tower.py` tm_progress 에 '지난 회차 검사 보류·건너뜀인데 유튜브에 안 올라간 것'(N일 지남, 하루 한 번) 추가, 19:55 재시작. ② 온콜 절차에 과거뉴스 보류 처리법이 없었음 → `ONCALL_PROCEDURE.md` 'Past news (TM) held / skipped editions' 절(원인 찾는 곳, 그 이야기만 고쳐 RETRY, 손 업로드 금지). ③ tm_backfill 은 돌 때 상태 파일을 메모리에 들고 있다가 덮어씀 → 11/21 풀어 준 것이 19:49 덮여 다시 HELD_QC. 도는 중엔 상태 파일을 고치지 말라는 줄 추가, 11/21 은 노예1 에서 지금 실행이 끝나면 자동으로 풀리게 걸어 둠(release1121.ps1, 끝나면 스스로 지워짐).
- 남은 차이: 노예1 tm_backfill 은 jeff 것보다 옛 판(release_caption_holds·release_crash_skips 없음).
- 2026-11-19 사용자 "과거뉴스 문제없으면 승인해서 올려": 승인 대기 16편(한국·일본 11/20~24, 미국 11/20~22·24~26; 미국 11/23 은 아직 제작 중) 확인 → 영상·제목·설명은 정상. **썸네일 4개가 사건과 맞지 않는 사진**이라 사진 빼고(영상 장면 흐린 바탕) 다시 만듦: 일본 11/20 이치로 MVP 에 다른 사람(Norm·Constance Rice, 1990), 한국 11/21 간첩 사건에 농업 전시장(1994), 미국 11/24 쿠퍼에 서류가방 든 행인(1969), 한국 11/20 통금 해제에 1979 군중. 한국 11/21 제목이 '…명예교수, 36년간'에서 잘림 → '1997년 서울대 명예교수 36년 고정간첩 적발'·썸네일 '36년 숨은 간첩?'. 백업 노예2 `ControlTower\backups\20261119_tm_approve\`. 16편 UPLOAD_APPROVED → 업로드 실행(로그 `YouTubePublisher\logs\upload_manual_20261119_tm.txt`). 노래 모음 채널 다시 로그인 창 노예2 화면에 띄움(`--login snb_music_jp`).
  - 원인(엔진, 고치기 전 사용자 확인 필요): jeff·노예1 `tm_documentary\thumb_assets.py` 가 '사건 해 ±3년'만 보고 사진이 주인공·사건을 보여 주는지 확인 안 함(same_year false 인데 shows 에 주인공 이름 없음). 제안: same_year 가 아니면 shows 에 1번 기사 주인공·주제 이름이 있어야만 고르고, 없으면 사진 없음.
  - 2026-11-19 고침(사용자 승인): `thumb_assets.pick_photo` 에 `shows_subject` — 사진 설명(shows, 괄호 안 빼고)에 그 사진 키의 이름이 있어야 하고, 주제·물건 사진은 키·원고에 없는 다른 사람 이름이 설명에 있으면 안 고름, 설명이 비면 안 고름(±3년은 그대로). 11월 1번 기사 전부 비교: 14개 바뀜, 모두 나아짐(이치로·서울대 농업 전시장·군중 → 사진 없음, 노태우·컬럼비아 등 → 맞는 사진), 라면 사진은 그대로. jeff·노예1 같은 파일(해시 B1111CBA…), 백업 `thumb_assets_backup_20261119_shows.py`. 남은 한계: 사진 설명 자체가 틀리면(쿠퍼 서류가방 사람) 글자 규칙으로는 못 잡음.
  - 노래 모음 채널(snb_music_jp) 다시 로그인 완료(11-19, 토큰 새로 저장).

## GEO·AEO (AI 검색·답변 엔진) (2026-11-19 사용자 "사이트 전체에 geo, aeo 기능 다 넣어줘")
- 원칙: 지어낸 질문·답 없음 — 기사에 이미 있는 사실(날짜·분량·출처)과 원고의 질문형 소제목(?·？로 끝남)만 씀. AI 비용 없음(코드만).
- `robots.txt`: AI 검색·답변 크롤러 이름으로 허용(GPTBot·OAI-SearchBot·ChatGPT-User·ClaudeBot·Claude-SearchBot·PerplexityBot·Google-Extended·Applebot·Bingbot·Yeti(네이버) 등, build.py `AI_BOTS`).
- `llms.txt`(llmstxt.org): 도메인 맨 위 = 브랜드 소개 + 언어판마다 코너·최신 15개, `/<나라>/llms.txt` = 그 언어판 최신 50개(제목·주소·요약), 예시·검수 대기 제외(`write_llms`). 모든 쪽 `<link rel="alternate" type="text/plain">`.
- 모든 쪽: Organization(과거뉴스·시니어 = NewsMediaOrganization)·WebSite 구조화 데이터 — 로고·sameAs(유튜브·페이스북·인스타·X·밴드, sites.json `band` 추가: tm/kr·gw/kr)·publishingPrinciples(about). robots 메타 `max-snippet:-1, max-image-preview:large`(AI 답변·미리보기에 길게 인용 허용). 첫 화면·목록 = ItemList, 소개 쪽 = AboutPage.
- 기사: NewsArticle/Article 에 절대 주소 사진·author/publisher(@id)·`citation`(본문 출처 링크)·`speakable`(제목+한눈에 보기, 레시피 제외)·과거뉴스는 `about` Event(그 사건 날짜 startDate). 소제목에 주소(id, markdown toc slugify_unicode) → AI가 #부분 인용.
- 화면: 제목 아래 **한눈에 보기** 상자(`answer-box`) — 과거뉴스는 "1984년 11월 19일에는 무슨 일이 있었나요?" + 요약 + 날짜·N년 전·출처 N곳, 레시피는 몇 인분·재료 N가지·N단계, 시니어는 요약·출처 수. 원고의 질문형 소제목이 있으면 본문 아래 **질문으로 정리**(`qa-box`). 둘 다 FAQPage 구조화 데이터. 9개 언어 `GEO_LABELS`. 가는 선만(색 상자 없음).
- 확인: 세 브랜드 1,207쪽 구조화 데이터 오류 0, 화면(데스크톱·휴대폰) 확인.
- 못 확인한 것: Cloudflare 'AI 봇 차단' 설정 — 지금 열쇠에 봇 관리 읽기 권한 없음(403). 가짜 GPTBot 이름으로 열면 200 이지만 진짜 봇은 서명으로 막을 수 있어 대시보드 확인 필요.

## Claude 사용량 줄이기 (2026-11-19 사용자 "거의 한 게 없는데 한도가 많이 줄었다 → 진행해")
- 원인: Opus 예약 작업 하루 70번 넘게(감시·기사 검토·장애 확인 각 매시간) + 노예2 긴급 처리(밤사이 6번) + 긴 대화.
- 바꿈: ① 방송국 감시 1시간 → **3시간마다(:10)**, 처음에 4가지만 보고(열린 장애·tower.log·노예1 상태·tm_backfill.log) 정상이면 바로 끝. ② 기사 검토 매시간 → **04·05·07·08·14·15·21·22시 :25**(회차 들어오는 시각 = 일본 07·14시, 미국 21·04시, 늦게 오면 다음 시간). ③ 장애 확인 1시간 → **2시간마다(:45)**(긴급은 노예2 긴급 처리가 바로 함).
- 모델을 Sonnet 으로 바꾸기: 기사 검토·장애 확인은 PC 폴더가 걸린 예약 작업이라 여기서 못 바꿈(앱에서 그 작업 설정으로 바꿔야 함) → 그대로 Opus.

## 시니어 유튜브 제목 잘림 (2026-11-20 사용자 "진행해줘")
- 일본 시니어 11/08 오후가 승인 대기 중이었는데 제목이 「…激安に気ほか」로 끊겨 있었음. 원인: `autometa.snb_meta` 제목은 AI 없이 1번 기사 제목을 글자 수로 자름(일본 30폭 = 15글자, 미국 40자) → 일본은 46편 중 45편, 미국은 67편 중 9편이 단어·문장 중간에서 잘림.
- 고침(노예2 `autometa.py`, 백업 `autometa_backup_20261120_title.py`): 새 `_fit(h, lang, 폭)` = 끊는 자리('…'·'、'·'!?' 등) 먼저, 없을 때만 글자 수(`_clean_fallback` 도 이걸 씀). 제목 폭 일본 60(30글자)·미국 70자. 일·미 모두 적용.
- 11/08 오후는 제목을 「更新時の写真代が激安に 気をつけたい手続きの落とし穴ほか｜シニア放送局」로 고쳐 승인·업로드(bQVV2Whiu-U, 예약 시각이 지나 바로 공개).

## 과거뉴스 jeff→노예1, jeff = 판넬 전용 (2026-11-20 사용자 "노예2 램 추가 전까지 노예1, 제프는 오프라인이어도 문제 없게")
- PC 역할: **노예2** = 방송국 본부(타워·업로드·사이트·SNS) + 시니어 일·미 + 할머니 / **노예1** = 과거뉴스 한·일·미 전부 + 시니어 밀린 회차 + 시네포지 / **jeff** = 컨트롤 판넬만(꺼져도 됨). 노예2 램을 늘리면 과거뉴스를 노예2로 옮길지 다시 정함.
- 근거(실측): 노예2 시니어 1회차 2시간~2시간 20분(막히면 4~14시간), jeff 과거뉴스 1편 2~3시간, 노예1 1시간 45분~2시간·시니어 1시간 → 노예2 한 대는 하루 17~19시간이라 여유 없음.
- 코드: 노예1 의 과거뉴스 엔진이 jeff 보다 옛 판이었음(미국도 옛 코드로 제작 중) → jeff 판으로 맞춤: hn1970\shot_pool·shot_pool_kr·shot_pool_us, tm_documentary\speakable·pron\JP·KR, tools\tm_v2_produce·tm_v2_select_wiki, ControlTower\tools\tm_backfill + tm_finish_skipped·tm_inv·tm_redo_day·tm_sync7·tm_sync_from_n2·tm_us_bundle. 백업 노예1 `ControlTower\backups\20261120_tm_move_code\`.
- 상태: jeff 한·일 기록(10/30~11/27 모두 SENT, 58개)을 노예1 `tm_backfill_state.json` 에 합침(다시 만들지 않게), 노예1 `HistoricalNews_1970\state\TM_COUNTRIES` = `KR,JP,US`. 열쇠는 추가로 필요 없음(코드가 쓰는 Cloudflare·OpenAI·이미지 중계·Gemini 이미 있음). 자료(사진 캐시 등)는 받을 때 다시 만들어지는 캐시라 안 옮김.
- jeff: Windows 작업 'TM Backfill Watch' 끔. jeff 타워는 판넬 모드라 꺼져도 노예2 영향 없음.
- jeff 의존 끊기: 노예2 `state\tm_producing_jeff.json` 은퇴(백업 `ControlTower\backups\20261120_jeff_retire\`, '연락 없음' 알림 방지), 판넬 문구 `station_status.py` → '노예1(한국·일본·미국)'. 3시간 감시 예약 작업·할머니 옛 책 예약의 jeff 경로(ONCALL_LOG·tm_backfill.log) → 노예2·노예1.
- 첫 시험: 11/20 14:2x 노예1 에서 11/28 한·일(·미) 제작 시작(STOCK_DAYS 8 로 1회). 결과 확인 19:10 예약.
- 첫 시험 결과(19:10 확인): 11/28 한·일·미 모두 실패(SKIPPED) — 엔진 문제 아님. ① 한·미 렌더 실패 = Claude 가 손으로 띄운 실행 창에 ffmpeg 경로(사용자 PATH)가 없었음(예약 작업 'TM Backfill Watch' 로 돌면 있음) → **노예1 수동 실행은 `schtasks /Run /TN "TM Backfill Watch"` 로**. ② 일본 선정 = 일본 위키 일시 HTTP 오류(시도마다 222→6건으로 줄어듦, 캐시가 채워지며 풀림). ③ 큰 문제: 18:15 상태 파일에 BOM 이 붙어(11/18 PowerShell 로 건 release1121.ps1 로 추정) tm_backfill `load()` 가 읽기 실패 → 기록 전체를 잃고 이미 올라간 11/20 한국편부터 다시 만들기 시작 → 19:13 멈춤, 상태 파일 BOM 제거(백업 `.before_bomfix_20261120`, SENT 87 그대로), `load()` 를 utf-8-sig 로(백업 `tm_backfill_backup_20261120_bom.py`). 11/28 은 RETRY 로 Watch 가 다시 만듦. 임시 파일(노예1·jeff·노예2) 삭제.
- **첫 실제 제작 성공(11/21 확인)**: 밤사이 Watch 가 11/28 한(00:04~00:37)·일(~01:54)·미(~02:40) 모두 SENT, 검사 통과(실제 사진 101·148·125장, AI 삽화 0), 노예2 outbox tm_kr·tm_jp·tm_en 2026-11-28_AM 과 영상(tm_from_jeff, 221·226·209MB) 도착 확인. 노예1 한 대로 하루 3편 약 2시간 40분 → jeff 는 계속 꺼 둠.

## SNS 자동 게시(원본)와 GPT 마케팅 (2026-11-20)
- **원본 자동 게시(이미 운영 중, 11/13~)**: 노예2 타워 작업 `upload_pump`(5분마다) → `ControlTower\tools\sns_post.py` — 유튜브 공개 시각이 지난 회차를 페이스북(59초 세로 클립+링크)·인스타(릴스)·X(영상)에 올림, 기록 `outbox\<채널>\<회차>\sns_posted.json`·`logs\sns_post.log`. 페이스북·인스타 8개 페이지(시니어 일·미, 과거뉴스 한·일·미, 할머니 한·일·미), 열쇠 노예2 자격 증명.
- **X**: 계정 @snb_newsbase 하나(시니어 일·미, 과거뉴스 한·일·미 / 할머니는 X 없음), 열쇠 `SeniorNewsAutomation/X_API_KEY·X_API_SECRET·X_ACCESS_TOKEN·X_ACCESS_SECRET`(11/13 저장, 종량제), 오늘·어제 회차만, **하루 8개 한도**(원본 보통 7개). ※ 이 기록이 빠져 있어 11/20 Claude가 "X 미연결"이라고 잘못 말함.
- 한도: 페이스북·인스타 채널마다 하루 3(지난 회차용, 오늘·어제 회차는 넘어도 올림), X 하루 8. **사용자 결정(11/20): 비용 때문에 한도는 늘리지 않음 → GPT 마케팅(웹사이트 유도 글)은 한도에서 원본 몫을 뺀 나머지만**(보통 X 1개, 시니어 페이지 1개, 과거뉴스·할머니 페이지 2개). 원본은 절대 막지 않음.
- GPT(노예1 웹에서 실행)는 마케팅 담당, 직접 게시(사용자 선택). 주고받는 곳: 구글 드라이브 문서(사용자 선택) — 노예2 Google Drive 데스크톱 설치·로그인 필요(아직).
- 11/20 GPT 질문서(노예1 `Desktop\CLAUDE_SOCIAL_AUDIT_REQUEST.txt`)에 읽기 전용 감사 답 → 노예1 `Documents\WebsiteMarketingCoordination\CLAUDE_SOCIAL_AUDIT_REPLY.json`(계정 17개, 최근 24시간 게시 43건, 다음 26시간 예정 30건, 페이스북 예약 게시 0, 429·스팸 0). 그래프와 장부 차이: 4개 페이지에서 페이스북 글 1개씩 장부보다 많음(사람이 올렸거나 시간 경계, 미확인). 다음 단계 = 노예2 읽기 전용 스냅숏 도구(`social_snapshot.py`, 30분마다, GPT 스키마 BROADCAST_SOCIAL_COORDINATION.json) — 사용자 승인 대기.

## 애드센스 준비 (2026-11-24)
- 글 양 충분(시니어 일·미 각 300여, 과거뉴스 각 158, 할머니 언어별 약 40). 연락처 메일 = 사용자 결정 **snbheadquater@gmail.com**(사이트 공용 메일, 소개·개인정보 쪽에 표시) → 모든 사이트 `contact_email` 교체. `show_placeholders` false(점선 자리 표시 끔).
- 추천 신청 순서: seniornewsbureau.com 또는 todayspastnews.com 먼저(할머니 6개 언어판은 AI 번역이라 '대량 저품질'로 볼 위험) → 승인 후 다른 도메인 추가.
- 신청은 사용자(계정) → 애드센스 확인 코드·ads.txt·광고 번호는 Claude가 넣음.

## 판넬 집 밖 연결 (2026-11-25 사용자 "판넬 외부에서도 연결" → Tailscale 선택)
- 원래: jeff 판넬(tower.py 콘솔)이 노예2 receiver(`StationMigration\receiver.py`, 0.0.0.0:8765, 토큰)를 집 안 주소 192.168.219.107 로만 가져옴 → 집 밖에선 안 보임.
- 고침(jeff `ControlTower\tower.py`, 백업 `backups\tower_backup_20261125_tailscale.py`): `station_urls`·`station_open` — 집 안 주소 다음에 `config\station_urls.json` {"n2": [추가 주소]} 를 차례로 시도, 된 주소를 기억. station_req·station_stream 이 사용. 시험(집 안 OK, 첫 주소가 죽었을 때 다음 주소로 넘어감 OK) 후 jeff 타워 다시 켬.
- Tailscale 은 이미 있었음(11/15, 계정 miwoon74jp@gmail.com): jeff 100.111.205.72 · 노예2(이름 '2') 100.80.123.118 · 노예1('1') 100.119.18.62 · 갤럭시 탭. 키 만료 2027-05-14(그때 다시 로그인 또는 관리 화면에서 만료 끄기).
- 방화벽(노예2): 8765 규칙은 'Station migration receiver'(jeff 집 안 주소 192.168.219.104 만, 개인 네트워크) 하나. Tailscale 쪽은 Tailscale 이 자체로 열어 줘서 규칙 추가 없이 연결됨 → 만들어 둔 TAILSCALE_FIREWALL.cmd 는 필요 없어 지움.
- 설정 완료: jeff `config\station_urls.json` {"n2": ["http://100.80.123.118:8765"]}. 시험: 집 안 주소를 막은 흉내에서 첫 연결 6.1초(집 안 주소 포기 후 Tailscale), 다음부터 0.1초. 타워는 이 파일을 매번 읽어 다시 켤 필요 없음.
- 노예2 Tailscale 'Run unattended'(ForceDaemon)는 꺼져 있음 — 노예2 가 로그인된 채로 켜져 있으면 문제없음(지금 운영 방식). 재부팅 후 로그인 전에도 붙게 하려면 사용자가 트레이 메뉴에서 켬.

## 날짜로 찾기 — 달력·날짜별 쪽·카드 바둑판 (2026-11-28 사용자 "사이트에 날짜별로 검색할 수 있는 기능, 일렬로 배치하면 보기 힘드니까")
- 세 브랜드 모든 언어판 공통(`list.html` 하나를 함께 씀). build.py `CAL_LABELS`(ko·ja·en·zh-CN·zh-TW·es·fr·de·ru — 요일·달 이름·주 시작일(유럽권 월요일)·버튼 글), `make_calendar()`.
- 자리(사용자 "모바일은 접어두고, 웹사이트는 오른쪽에 달력, 그날 뉴스가 맨 위로"): 넓은 화면(960px 이상, 오른쪽 칸 생김) = 오른쪽 칸 맨 위 달력(`m.calendar(..., mode='side')`), 본문 맨 위는 그날 뉴스 / 좁은 화면 = 본문 맨 위 접힌 '날짜로 찾기' 한 줄(`mode='fold'`, `<details>`), 누르면 펼쳐짐. 둘 중 하나만 보이게 `style.css` 끝 `.cal-side`·`.cal-fold`(container shell 960px).
- 코너 목록(`/<코너>/index.html`, `page-N.html`): 달 달력(방송 있는 날만 색칠·눌림. 칸 아래 편수 숫자는 사용자 "복잡해 보여"로 뺌) + 날짜 입력칸(방송 없는 날을 고르면 가장 가까운 지난 날로). 날짜마다 글은 한 줄 목록(`m.row`) 대신 카드 바둑판(`m.card`, `.cards`) — PC 2~3열, 휴대폰 1~2열.
- 새 날짜별 쪽 `/<코너>/day/YYYY-MM-DD.html`(`templates/day.html`): 그날 방송 카드(오전·오후 둘 다 있는 사이트는 나눠서) + 전날/다음 날 + 옆 칸 달력. **검색 제외(noindex, 사이트맵 제외)** — 목록·기사와 내용이 겹치므로. 예시·검수 대기 글은 날짜별 쪽·달력에서 뺌.
- 과거뉴스 첫 화면 '지난 방송'에도 같은 달력 + 카드(첫 코너 기준). 시니어·할머니 첫 화면은 그대로(코너 목록에서 달력).
- 달 넘기기·날짜 입력은 `site.js` 끝(자바스크립트가 없으면 최근 달 하나만 보이고 날짜 칸 링크는 그대로 동작). 모양은 `style.css` 끝 `.cal*`·`.cards`·`.card*`·`.day-nav`.

## 노예2 꺼짐 (2026-11-30 ~ 12-01)
- 11/30 16:32 노예2 전원(AC)이 끊김(Kernel-Power 105 AC=False) → 배터리로 버티다 17:44 배터리 위험 수준(2%)에서 최대 절전 → 17:44:44 AC 다시 들어왔지만 최대 절전은 저절로 안 깨어남 → 12/01 09:24 사용자가 깨움(약 15.5시간 멈춤). 배터리 용량 77%(설계 43,092 → 33,060).
- 영향: 시니어 JP 11/30 오후·12/01 오전, US 11/30 오전·오후 밀림(09:28~ 따라잡는 중), 할머니 원고 05:13·06:00 못 돎(12/01~03 은 이미 써 있었음), 할머니 6개 언어 확인 12/02분 못 함(아직 outbox 에 없음). 12/01 영어(WJZvB5_gDIo) 7개 언어 반영 확인, 12/01~03 원고 모두 옛 책 2권 들어감(12/03 은 11/30 원고 작업이 씀), 번역 재시도 제한 동작(11/28 비교편 4개 언어 3번 실패 뒤 멈춤, 11/30 번역 비용 정상).
- 제안(사용자 결정 대기): 타워 감시에 '노예2 가 배터리로 돌아감(AC 끊김)' 즉시 텔레그램 알림.
- 12/02 03:40 확인 때 노예2 다시 연결 안 됨: Desktop Commander 12/01 10:3x 이후 끊김, Tailscale 안 됨, 집 안 ping 은 응답하지만 receiver(8765) 닫힘(jeff 에서 확인) → 다시 시작 후 로그인 전 상태 또는 멈춤으로 보임. 할머니 12/02·12/03분 6개 언어 확인 못 함(확인 대기 12시간 지나면 영어만 올라감). 다음 확인 12/03 03:40.

## 할머니 사이트 영상 자리 = 가로 칸 + 양옆 흐림 (2026-12-02 사용자 "1로해")
- 11-18 의 세로(9:16) 자리 → 다른 영상과 같은 **가로 16:9 칸**, 세로 쇼츠 그림·재생 화면은 가운데, 양옆은 같은 그림(oar2, 없으면 hqdefault)을 흐리고 어둡게(`.video-short::before`, macros.html `--short-bg`). 
- 같은 날 사용자 "사이트가 좁게 보이고 영상이 중심이 되어야": 첫 화면 오늘의 레시피 = **영상이 맨 위 칸 가득**, 제목·요약은 그 아래. 쇼츠 칸 넓은 화면 4:3(본문 폭 808px → 세로 영상 약 341×606), 휴대폰 4:5. 기사 화면도 같은 칸.
- 끝 화면(다른 레시피 3개)은 흐림 없이 예전 그대로. 사이트 코드만, 유튜브 할당량·비용 없음.
- 같은 날 사용자 "PC에서 글씨만 크고 정리가 안 됨, 촌스럽고 완성도가 떨어짐, 날짜별 찾기가 왜 없냐" → 할머니 9개 언어 사이트 정리(과거뉴스 첫 화면 방식):
  - 메뉴 줄: 굵은 녹색 띠 → 흰 줄 + 지금 쪽 녹색 밑줄. 첫 화면의 큰 사이트 이름·큰 소개 문구 줄 없앰.
  - 첫 화면 맨 위 '오늘의 레시피' 띠(`.gw-hero`): 오늘 영상 그림을 흐리고 어둡게 깐 배경 + 세로 영상 크게(PC 20rem 폭, 휴대폰 60%) + 날짜·제목·요약·레시피 보기.
  - 지난 레시피·코너 목록(list.html): 글 목록 → 카드 바둑판(세로 쇼츠 그림 4:3 으로 잘라, 날짜·제목·요약 2줄, 휴대폰 2열). 하루 1편이라 날짜 묶음 없이 한 바둑판.
  - 오른쪽 칸 맨 위 날짜로 찾기 달력(휴대폰은 접힌 한 줄) → 사이트 소개 → 추천·광고.
  - 기사 화면 쇼츠 칸은 4:3(휴대폰 4:5) + 양옆 흐림.
- 같은 날 사용자 "괄호 안 내용이 줄바꿈으로 갈라짐, 글자가 너무 크고 짜임새가 없다":
  - build.py `_phrase_html`: 16자 이하 괄호 묶음 '(그리스 계란레몬 수프)' 은 `.pg`(white-space: nowrap) — 통째로 다음 줄. **inline-block 은 쓰지 말 것**(text-wrap: balance 와 같이 쓰면 휴대폰 크롬이 멈춤, 시험에서 확인). `_no_widow`: 제목 마지막 3자 이하 낱말('법')은 앞 낱말과 붙임(띄어쓰기 언어만). 세 브랜드 모든 제목·요약에 적용.
  - 할머니만 기본 글자 18~20px → 16~17px(`html:has(.layout-gw)`), 본문 소제목 h2 1.4rem+가는 밑줄·h3 1.12rem 녹색, 첫 화면 띠 영상 PC 16rem, 제목 한 단계 작게.
  - 토요일 = 주제 하나로 3가지 비교, 일요일 = 그 주 5가지 모아보기 회차라 한 글에 레시피가 여러 개(사용자에게 설명함, 카드 표시 붙일지는 사용자 답 대기).
- 같은 날 사용자 "헤더 디자인도 엉망", "시니어는 유튜브 영상이 있으면 타이틀 사진이 중복":
  - 할머니 머리: 따로 있던 언어 바꾸기 줄을 없애고 위 어두운 줄 오른쪽 '🌐 한국어 ▾' 펼침 목록(`details.lang-pick`, 바깥 누르기·Esc 로 닫힘 site.js). 로고 줄 얇게(로고 2.8rem). 4줄 → 3줄.
  - 시니어 기사(article.html): `youtube` 가 있으면 위 사진(story-photo) 안 보임 → 영상만. 과거뉴스는 사건 당시 실제 사진이라 그대로.
- 같은 날 사용자 "옛 조상들의 지혜가 담긴 책을 바탕으로 만든 레시피라는 걸 제일 위에 보여 줘야, 아무 이야기 없이 레시피·영상만 나오면 매력이 안 보임":
  - 할머니 첫 화면 맨 위(오늘의 레시피 띠 위) **소개 띠** `.gw-intro-band`: 한 줄 머리("옛 책 속 할머니의 지혜") + 제목("수백 년 전 옛 의서에 적힌 음식을, 오늘 부엌에서 다시 만듭니다") + 설명(옛 책 원문과 함께 소개, 오늘날 연구로 어디까지 확인됐는지) + 근거·안전 등급 안내·사이트 소개 링크 + 옛 책 책등 4권(동의보감·본초강목·컬페퍼 약초서·양생훈 = 실제 글에 나오는 책). 9개 언어 글은 build.py `GW_INTRO`(Claude 번역, 비용 0).
  - 위 어두운 줄: 사이트 링크 묶음(`.network-links`)만 휴대폰에서 옆으로 밀리고 언어 버튼은 오른쪽 고정(일본어판이 화면 밖으로 넘치던 것 고침).
- 같은 날 사용자 "사이트 소개로 보내지 말고, 맨 위에 책들이 얼마나 좋은 책인지, 거기 있는 약초·효능을 기준으로 만든 거라고 한눈에": 소개 띠를 바꿈(링크·책등 없앰).
  - 머리: "모든 레시피는 이 다섯 권의 옛 의서에 적힌 재료와 효능에서 출발합니다" + 숫자 **5권·원문 149곳 대조·재료 62가지**(노예2 `GrandmaWisdom\data\classic_ledger.json` 2026-12-02 기준, 장부가 크게 늘면 build.py `GW_INTRO` 숫자 갱신).
  - 책 카드 5장(`.gw-classics`): 동의보감(1613·허준·유네스코 세계기록유산) · 본초강목(1578·이시진·약재 1,892가지·유네스코) · 음선정요(1330·원 궁중 음선태의 홀사혜·식치서) · 컬페퍼 약초서(1653·라틴어 대신 영어·지금도 재판) · 양생훈(1713·가이바라 에키켄 80대·300년 넘게 읽힘). 카드마다 실제 장부 원문 예시 1개(생강 去痰下氣…·배 潤肺涼心…·대추 安中養脾…·타임 noble strengthener of the lungs·무 菜中の上品なり)와 풀이. PC 5칸, 좁은 화면은 옆으로 밀기.
  - 9개 언어 글(책 이름·소개·풀이)은 Claude가 직접 번역(비용 0).
- 같은 날 사용자 "책 사진도 넣고 글자체도 바꾸고 더 이쁘게":
  - 책 카드 맨 위 **실제 옛 책 사진**(위키미디어 공용, 상업 사용 가능만, 사진 위 오른쪽 아래 출처·라이선스 표시·원본 링크): 동의보감 국보 319-1(문화재청·공공누리 1유형) · 본초강목 명 판본 약초 그림(Wellcome·CC BY 4.0) · 음선정요 명 판본(퍼블릭 도메인) · 컬페퍼 1650년대 판 속표지(Wellcome·CC BY 4.0) · 양생훈 1713(Hanabishi·CC BY-SA 3.0). `static/gw-books/<key>.jpg` 720x540, build.py `GW_BOOK_PHOTOS`. 빌드가 static 하위 폴더도 복사하게 고침(`copytree`).
  - 할머니 사이트만 제목 글꼴: 한국어 고운바탕(본문 Pretendard) · 일본어 しっぽり明朝 · 영·스·프·독 Fraunces · 러 Lora(중국어는 그대로 Noto Serif). sites.json gw fonts_url 에 추가(모두 OFL).
  - 소개 띠: 따뜻한 종이색 배경, 카드 그림자·마우스 올리면 살짝 떠오름·사진 확대.
  - 위키미디어는 요청을 빨리 보내면 429 → User-Agent 붙이고 표준 크기(960px)·15~20초 간격으로 받음(thumb.wikimedia.org 는 이 작업 환경에서 막힘, upload.wikimedia.org/…/thumb/ 로).

## 할머니 9개 언어 통일·쇼츠 그림 안 자르기 (2026-12-02 사용자 "영상이 잘렸다, 레이아웃 안 맞다, 언어별로 왜 다르냐")
- 머리: 함께 운영하는 사이트가 없는 언어판(cn·tw·es·fr·de·ru)도 한·일·미와 같은 위 어두운 줄 + 오른쪽 🌐 언어 펼침 목록(base.html, 따로 있던 흰 언어 줄 없앰).
- 쇼츠 그림(oar2 세로)은 자르지 않음: `.sthumb` = 가운데 세로 그림 + 양옆 같은 그림 흐리게. 지난 레시피 카드·빈 광고 자리(할머니)·영상 끝 화면 '다른 레시피' 3개 공통(macros.html card·promo·video-end). 검사(9개 언어 × 첫 화면·목록·기사·메뉴 × 1440/1024/768/390): 잘림·넘침 0.
- 책 카드 머리 높이 맞춤(넓은 화면, 책 이름 두 줄인 언어).
- 중국어·스페인어 등 6개 언어판 영상 = 영어 쇼츠(11-17 결정: 새 채널 없이 제목·설명만 번역).
- 같은 날 사용자 "사이트 영상에 캡션이 두 개": 영상 안에 이미 자막이 있는데, 사이트에서 재생하면 유튜브 자동 자막(음성 인식, 틀린 글자)이 위에 또 켜짐(과거뉴스 한국 12/02 실제 화면에서 확인, 업로드 프로그램은 자막 파일을 안 올림). `site.js` playVideo: `cc_load_policy=0` + 재생 준비·시작 때 `unloadModule('captions')` → 세 브랜드 모든 사이트 영상에서 유튜브 자막 끔(같은 영상으로 시험해 자동 자막 안 나옴 확인).

## '어차피 사 먹을 텐데…' 코너가 빠지던 원인 (2026-12-02 사용자 "넣어")
- 12/02 계란술 3개 언어 SKIP "원문 장부에 오늘 재료 없음": 옛 책 원문 장부(classic_ledger)에는 재료 62가지가 있는데, 레시피 재료 이름 → 재료 짝짓기 표(노예2 `GrandmaWisdom\data\menu_ledger.json` ingredients)에는 25가지뿐 → 계란·청주가 짝지어지지 않음. 레시피 264개 중 129개가 같은 상태였음.
- 고침: 빠진 37가지(계란·청주·매실·자두·유자·팥·검은콩·녹두·보리·율무·도라지·우엉·오이·가지·펜넬·녹차·산사·다시마·칡·감초·용안육·연근·귤껍질·미나리·민트·쑥·오미자·파슬리·잣·모과·세이지·차조기·타임·두부·호두·수박·참마·깨)의 한·일·영 이름과 별칭 추가. 잘못 잡힘 막기: '금귤'≠귤·'깨끗한 물'≠깨·'피시소스'≠시소(정확히 맞을 때만), 'eggplant' 를 egg 보다 먼저. 기존 짝 바뀐 것 0, 짝 없는 레시피 129 → 65(남은 것은 물·꿀만 있는 차, 요구르트 등 옛 책에 없는 재료). 백업 `ControlTower\backups\20261202_menu_ledger_names\`. 시험: 12/02 일·영 = 애플파이(옛 책에 청주와 비슷한 효능이 적힌 계피), 한국어는 길이 상한(166>165초)으로 빠짐. 이미 만든 영상은 다시 만들지 않음 — 다음 영상부터 적용.

## 시니어 '오늘 회차 먼저' (2026-12-03 사용자 "당일 안 올라간 게 있으면 그것부터, 안 되면 노예1 이용해서")
- 원인: 노예2 꺼짐(11/30~12/01) 뒤 라우터가 일본·미국을 따로 돌며 지난 회차(일본 12/01 오후, 미국 12/01 오전 등)를 먼저 잡음 → 일본 12/03 오전이 07:30 승인 뒤에도 시작 못 함. 노예1 대기열은 '라우터 3일 창 밖' 회차만 받아 비어 있었음. 멈춘 회차: 일본 12/01 오전(시간 초과)·12/01 오후·12/02 오후(자막 숫자 맞춤 — 12/02 21:16 온콜 수정판으로는 통과 확인), 미국 12/02 오전(DJ 준비).
- 바로 한 것: 일본 12/03 오전을 노예1 에서 즉시 제작(09:11 시작, 노예2 에는 .production_launched 로 겹치기 막음).
- 고침(백업 `*_backup_20261203_todayfirst.py`): ① 노예2 라우터 `newsroom_local_brief_router.py` — `editions_newest_first()` 일본·미국을 함께 **방송 시각이 최근인 회차부터**(pending_productions·auto_resume·dj_retry). ② `us_remake.py`·`n1_queue.py` — 방송 시각이 **지난 회차는 바로** 노예1 대기열에도 넣음(`old_edition`, 처음엔 20시간 기다리게 했다가 사용자 "기다리지 말고 나눠서 바로"로 고침), 노예1 도 최근 회차부터. 노예1 이 살아 있으면 노예2 us_remake 는 지난 회차 안 만듦(`BACKFILL_LEFT_FOR_N1`). ③ 겹치기 막기: 노예2 라우터는 노예1 이 맡은 회차(n1_claims making 6시간 안·sent)를 건너뜀(`old_for_n1`, 로그 `EDITION_ON_N1`), 노예1 `n1_remake.py`(백업 `n1_remake_backup_20261203_n2running.py`)는 노예2 가 지금 만드는 회차(STATUS 40분 안 갱신)를 건너뜀(`SKIP_N2_MAKING`), 노예2 에서 멈춘 회차의 프로젝트 폴더가 노예1 에 없으면 새로 만듦(`N2_PROJECT_NOT_HERE -> NEW`).
- 12/03 09:3x 순서: 노예1 = 일본 12/03 오전(만드는 중) → 일본 12/02 오후 → 미국 12/02 오전 → 일본 12/01 오후 → 일본 12/01 오전 → 미국 11/30 오전(노예2 가 잡은 건 건너뜀) / 노예2 = 미국 12/02 오후(만드는 중) → 오늘 새 회차·멈춘 최근 회차 최신부터.
- 12/03 10:3x 일본 12/03 오전이 노예1 에서 DJ 3번째 곡 **SNB_JPOP_074 ポケット電卓ラブ**(8분, 처음 뽑힘) 가사 정렬 28% 로 3번 다 실패(뉴스는 완성). 원인: 실제 노래 가사가 목록 가사와 안 맞는 곡인데, 재시도가 같은 곡을 계속 씀. 고침(일본·미국 엔진 둘 다, 백업 `*_backup_20261203_lyricfail.py`): `SeniorNews.py` 가사 정렬 실패 곡을 `PRODUCTION_SYNC3\DJ_LYRIC_ALIGN_FAILED.json` 에 기록(WAV 크기·시각·가사 해시가 바뀌면 자동 해제), `_dj_select_three_tracks` 가 그 곡 제외 / `DJUnifiedUI.py` 멈춘 DJ 작업에 그 곡이 있으면 작업을 접고(CANCELLED) 새로 선곡. 074 는 노예1·노예2 둘 다 기록해 둠. 12/03 오전은 노예1 이 12/02 오후를 끝내는 대로 DJ만 다시(대기 스크립트, claim making).

## 성적 데이터 → 썸네일 반영 점검 (2026-12-05 사용자 "데이터 보고 썸네일 수정되고 있냐" → "진행해")
- 확인: perf_collect 하루 4번 정상(마지막 12/05 08:20), 클릭률 잡힌 영상 시니어 미 69·일 62, 과거뉴스 각 약 35, 할머니 각 약 40. thumbnail.py 는 12/02부터 '나쁨' 글꼴·배치·바탕·색을 빼고 고름(기록 pick "data (-N bad)"). 시니어는 갈래별 노출이 기준(300·3편) 미달이라 아직 빠진 것 0.
- 빈틈: 과거뉴스는 썸네일을 미리 만들어 두는데, 만든 뒤 '나쁨'이 된 모양은 그대로 올라감. 고침(노예2 `YouTubePublisher\publisher\thumbnail.py`, 백업 `thumbnail_backup_20261205_restale.py`): `_style_now_bad` — 아직 안 올라간 회차의 저장된 모양이 지금 '나쁨'이면 prepare 때 새로 고름(로그 `THUMB_RESTYLE_BAD`). 바로 7개 다시 만듦(한 12/06·07·08·10, 일 12/06·09, 미 12/07, 남은 나쁨 0). 백업 `ControlTower\backups\20261205_thumb_restyle\`.
- 같이 발견: 미국 12/07(아폴로 17 블루마블)에 케네디 1961 사진, 12/11(아폴로 17 착륙)에 암스트롱 사진 → 두 개는 사진 빼고 다시 만듦(source.json thumb_assets.photo_removed 에 기록). 원인: 노예1 `tm_documentary\thumb_assets.py` 가 person_main(주인공 인물) 사진은 연도 제한 없이 고름.
- 시청 이탈: 과거뉴스 한·미는 1번 기사에서 분당 33~36% 이탈(다른 기사의 2~3배), 첫 30초 유지 미 44%·한 60%. 단 1번 기사 구간에는 영상 앞 16~17초(후크 3.4초+타이틀롤+진행자 인사·날짜 소개)가 들어 있음.

## 과거뉴스 자동 개선 로직 (2026-12-05 사용자 "진행해, 자동으로 할 수 있게 엔진에 로직 정리해서 올려")
- ① 썸네일 인물 사진(노예1 `thumb_assets.py`, 백업 `thumb_assets_backup_20261205_personyear.py`): person_main 은 사건 해 ±1년 안이거나, 그 사람 이름(영어·현지어·한중일 성·영어 성)이 후크·한 줄 설명·기사 제목에 있을 때만. 11~12월 1번 기사 비교: 4개 바뀜(케네디·암스트롱·우주선 안 사진 → 맞는 사진), 전두환·아키야마는 그대로, 일본 12/08 레논(제목이 가타카나라 이름 대조 안 됨) → 사진 없음.
- ② 인사 2번 앞으로(노예1 `episode_daily.py`, 백업 `episode_daily_backup_20261205_shortintro.py`, 스위치 `tm_short_intro`): 진행자 인사(입 맞춘 영상)는 2번 기사 앞으로, 날짜·연도 소개 음성은 뺌 → 1번 기사가 약 16초 → 약 10초에 시작. source.json 에 `short_intro`, 기사마다 `cat`(분야).
- ③ 분야 성적으로 1번 기사 고르기(노예1 `tools\tm_v2_produce.py` `_strong_first`, 백업 `tm_v2_produce_backup_20261205_strongfirst.py`, 스위치 `tm_strong_first`): 노예2 성적 엔진이 채널별 분야(v2_cat: 정치·경제·사회·생활)마다 '같은 자리 평균 대비 이탈'(rel)을 계산해 보냄 → 분야 기사 구간 12개 이상 쌓인 분야만 믿고, 시청자가 덜 나간 분야 기사가 지금 1번 분야보다 15% 이상 나으면 그 기사를 1번에. 6편 확정 뒤엔 그대로 유지(_lineup.json strong_first). 지금 한국만 데이터 충분(정치 0.94·사회 1.14·생활 1.10), 일·미는 쌓이는 중. 지난 회차 분야는 노예2 outbox source.json 116개에 채워 넣음(백업 `ControlTower\backups\20261205_tm_cats\`).
- ④ 원고 첫 문장(노예1·노예2 `config\CLAUDE_TM_WRITER.md`, 백업 `_backup_20261205_lead.md`): 사건 한 문장에 가장 놀라운 결과·숫자. 엔진 대체 작성기(ai_editor)는 규칙을 바꾸면 지난 원고 전체 재점검(Gemini 비용)이 돌아 손대지 않음.
- ⑤ 자동 판정·되돌리기(노예2 `ControlTower\tools\perf_collect.py`, 백업 `perf_collect_backup_20261205_catrank.py`): `cat_rank` 계산·`switches.json tm_cat_rank` 로 보냄, `tm_short_intro` = 30초 유지율(바꾼 뒤 vs 후크 맨 앞 영상) 0.9배 미만이면 끔, `tm_strong_first` = 1번 기사 분당 이탈이 그대로 둔 회차보다 나쁘면 끔(양쪽 5편 이상). 노예1 `tools\pull_perf_switches.py`(한 시간마다, 백업 `_backup_20261205.py`)가 세 스위치·분야 순위를 `config\perf_switches.json` 으로 받음.
- 적용 시점: 미리 만들어 둔 12/12분까지는 예전 방식, 다음 제작(12/13분)부터. 첫 회차 확인 12/06 06:40 예약. jeff 의 옛 과거뉴스 코드는 제작에서 빠져 있어 안 고침.
- 2026-12-06 첫 회차(12/13분) 확인: 세 나라 SENT. 그런데 ② 인사 옮기기는 효과 0 — 과거뉴스는 진행자 장면이 아예 없음(hosts 비어 있음), 1번 기사 앞 16~17초 = 후크 3.4초 + **타이틀롤 약 13초**. 고침(`episode_daily.py`, 백업 `_backup_20261206_coldopen.py`): `tm_short_intro` 가 켜져 있으면 **콜드 오픈** — 후크 → 1번 기사 → 타이틀롤 → 2번 기사(1번 기사가 약 3초에 시작). 12/13 세 편은 예전 순서라 source.json short_intro 를 false 로 고침(성적 비교에 안 섞이게, 백업 `ControlTower\backups\20261206_tm1213\`). 12/14분부터 적용, 확인 12/07 06:40 예약.
- 같은 날: 한국 12/13(정승화 연행) 썸네일에 김재규 1968 초상 — 사람 사진이 'topic' 역할로 들어와 인물 규칙을 피함 → `thumb_assets.py`(백업 `_backup_20261206_topicperson.py`) 이야기 인물 목록에 있는 사람이면 역할과 상관없이 인물 규칙. 12/13 한국 썸네일은 사진 빼고 다시 만듦. ③ 1번 고르기: 한국 12/13 은 1번이 이미 가장 나은 분야(정치)라 그대로, 일·미는 데이터 모자라 그대로(정상).
- 2026-12-07 콜드 오픈 첫 회차(12/14분) 확인: 한국·미국 SENT, 순서(후크 3.4초 → 1번 기사 → 타이틀롤 → 2번) 실제 화면 확인, short_intro True·story1_start 3.4, 썸네일은 사진 없음(흐린 바탕, 안 맞는 사진 없음). 일본은 첫 실행에서 3·5번 영상 조각이 안 만들어져 건너뜀 → 06:01 '두 번째 기회'로 다시 만들어 검사 통과, 회차 묶는 중. 문제 하나: 타이틀롤이 '진행자 조각'으로 셈 돼 **2번 기사 챕터가 타이틀롤 시작(13초 앞)에 찍힘**, 성적 구간표의 2번 기사에도 타이틀롤이 섞임. 고침: 노예1 `episode_daily.py`(백업 `_backup_20261207_chapter.py`) 1번 뒤 타이틀롤은 챕터 시작으로 안 세고 source.json 에 `titleroll_at`[시작, 끝] 기록 / 노예2 `perf_collect.segments_for`(백업 `perf_collect_backup_20261207_titleroll.py`) `titleroll_at` 이 있으면 타이틀롤을 기사 구간에서 빼 'title' 구간으로. 12/14 한·미는 source.json 챕터 2·final.json 설명 시각(01:29→01:42, 01:58→02:12) 고치고 segments.json 지워 다시 만들게 함(백업 `ControlTower\backups\20261207_tm1214_chapter\`). 세로 클립은 기사별로 잘라 영향 없음.

## 기사 아래 팔로우 안내 (2026-12-14 사용자 "다 해도 문제 없으면 진행, 방문객 빠져나가는 일만 없게")
- 페이스북 팔로워 0이라 릴스 재생 0 → 팔로워 길 열기. 기사 공유 버튼 바로 아래 작은 글 한 줄 "새 소식을 매일 받아 보세요: Facebook · Instagram"(한·일·영, build.py FLOW_LABELS `follow`, article.html `.follow-line`). 페이스북 주소가 있는 8개 사이트만 보임. 새 창으로 열려 사이트를 떠나지 않음, 기존 화면·광고 자리는 그대로.

## 평가단 진단 뒤 고친 것 (2026-12-15 사용자 "dj는 나머지를 다 해놓고 다시 확인, 나머지 다 고쳐줘")
- 평가단(성장·시니어 PD·쇼츠·데이터 4명) 결론: 구독은 쇼츠에서 옴, 긴 영상은 앞부분(앵커 인사 분당 49~55% 이탈)에서 많이 나감, 미국 시니어는 노출이 적고 정치 기사가 클릭·시청 최악, 할머니 일본은 12월(옛 책 글자 장면 14–24초, 2~2.5분) 뒤 30초 유지가 69~75% → 15~45%, DJ는 영상 47%를 차지하지만 남는 사람 약 10% → **DJ 는 나머지를 고친 뒤 다시 판단(사용자)**.
- 시니어 콜드 오픈(일·미 엔진 `NewsStudioAssembly.py`, 백업 `_backup_20261215_coldopen.py`): 앵커 인사(OPENING) 빼고 **1번 기사 → 타이틀롤 → 2번 기사…**. 스위치 `ControlTower\state\perf\switches.json snb_cold_open`(없으면 켬). 유튜브 챕터(`publisher\package.py segment_chapters`, 백업 `package_backup_20261215_coldopen.py`): 1번 기사가 10초 안에 시작하면 첫 챕터 = 그 기사 제목. 쇼츠·성적 구간표는 실제 클립 순서를 읽어 그대로 맞음.
- 미국 시니어 기사 순서(`LOCAL_BRIEF\local_main.py` 미국 규칙, 백업 `.before_uspolitics_20261215.bak`): 1번·6번 기사는 정치(의회·백악관·선거·정당) 금지 → 돈·건강·안전·생활 순위 기사, 정부 결정은 "내 연금·청구서가 얼마 바뀌나"로만. 미국 쇼츠(`publisher\yt_shorts.py`, 백업 `_backup_20261215_nopolitics.py`): 제목이 정치 낱말이면 그 기사 쇼츠는 안 만듦(`SKIP_POLITICS`, 최근 240편 중 4편 해당).
- 할머니 쇼츠(노예2 `GrandmaWisdom`, 12/19분부터 `SHORT_FROM`): 첫 장면 = 완성 요리 클로즈업·첫 문장 결론·인사 없음, **옛 책 장면은 만드는 법 뒤(첫 30초 밖) 8초**, 전체 60~75초(상한 ko 420·ja 480·en 200자, 옛 책 문장 ko 100·ja 115·en 50), '어차피 사 먹을 텐데' 코너는 레시피 영상에 안 넣음(`video_maker.ALT_IN_RECIPE=False`, 사이트 표는 그대로). QC 도 같은 규칙. 백업 `backups\gw_engine_20261215_shorts.py`·`video_maker_20261215_noalt.py`·`WRITING_GUIDE_20261215_shorts.md`. 코너를 따로 주 1~2편 쇼츠로 만드는 것은 남은 일.
- 성적 자동 판정 엄격하게(`ControlTower\tools\perf_collect.py judge`, 백업 `perf_collect_backup_20261215_strict.py`): 양쪽 각 10편 이상 + 바꾼 쪽 14일 이상, 조회 50 미만 영상 제외, 중앙값 비교, 다른 시험 장치 켜짐/꺼짐을 같게 맞춰 하나씩 비교. 새 판정 '시니어 콜드 오픈'(일·미 30초 유지율).
- 노래 모음(snb_music_jp)이 Vol.3~11 하나도 안 만들어진 원인: `disk_guard.py` 가 업로드 약 3일 뒤 DJ 스냅숏(NORM 조각)을 지워 4일 묶음+3일 유예 전에 재료가 사라짐 → 일본 NORM_01~05 는 12일 보관(`MUSIC_NORM_KEEP_D`, 백업 `disk_guard_backup_20261215_musicnorm.py`). 지난 Vol.3~11 은 다시 만들 수 없음. Vol.2(mZobRrt82Uo)는 유튜브 처리 멈춤(길이 0) — 지우고 다시 올릴지 사용자 결정 대기.

## 미국 시니어 노출·제목 고침 (2026-12-15 사용자 "미국 확인해서 수정해줘")
- 확인(최근 28일): 미국 본편 노출 중앙값 5·조회 중앙값 0, 일본은 노출 수천. 들어오는 길은 미·일 모두 쇼츠가 대부분. **미국 채널 조회의 절반 이상이 한국(237) > 미국(138)** — 채널 국가·설명·키워드가 비어 있었음(일본 채널도 비어 있음). 제목이 화면용 3~4단어('G20 Tensions Rise & More | SNB', 'Dental Bills Bite')라 내용·대상이 안 보이고 검색에 안 걸림. 사이트 글 제목은 구체적('Congress Stops 2.3% Medicare Doctor Pay Cut Through March 31, 2027'). 미국 쇼츠 최고 성적도 구체적인 건강 제목(CDC 슈퍼버그 578회).
- 고침: ① 미국 채널 설정(국가 US·언어 en·설명·키워드, 예전 값 `ControlTower\backups\20261215_us_channel_branding.json`). ② 노예2 `publisher\autometa.py`(백업 `autometa_backup_20261215_ustitle.py`): 미국 본편 제목 = 1번 기사 사이트 글 제목 + ' | SNB Senior News', 설명 목록도 사이트 글 제목(`us_story_titles` = `SeniorNews_Daily_Output\LOCAL_BRIEF\WEST\<날짜>\<MORNING|AFTERNOON>\BLOG_FINAL\ARTICLE_NN.md` title, AI 없음). 사이트 글이 늦게 생기면 안 올라간 회차의 제목·설명만 다시 맞춤. ③ `publisher\yt_shorts.py`(백업 `yt_shorts_backup_20261215_ustitle.py`): 미국 기사별 쇼츠 제목도 사이트 글 제목(`fit_words` 88자, ':' 앞 또는 낱말 경계). ④ 이미 올라간 미국 영상 64편 제목 바꿈(본편 12/01~14 28편·쇼츠 12/12~14 36편, 예전 제목 `ControlTower\backups\20261215_us_retitle.json`, 할당량 약 3,200).
- 일본 채널도 국가·설명·키워드가 비어 있음 → 같은 설정을 넣을지 사용자에게 물어봄.

## 노래 모음 다시 살림 (2026-12-15 사용자 "자른거 올려, 필요없는거 지워줘")
- 노예2 엔진 `Downloads\SeniorNews_V28_INTEGRATED\DJMusicCompilation.py`(백업 `_backup_20261215_cut.py`): NORM 조각이 없으면 `_cut_plan` — 회차마다 DJ 프로그램 영상(F:\N2\DJ_PROGRAM_CURRENT\JP) 그대로, 없으면 완성 방송의 DJ 구간을 키프레임에서 무재인코딩으로 잘라 이어 붙임(한 권 안에서는 한 종류만). DJ 프로그램 구조 `CUT_OPEN` 8.07초(오프닝 8.67초 − 겹침 0.6초, 12/13·14 실제 NORM 과 소리 대조), 완성 방송 안 DJ 시작은 perf_collect 구간표(프로그램과 0.1초 안 일치 확인). 곡 목록 카드는 같은 형식 7초 조각으로 맨 앞. 곡 챕터는 실제 곡 WAV 소리 대조로 1초 안 확인. 임시 조각은 끝나면 지움.
- Vol.9(12/1~4, 64.7분 15곡, 완성 방송 자르기) → 12/16, Vol.10(12/5~8, 112.3분 24곡, 완성 방송 자르기, 챕터 차이 3초 안) → 12/17, Vol.11(12/9~12, 110.9분 24곡, DJ 프로그램 영상, 챕터 차이 1초 안) → 12/18, 모두 20:00 JST 공개 예약·업로드 승인. 12:00 노예2 업로드 작업이 Vol.2(2.7GB)부터 올리는 중. Vol.3~8(11/7~11/30)은 재료가 없어 못 만듦. Vol.12 부터는 엔진이 자동.
- 고장 난 Vol.2(mZobRrt82Uo, 한 달째 '처리 중'·길이 0) 유튜브에서 삭제 → 같은 파일 다시 올리기(오늘 20:00 JST 공개, 예전 기록은 `*_deleted_20261215.json`).
- 지운 것: ControlTower 의 지난 장애 대응 임시 폴더 tmp_oncall* 25개(74MB)·오늘 임시 파일.

## 노래 모음이 안 올라가던 원인 (2026-12-26 사용자 "수정해줘")
- Vol.11(aalr8rsHF9s): 12/15 첫 업로드가 중간에 끊겨 유튜브에 빈 자리(처리 중·길이 0)만 남음 → 다시 올릴 때 `upload._same_on_channel` 이 같은 제목이면 처리 상태를 안 보고 완성본으로 받아들임(recovered_existing_same_title) → 11일째 재생 안 되는 공개 영상. 예전 Vol.2 도 같은 원인.
- 고침(노예2 `publisher\upload.py`, 백업 `upload_backup_20261226_samecheck.py`): 같은 제목 영상은 유튜브 처리 '성공'일 때만 받아들임, 실패·6시간 넘게 처리 중이면 `SAME_TITLE_BROKEN`·`SAME_TITLE_STUCK` 로그 남기고 다시 올림, 6시간 안 처리 중이면 `SAME_TITLE_PROCESSING_WAIT`(기록 안 하고 기다림). 실제 채널 시험: Vol.10 받아들임, Vol.11 거부.
- 멈춘 Vol.11 유튜브에서 지움(기록 `*_deleted_20261226.json`) → 같은 파일 다시 올림(예약 시각 지나 바로 공개). Vol.12(12/13~16) 는 승인 없이 멈춰 있었음 → 승인(12/26 20:00 공개). 업로드는 노예2 업로드 작업이 처리.
- Vol.3~8 은 재료가 지워져 못 만듦(12/15 보관 12일로 고침).

## 음반 광고·듣기 페이지 (2026-12-16 사용자 "사이트 광고 칸에 음반 광고, 관심 있으면 와서 듣고 수익으로 연결")
- 목적: 운영 중인 사이트 방문객을 우리 음반으로. 수익은 **유튜브 Topic 곡 영상**(디토 → 유튜브 뮤직, 사이트에 끼워 넣어 재생해도 디토로 정산)과 음악 앱 재생에서 남. 사이트 서버에서 음원을 직접 틀지 않음(수익 0).
- 앨범 하나 = `content/music/<앨범 id>.json`(가수 줄 line·제목·발매일·이야기 ko/ja/en·곡 목록 tracks[{title,sec,yt}]·음악 앱 links·뮤비 mv{yt,title,from}) + 표지 `static/music/<앨범 id>.jpg`(800px). 코드 `music.py`(라벨 9개 언어·보이기 규칙·MusicAlbum 구조화 데이터), 템플릿 `music.html`·`music_list.html`, macros `music_ad`·`album_card`.
- 사이트별 광고할 가수(sites.json `music_lines`, 사용자 결정): 한국어 = 재즈 BLT·클라라·뽕플래닛, 일본어 = 아키·클라라·재즈·뽕플래닛, 그 밖(영·중·스·프·독·러) = 재즈·뽕플래닛·클라라.
- 보이기(한국 시간): 발매 3일 전부터 듣기 페이지·'발매 예정' 배너, 발매일부터 '지금 듣기', 배너는 발매 14일까지(그 뒤 다음 앨범, 페이지는 남음). 배너는 한 페이지에 한 번: 기사 옆 칸(slot_side)은 늘, 첫 칸(slot_top)은 애드센스 번호가 없을 때. 메뉴에 '음악'(위·아래 메뉴).
- 곡 ▶ = 그 곡의 유튜브 Topic 영상(tracks[].yt). 발매 전·영상 id 없을 때는 안내 문구만.
- 음악 앱 버튼 = 디토 스마트링크 하나(links.smartlink, ditto.fm/…, 디토 앨범 화면 'Get Your SmartLink', 무료): 발매 전 '미리 저장', 발매 뒤 '음악 앱에서 듣기'. 'Sent to stores' 가 된 뒤에 생김(Processing 중에는 없음). song.link 무료 API 는 2026년에 막힘(401) → 안 씀.
- 뮤비: 아키 「朝の光」 = 노래 모음 채널(@snbradio_music)에 2026-12-19 0시(한국) 공개 예약, 영상 id 를 AKI_001.json mv.yt 에 넣음(mv.from 전에는 안 보임).
- 뮤비 SNS(2026-12-18 사용자 "응 올려줘", "특별한 경우만, 평소엔 6개 그대로"): 노예2 `sns_post.py` 특별 게시 — `ControlTower\state\sns_special.json` jobs(at·sites·x·video·글). 그날 그 페이지 페이스북 한도(1)에 셈 → 뉴스 세로판 대신, 인스타는 그 페이지 첫 `_s6` 하나만 빼고, 엑스는 하나 더. job 이 없으면 예전과 똑같음(시험 확인). 첫 사용: 아키 「朝の光」 59초판(114~173초) 12/19 00:05 シニア放送局·なつかしニュース + X @snb_newsbase. 백업 `sns_post_backup_20261218_special.py`.
- 디토 확인(2026-12-18): 계정 Label 5. 「朝の光」·「Rainy Day」은 유튜브 자동 식별이 배포처 목록에 없음, 메타 자동 식별·애플뮤직·판도라·타이달·오디오맥은 '제외됨'(AI 곡 기준으로 보임). 음악 앱·유튜브 뮤직·인스타/틱톡 음악 목록 수익은 그대로.
- 디토 뮤직비디오 배포는 VEVO 전용(채널 99달러 + 영상당 29달러, VEVO 2027년 3월 종료 예정) → 쓰지 않음.
- 처음 넣은 앨범 9장(12/18 재즈 비 오는 날 ~ 2027-01-01 재즈 가을)은 손으로 넣음.
- 자동화(AI 없음): 노예1 `DITTO_FACTORY\music_status.py`(10분마다) → `music_site_export.py` 가 새 앨범 꾸러미(ditto_package 곡 목록·표지·album.json `site_story`)와 `work\smartlinks.json`(음원 컨트롤 타워가 디토에서 `music_status.py smartlink <id> <주소>` 로 기록)을 노예2 `ControlTower\state\music_site\` 로 → 노예2 `ControlTower\tools\music_links.py`(예약 SNB_MusicLinks 매시간, GitHub 열쇠 GITHUB_SITE_TOKEN)가 ① 없는 앨범 json·표지 올림(이야기 없으면 기본 문장) ② 스마트링크 넣음 ③ 발매일~45일 유튜브 Topic 곡 영상 id 를 노래 모음 채널 로그인으로 YouTube API 검색(앨범 재생목록 100단위 → 곡 목록, 못 찾으면 곡마다 100단위, 하루 2,000단위 상한, 6시간마다) ④ `YouTubePublisher\outbox\snb_music_jp\MV_*` 의 uploaded.json 영상 id → mv.yt. 기록 `ControlTower\logs\music_links.log`, 상태 `state\music_site\_site_status.json` → jeff 콘솔 '⑦ 음원' 탭 '사이트 음반 광고' 표.
## 시니어 오전판만·기사별 영상 실험·유입 경로 (2026-12-24 사용자 "응 진행해줘. 미국도 멈춰주고")
- **12/26 방송분부터 시니어 일본·미국 오후판은 만들지 않음**(원고·제작·업로드 모두). 근거: 12/01 이후 오후판은 오전판보다 본편 조회 절반(일본 17 vs 32), 시청률 7% vs 13%. 노예2 `ControlTower\config\snb_editions.json` {"pm_off_from":"2026-12-26"} 를 라우터(`newsroom_local_brief_router.py` due_at·catchup)·`tower.py`(sn_windows·sn_slot_problems)·`station_status.py` 가 읽음. 다시 만들려면 그 값을 지우면 됨. 백업 `*_backup_20261224_pmoff.py`.
- SNS 는 고칠 것 없음: 올라간 회차만 올리는 구조라 오후분이 저절로 빠짐(페북 페이지당 세로판 1+링크 글 1 그대로, 인스타 기사별 세로판 하루 12→6, 엑스 시니어 일·미 각 2→1). 사이트 링크 글은 오전 기사 주소.
- **기사별 가로 영상 실험(일본, 12/26~1/8)**: 오전판 기사 2·3번을 본편에서 잘라 각 2~5분 영상으로 같은 채널(@snbnews_jp)에 12:00·19:00 공개. 노예2 `YouTubePublisher\publisher\yt_articles.py`(yt_shorts.py 끝에서 실행), channels.json `ar_snb_jp`(parent snb_jp, 업로드 확인 대기 채널). 설명란 = 사이트 기사 주소(.html 없이) + 본편 그 기사 시작 시각 링크. 썸네일은 그 기사의 자막 없는 배경 영상(thumbnail.py frame_video). SNS 게시 목록에는 넣지 않음. 판정 1/11(평균 시청 40% 이상·홈 노출 조회가 본편보다 많음·채널 시청 시간 안 줄어듦).
- 성적 수집(`perf_collect.py`)에 채널별 유입 경로(7·28일, 영상 종류별) 추가 — 'SUBSCRIBER' 는 홈·구독 화면(탐색 기능) 전체임.
- 띄어읽기: 시니어 일본 기자 음성(gpt-4o-mini-tts, 기사 전체를 한 번에)은 쉼표·마침표에서는 대부분 쉼(168/178, 155/158), 문제는 부호 없는 곳의 0.25초+ 쉼(기사당 6~26). 지시문 보강·문장별 녹음 시험은 효과가 불분명 → 사용자가 어색한 곳 예시를 주면 그 기준으로 고침(대기).

## 채널 키워드·DJ 분리·노래 모음 앨범 재생목록 (2026-12-26 사용자 "다른건 바꿔보고", "1번으로 미국도 분리해, 멘트 초안 괜찮아", "응 진행해")
- 채널 설정: 일본 시니어·과거뉴스 한·일·미·할머니 한·일·미 7개 채널에 키워드·소개 글·나라·언어 처음 넣음(전부 비어 있었음), 미국 시니어 소개 '오전·오후'→'매일 아침'. 예전 값 노예2 `ControlTower\backups\20261226_channel_branding_before.json`.
- **DJ 를 본편에서 뗌(일·미)**: 노예2 `ControlTower\state\perf\switches.json` `snb_dj_in_main=false`. DJ 영상은 계속 만들어 노래 모음(Aki and Clara Radio, @snbradio_music) 재료로 씀. 본편 설명란 맨 위 = 노래 모음 채널 + 가수별 최신 앨범 재생목록(일본 아키, 미국 클라라·재즈). 일본은 바로 적용(마무리 '続いては…ハーモニー' 는 빠지고 인사로 끝), 미국은 새 마무리 멘트 영상이 생기면 그때부터(그 전엔 예전처럼 DJ 붙음).
- 마무리 멘트(사용자 승인 초안): 아키 「今日の音楽『アキの時をつなぐハーモニー』は、概要欄のリンクからお楽しみください。」 / 대니얼 "Today's music is waiting for you — just tap the link in the description." — 새 입 맞춤 영상(일본 룩 5개·미국 1개)은 비용 확인 대기.
- 노래 모음 채널에 앨범별 공개 재생목록 6개(71곡, 디토 공식 음원 영상 → 재생도 음원 수익)와 가수별 첫 화면 칸. 새 앨범은 `music_links.py`(매시간)가 곡 영상을 찾으면 자동으로 재생목록·칸에 넣음(`tools\music_playlists.py`).
- DJ 는 시청 시간을 일부 늘리지만(끝까지 보는 약 10%), 영상 절반을 차지해 평균 시청 비율을 8~12%로 낮춤 — 분리 효과는 본편 평균 시청 비율·홈 노출로 판단.

## 방송국 정리 방향 (2027-01-01 사용자 논의, 바꾸는 건 1/4 월요일 — "크레딧 회복되는 일요일까지 보고")
- 성적(28일): 과거뉴스 일·한 성장(구독 72·51), 시니어 일본 쇼츠 1.4만·긴 영상 시청 가장 많음, 시니어 미국 긴 영상 노출 편당 약 5회·구독 1, 할머니 일본 12/19 '음식 먼저' 뒤 편당 조회 중앙값 174(나아짐)·한 6·미 2. 사이트 방문엔 로봇이 섞임(서치 콘솔로 확인 필요).
- 미국 시니어: 앵커 모음 영상 대신 **기사별 가로 영상 6개 + 쇼츠, 앵커·DJ·음악 없음**, 주간 모아보기 10분 남짓, 사이트 기사마다 자기 영상. 기사 고르기는 **사이트에서 방문 많았던 갈래**(날짜 걸린 생활 안내·사기·건강 경보·연금 할 일 — 예: 1/1 무료 새해 걷기 글 일주일 약 2만 9천 회) 우선, 글별 방문 수로 갈래 순위 자동 반영. 3주 시험. 가로 2~4분 영상도 긴 영상이라 시청 4,000시간에 들어감(중간 광고는 8분 이상만). 비용은 거의 그대로(AI 비용 대부분은 원고·사이트 글), 노예2 시간이 줄어듦.
- 일본 DJ: 본편에선 12/26부터 없음, 제작은 계속 중(노래 모음 Vol.9 조회 1·Vol.10 3) → 멈출지 사용자 결정 대기. 스피치젠·Sync.so 는 앵커 새 멘트 만들 때만 필요(미국 전환·일본 DJ 멈춤이면 매일 쓰는 곳 없음).
- 아키 마무리 멘트 영상 6개(대니얼 3개 포함) 12/26 만듦·보냄, 사용자 확인 대기. 미국 전환하면 대니얼 것은 안 씀.
