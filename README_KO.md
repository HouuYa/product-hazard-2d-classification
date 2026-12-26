# 제품 위해 2차원 분류 (PHICS)

**제품 사고 하나에 코드를 두 개 붙입니다. 하나는 왜 났는지, 하나는 무슨 피해가 났는지.**

[English](README.md) · 버전 0.9.7(작업 초안) · 원인 코드 50개 × 피해 코드 16개

브레이크가 고장 나서 차가 부딪혔다면 "브레이크 고장"이 원인이고 "충돌"이 결과입니다. 사고 통계는 둘 중 하나만 남기거나 한 목록에 섞어 놓는 일이 많습니다. 이 체계는 둘을 짝으로 함께 남깁니다.

| | 묻는 것 | 예 |
|---|---|---|
| **HF** 위해요인 | *왜* 났나? | `HF.H.ELEC.BAT` 배터리 결함 |
| **DT** 피해유형 | *무슨* 피해가 났나? | `DT.THERMAL.FIRE` 화재·폭발 |

## 왜 코드가 두 개인가

피해가 같아도 해야 할 일은 다릅니다. 화재 세 건을 보겠습니다.

| 피해 | 원인 | 바꿔야 할 것 |
|---|---|---|
| 화재 | `HF.H.ELEC.BAT` 배터리 결함 | 제품 |
| 화재 | `HF.S.NATL.ABS` 국가 안전기준이 없음 | 안전기준 |
| 화재 | `HF.S.INFO` 경고 표시 부족 | 사용설명서 |

피해 코드만 있으면 "화재 3건"으로 끝납니다. 원인 코드가 함께 있으면 누가 무엇을 고쳐야 하는지 보입니다.

## 코드 한눈에 보기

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

## 실제 사례 하나

2024년 미국에서 리콜된 [무선충전 보조배터리](https://www.cpsc.gov/Recalls/2024/Baseus-Magnetic-Wireless-Charging-Power-Banks-Recalled-Due-to-Fire-Hazard-Imported-by-Shenzhen-Baseus-Technology)입니다. 리튬이온 배터리가 과열될 수 있고, 화재 39건과 화상 13건이 신고됐습니다.

```
원인  HF.H.ELEC.BAT      배터리 결함        (주)
      HF.H.ELEC.OHT      과열 설계          (부)
피해  DT.THERMAL.FIRE    화재·폭발          (주)
      DT.THERMAL.BURN    화상
      DT.NON-PHYS.PROP   재산 피해
```

[공개 리콜 20건](examples/public_recalls.csv)에도 같은 방식으로 코드를 붙였습니다. 아직 잘 맞지 않는 사례도 빼지 않았습니다.

## 어디에 쓰이나

| 적용 분야 | 상태 |
|---|---|
| 해외 리콜정보 수집 | 적용 |
| SNS 등 소비자 사고징후 정보 수집 | 적용 |
| AI 콜센터에 접수되는 사고 분류 | 예정 |

## 목표는 국제표준

서울, 도쿄, 브뤼셀에서 기록한 사고를 서로 비교할 수 있도록 공통 언어를 만드는 것이 목표입니다. **아직 목표입니다. 표준화 기구에 제안하거나 채택된 적은 없습니다.**

필요성은 이미 국제사회에서 나왔습니다. OECD는 [소비자제품안전 권고](https://legalinstruments.oecd.org/en/instruments/OECD-LEGAL-0459)에서 세계 공통 상해 데이터 분류체계를 함께 개발하자고 했습니다.

맨바닥에서 시작하지는 않았습니다. ISO 5665:2024의 M-SHEL 분석, 일본 경제산업성(METI) 리스크 평가 핸드북, EU와 영국의 위험성 평가 방법, ISO 12100을 바탕으로 삼았습니다. 무엇을 가져오고 무엇을 버렸는지, 그 이유는 [설계 고민의 기록](docs/design-history_KO.md)에 남겼습니다.

## 파일 안내

| 파일 | 내용 |
|---|---|
| [docs/coding-rules.md](docs/coding-rules.md) | 사고에 코드를 붙이는 규칙 일곱 가지(영문) |
| [docs/design-history_KO.md](docs/design-history_KO.md) | 버전별 설계 고민 |
| [docs/open-questions.md](docs/open-questions.md) | 알려진 오류, 빈칸, 다음 할 일(영문) |
| [data/](data) | 코드표 CSV(한국어·영어) |
| [examples/](examples) | 공개 리콜에 시험 적용한 결과 |
| `python scripts/validate.py` | 코드표와 사례 검사 |

이 체계에 맞지 않는 사고를 찾으셨다면 [이슈로 알려 주세요](../../issues). 가장 큰 도움이 됩니다.

## 참고

- 한국어 이름과 정의가 원문이고, 영어는 작업용 번역입니다.
- 전체 규격서는 [관련 프로젝트의 v0.9.7](https://github.com/HouuYa/kc-regulation-based-product-hazard-analysis/blob/main/codebook/%EC%A0%9C%ED%92%88_%EC%9C%84%ED%95%B4%EC%9A%94%EC%9D%B8_%EB%B6%84%EB%A5%98%EC%B2%B4%EA%B3%84_%EC%A0%95%EB%A6%BD_PDR_v0_9_7.md)에 있습니다. 알려진 오류는 [open-questions.md](docs/open-questions.md)에 적었습니다.
- 배승호 개인 저장소이며, 국가기술표준원이나 대한민국 정부의 공식 간행물이 아닙니다.
- 이용 조건(라이선스)은 아직 정하지 않았습니다. 재사용하기 전에 문의해 주세요.
