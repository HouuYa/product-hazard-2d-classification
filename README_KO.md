# 제품 위해 2차원 분류 (PHICS)

**제품 사고 하나에 코드를 두 개 붙입니다. 하나는 왜 났는지, 하나는 무슨 피해가 났는지.**

[English](README.md) · 버전 0.9.7(작업 초안) · 원인 코드 50개 × 피해 코드 16개

브레이크가 고장 나서 차가 부딪혔다면 "브레이크 고장"이 원인이고 "충돌"이 결과입니다. 사고 통계에는 둘 중 하나만 남거나, 둘이 한 목록에 섞여 있는 경우가 많습니다. 이 체계에서는 둘을 짝지어 기록합니다.

<img src="assets/png/01-concept.ko.png" alt="왜 났나(원인, HF 50개)와 무슨 피해가 났나(피해, DT 16개)를 짝으로 기록한다. 예: 브레이크 고장과 충돌, 배터리 결함과 화재" width="100%">

## 왜 코드가 두 개인가

피해가 같아도 해야 할 일은 다릅니다. 화재 세 건을 보겠습니다.

<img src="assets/png/02-why-two-codes.ko.png" alt="같은 화재 3건이라도 원인이 배터리 결함이면 제품을, 안전기준이 없으면 기준을, 경고 표시가 부족하면 사용설명서를 바꿔야 한다" width="100%">

피해 코드만 있으면 화재가 3건 났다는 사실만 알 수 있습니다. 원인 코드까지 있으면 누가 무엇을 고쳐야 하는지도 알 수 있습니다.

## 코드 한눈에 보기

<img src="assets/png/03-code-map.ko.png" alt="원인 코드 50개와 피해 코드 16개를 갈래별 개수로 나타낸 지도" width="100%">

**원인은 여섯 갈래와 "미확인"** (50개, [전체 표](data/hazard_factors.csv))

| 갈래 | 쉬운 뜻 | 개수 |
|---|---|---|
| `HF.H` 하드웨어 | 제품 자체의 문제(펌웨어 포함) | 21 |
| `HF.S` 기준·절차 | 기준, 검사, 안전정보가 없거나 부족함 | 10 |
| `HF.M` 관리 | 설계 검토, 품질관리, 법적 의무의 실패 | 5 |
| `HF.E` 환경 | 온도, 습기, 사용 조건 | 3 |
| `HF.L0` 사용자 | 어린이, 성인, 고령자, 장애인 | 4 |
| `HF.L1` 관련자 | 보호자, 제조자, 수입자, 구매대행자, 유통사, 판매자 | 6 |
| `HF.UNKNOWN` | 아직 밝혀지지 않음 | 1 |

**피해는 여덟 묶음** (16개, [전체 표](data/damage_types.csv))

열 · 전기 · 기계 · 질식과 익사 · 화학 · 인체 · 비신체(정신, 경제, 재산) · 아차사고

**코드는 주소처럼 읽습니다.** `HF.H.ELEC.BAT` = 원인 → 하드웨어 → 전기 → 배터리.

## 코드를 붙이는 순서

<img src="assets/png/04-how-to-code.ko.png" alt="1 사고 내용을 읽는다, 2 주 원인을 고른다, 3 사람 코드면 관리 코드를 함께 붙인다, 4 피해를 고른다, 5 심각도를 매긴다, 6 사람이 확인한다" width="100%">

자세한 규칙은 [coding-rules.md](docs/coding-rules.md)(영문)에 있습니다.

## 실제 사례 하나

2024년 미국에서 리콜된 [무선충전 보조배터리](https://www.cpsc.gov/Recalls/2024/Baseus-Magnetic-Wireless-Charging-Power-Banks-Recalled-Due-to-Fire-Hazard-Imported-by-Shenzhen-Baseus-Technology)입니다. 리튬이온 배터리가 과열될 수 있고, 화재 39건과 화상 13건이 신고됐습니다.

```
원인  HF.H.ELEC.BAT      배터리 결함        (주)
      HF.H.ELEC.OHT      과열 설계          (부)
피해  DT.THERMAL.FIRE    화재·폭발          (주)
      DT.THERMAL.BURN    화상
      DT.NON-PHYS.PROP   재산 피해
```

[공개 리콜 20건](examples/public_recalls.csv)에도 같은 방식으로 코드를 붙였습니다. 아직 잘 맞지 않는 사례도 빼지 않았습니다. 세로에 주 원인, 가로에 주 피해를 놓고 건수를 세면 다음과 같습니다.

<img src="assets/png/06-cross-table.ko.png" alt="공개 리콜 20건의 주 원인과 주 피해 교차표. 제품의 물리적 결함과 질식·익사가 만나는 칸이 4건으로 가장 많다" width="100%">

## 어디에 쓰이나

<img src="assets/png/05-from-reports-to-action.ko.png" alt="해외 리콜정보, SNS 등 사고징후, AI 콜센터 접수 사고(예정)를 원인과 피해로 분류해 제품, 안전기준, 경고, 불법제품 조치로 잇는 흐름" width="100%">

| 적용 분야 | 상태 |
|---|---|
| 해외 리콜정보 수집 | 적용 |
| SNS 등 소비자 사고징후 정보 수집 | 적용 |
| AI 콜센터에 접수되는 사고 분류 | 예정 |

## 설계하면서 내린 결정

| 고민 | 결정 | 이유 |
|---|---|---|
| "사용자 부주의"를 원인으로 둘까? | 단독으로는 쓰지 않고 관리 코드와 짝을 짓는다 | 사용자 탓으로 돌리면 조사가 거기서 끝난다 |
| "기준 미흡" 하나면 될까? | 국제·국가·기업별로 없음과 부족함을 나눈다 | 새로 만드는 일과 고치는 일은 다르다 |
| 사망과 영구장애를 한 단계로 묶을까? | 5단계(사망)와 4단계로 나눈다 | 사망 사고를 따로 셀 수 있어야 한다 |
| 소프트웨어 오류는 어디에 넣을까? | 별도 원인 코드를 둔다 | 판매한 뒤 업데이트로도 위험해질 수 있다 |

<img src="assets/png/07-severity.ko.png" alt="EU 규정과 일본 METI 핸드북은 사망과 영구장애가 같은 단계에 있고, PHICS는 사망을 5단계로 따로 둔다" width="100%">

버전마다 무엇을 고민했는지는 [설계 고민의 기록](docs/design-history_KO.md)에 있습니다.

## 목표는 국제표준

서울, 도쿄, 브뤼셀 어디에서 기록한 사고든 서로 비교할 수 있도록 공통 분류를 만들려고 합니다. **아직은 목표입니다. 표준화 기구에 제안한 적도, 표준으로 채택된 적도 없습니다.**

OECD도 [소비자제품안전 권고](https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0459)에서 세계 공통 상해 데이터 분류체계를 함께 개발하도록 여러 나라에 권했습니다.

원인 분류는 ISO 5665:2024의 M-SHEL 분석을 바탕으로 했습니다. 일본 경제산업성(METI) 리스크 평가 핸드북, EU와 영국의 위험성 평가 방법, ISO 12100도 참고했습니다. 자료마다 무엇을 받아들이고 무엇을 뺐는지, 그 이유는 [설계 고민의 기록](docs/design-history_KO.md)에 남겼습니다.

## 파일 안내

| 파일 | 내용 |
|---|---|
| [docs/coding-rules.md](docs/coding-rules.md) | 사고에 코드를 붙이는 규칙 일곱 가지(영문) |
| [docs/design-history_KO.md](docs/design-history_KO.md) | 버전별로 고민한 내용 |
| [docs/open-questions.md](docs/open-questions.md) | 알려진 오류, 빈칸, 다음 할 일(영문) |
| [docs/story_KO.md](docs/story_KO.md) | 발표·영상·홈페이지용 이야기 순서와 대본 |
| [assets/](assets) | 그림 11장(16:9, SVG·PNG, 한국어·영어) |
| [docs/수정 계획.md](docs/%EC%88%98%EC%A0%95%20%EA%B3%84%ED%9A%8D.md) | 다음 버전에서 고칠 내용 |
| [data/](data) | 코드표 CSV(한국어·영어) |
| [examples/](examples) | 공개 리콜에 시험 적용한 결과 |
| `python scripts/validate.py` | 코드표와 사례 검사 |

이 체계로 분류하기 어려운 사고를 찾으셨다면 [이슈로 알려 주세요](../../issues). 코드를 보완하는 데 가장 큰 도움이 됩니다.

## 참고

- 한국어 이름과 정의가 원문이고, 영어는 작업용 번역입니다.
- 전체 규격서는 [관련 프로젝트의 v0.9.7](https://github.com/HouuYa/kc-regulation-based-product-hazard-analysis/blob/main/codebook/%EC%A0%9C%ED%92%88_%EC%9C%84%ED%95%B4%EC%9A%94%EC%9D%B8_%EB%B6%84%EB%A5%98%EC%B2%B4%EA%B3%84_%EC%A0%95%EB%A6%BD_PDR_v0_9_7.md)에 있습니다. 알려진 오류는 [open-questions.md](docs/open-questions.md)에 적었습니다.
- 배승호 개인 저장소이며, 국가기술표준원이나 대한민국 정부의 공식 간행물이 아닙니다.
- 이용 조건은 [CC BY 4.0](LICENSE)입니다. "배승호, 제품 위해 2차원 분류(PHICS)"라고 출처를 밝히고 이 저장소의 링크와 바꾼 내용을 적으면 상업적 용도로도 쓰고 고치고 나눌 수 있습니다. 여기에 인용한 표준과 법령의 권리는 각 발행 기관에 있습니다.
