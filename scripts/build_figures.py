"""Draw every figure as a 16:9 SVG, in English and Korean. Standard library only.

Usage: python scripts/build_figures.py
Counts come from data/ and examples/, so rerun this after changing a table.
Each figure is 1280 x 720, so it fits one slide or one video frame.
"""
import csv
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "svg"
INK, MUTED, LINE, PALE = "#172033", "#566073", "#CBD3DF", "#F1F4F8"
CAUSE, CAUSE_BG = "#1D5CA6", "#E4EEF9"  # blue always means cause
HARM, HARM_BG = "#B8421A", "#FBE9E1"  # orange always means harm
DO, DO_BG = "#25694A", "#E3F2EA"  # green always means action
FONT = "'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic','Segoe UI',Arial,sans-serif"
MONO = "ui-monospace,Consolas,Menlo,monospace"


def read(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


HF = read("data/hazard_factors.csv")
DT = read("data/damage_types.csv")
CASES = read("examples/public_recalls.csv")
FAMILY = Counter(r["mshel_element"] for r in HF)
GROUP = Counter(r["group"] for r in DT)


class Figure:
    def __init__(self, title, note=""):
        self.title = title
        self.parts = []
        self.text(60, 74, title, 36, bold=True)
        if note:
            self.text(60, 690, note, 19, MUTED)

    def text(self, x, y, s, size=24, color=INK, bold=False, anchor="start", mono=False):
        for i, line in enumerate(str(s).split("|")):
            self.parts.append(
                f'<text x="{x}" y="{y + i * size * 1.35:.0f}" font-size="{size}" fill="{color}" '
                f'text-anchor="{anchor}" font-weight="{700 if bold else 400}" '
                f'font-family="{MONO if mono else FONT}">{escape(line)}</text>'
            )

    def box(self, x, y, w, h, fill="#FFFFFF", stroke=LINE, r=12, dash=False):
        d = ' stroke-dasharray="8 7"' if dash else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="2"{d}/>'
        )

    def arrow(self, *points):
        path = " ".join(f"{'M' if i == 0 else 'L'}{x} {y}" for i, (x, y) in enumerate(points))
        self.parts.append(
            f'<path d="{path}" fill="none" stroke="{MUTED}" stroke-width="3" marker-end="url(#a)"/>'
        )

    def save(self, name, lang):
        head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" '
            f'role="img" lang="{lang}"><title>{escape(self.title)}</title>'
            f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{MUTED}"/></marker></defs>'
            f'<rect width="1280" height="720" fill="#FFFFFF"/>'
        )
        (OUT / f"{name}.{lang}.svg").write_text(
            head + "\n".join(self.parts) + "</svg>\n", encoding="utf-8"
        )


def concept(t, lang):
    f = Figure(t("One accident, two questions", "사고 하나에 질문 두 개"))
    for x, color, bg, q, name, count in (
        (60, CAUSE, CAUSE_BG, t("Why did it happen?", "왜 났나?"), t("Cause (HF)", "원인 (HF)"), len(HF)),
        (720, HARM, HARM_BG, t("What harm followed?", "무슨 피해가 났나?"), t("Harm (DT)", "피해 (DT)"), len(DT)),
    ):
        f.box(x, 120, 500, 190, bg, color)
        f.text(x + 250, 185, q, 36, color, True, "middle")
        f.text(x + 250, 235, name, 26, INK, False, "middle")
        f.text(x + 250, 278, t(f"{count} codes", f"코드 {count}개"), 24, MUTED, False, "middle")
    f.arrow((575, 215), (705, 215))
    rows = (
        (t("On the road", "도로에서"), t("Brake failure", "브레이크 고장"), "", t("Crash", "충돌"), ""),
        (t("At home", "집에서"), t("Battery defect", "배터리 결함"), "HF.H.ELEC.BAT", t("Fire", "화재"), "DT.THERMAL.FIRE"),
    )
    for i, (where, cause, c1, harm, c2) in enumerate(rows):
        y = 375 + i * 155
        f.text(60, y - 12, where, 22, MUTED)
        f.box(60, y, 500, 100)
        f.box(720, y, 500, 100)
        f.arrow((575, y + 50), (705, y + 50))
        for x, label, code, color in ((310, cause, c1, CAUSE), (970, harm, c2, HARM)):
            f.text(x, y + (46 if code else 61), label, 30, INK, True, "middle")
            if code:
                f.text(x, y + 80, code, 22, color, False, "middle", True)
    return f


def why_two(t, lang):
    f = Figure(
        t("Same harm, different cause, different action", "피해가 같아도 원인이 다르면 할 일이 다르다"),
        t("With a harm code alone, this is just “three fires”.", "피해 코드만 있으면 그냥 “화재 3건”입니다."),
    )
    for x, w, label, color in (
        (60, 260, t("Harm", "피해"), HARM),
        (420, 420, t("Cause", "원인"), CAUSE),
        (940, 280, t("What has to change", "바꿔야 할 것"), DO),
    ):
        f.text(x + w / 2, 145, label, 26, color, True, "middle")
    f.box(60, 170, 260, 470, HARM_BG, HARM)
    f.text(190, 385, t("Three fires", "화재 3건"), 34, HARM, True, "middle")
    f.text(190, 430, "DT.THERMAL.FIRE", 21, INK, False, "middle", True)
    rows = (
        (t("Battery defect", "배터리 결함"), "HF.H.ELEC.BAT", t("The product", "제품")),
        (t("No national standard", "국가 안전기준이 없음"), "HF.S.NATL.ABS", t("The standard", "안전기준")),
        (t("Missing warnings", "경고 표시 부족"), "HF.S.INFO", t("The instructions", "사용설명서")),
    )
    for i, (cause, code, act) in enumerate(rows):
        y = 170 + i * 165
        f.box(420, y, 420, 140, CAUSE_BG, CAUSE)
        f.text(630, y + 62, cause, 30, INK, True, "middle")
        f.text(630, y + 104, code, 22, CAUSE, False, "middle", True)
        f.box(940, y, 280, 140, DO_BG, DO)
        f.text(1080, y + 81, act, 30, DO, True, "middle")
        f.arrow((335, y + 70), (405, y + 70))
        f.arrow((855, y + 70), (925, y + 70))
    return f


def code_map(t, lang):
    f = Figure(
        t(f"The code map: {len(HF)} causes × {len(DT)} harms", f"원인 코드 {len(HF)}개 × 피해 코드 {len(DT)}개"),
        t("Read a code like an address: HF.H.ELEC.BAT = cause, hardware, electrical, battery.",
          "코드는 주소처럼 읽습니다. HF.H.ELEC.BAT = 원인, 하드웨어, 전기, 배터리"),
    )
    f.text(60, 135, t("Cause (HF)", "원인 (HF)"), 28, CAUSE, True)
    f.text(720, 135, t("Harm (DT)", "피해 (DT)"), 28, HARM, True)
    left = (
        ("H", t("The product itself", "제품 자체")),
        ("S", t("Standards and procedures", "기준과 절차")),
        ("M", t("Management", "관리")),
        ("E", t("Environment", "사용 환경")),
        ("L0", t("The user", "사용자")),
        ("L1", t("Others involved", "관련자")),
        ("UNKNOWN", t("Not identified yet", "아직 밝혀지지 않음")),
    )
    right = (
        ("THERMAL", t("Fire, burns", "화재·화상")),
        ("ELECTRIC", t("Electric shock", "감전")),
        ("MECHANICAL", t("Injury, falls", "상해·낙상")),
        ("ASPHYX", t("Choking, drowning", "질식·익사")),
        ("CHEMICAL", t("Poisoning, pollution", "중독·환경")),
        ("BODY", t("Death, hearing, sight", "사망·청각·시각")),
        ("NON-PHYS", t("Mental, money, property", "정신·경제·재산")),
        ("OTHER", t("Near miss", "아차사고")),
    )
    for x, rows, counts, color, gap in ((60, left, FAMILY, CAUSE, 74), (720, right, GROUP, HARM, 65)):
        for i, (key, label) in enumerate(rows):
            y = 178 + i * gap
            f.text(x, y, key, 21, color, True, mono=True)
            f.text(x + 145, y, label, 24)
            f.text(x + 500, y, counts[key], 26, INK, True, "end")
            f.parts.append(f'<rect x="{x + 145}" y="{y + 12}" width="{counts[key] * 355 / 21:.0f}" height="10" rx="2" fill="{color}"/>')
    return f


def how_to_code(t, lang):
    f = Figure(t("How to code an accident", "사고에 코드를 붙이는 순서"))
    steps = (
        (60, 130, INK, PALE, t("Read the report", "사고 내용을 읽는다"), t("What happened,|to whom, with what", "누가, 무엇을 쓰다가,|어떻게 됐는지")),
        (460, 130, CAUSE, CAUSE_BG, t("Choose the cause", "주 원인을 고른다"), t("One main cause, in the order|H, S, M, E, then L0 or L1", "제품부터, 사람은 마지막에|H, S, M, E, 그다음 L0·L1")),
        (860, 420, HARM, HARM_BG, t("Choose the harm", "피해를 고른다"), t("The most severe one|is the main harm", "가장 심한 것이|주 피해")),
        (460, 420, HARM, HARM_BG, t("Rate severity, 0 to 5", "심각도를 매긴다 (0~5)"), t("The worst case that could|reasonably be foreseen", "예견할 수 있는|최악의 경우로")),
        (60, 420, DO, DO_BG, t("A person approves", "사람이 확인한다"), t("AI may suggest a code,|but must give a reason", "AI는 이유를 붙여|제안만 한다")),
    )
    nums = (1, 2, 4, 5, 6)
    for n, (x, y, color, bg, head, body) in zip(nums, steps):
        f.box(x, y, 340, 190, bg, color)
        f.text(x + 24, y + 48, n, 28, color, True)
        f.text(x + 56, y + 47, head, 25, INK, True)
        f.text(x + 24, y + 104, body, 22, INK)
    f.box(860, 130, 340, 190, "#FFFFFF", CAUSE, dash=True)
    f.text(884, 178, 3, 28, CAUSE, True)
    f.text(916, 177, t("Is it a person code?", "사람 코드인가?"), 25, INK, True)
    f.text(884, 234, t("Then add a management|code (HF.M) beside it", "그렇다면 관리 코드(HF.M)를|함께 붙인다"), 22)
    f.arrow((408, 225), (452, 225))
    f.arrow((808, 225), (852, 225))
    f.arrow((1030, 328), (1030, 412))
    f.arrow((852, 515), (808, 515))
    f.arrow((452, 515), (408, 515))
    f.text(60, 665, t("Step 3 is why an investigation never ends at “the user was careless”.",
                      "3번은 조사를 “사용자 부주의”로 끝내지 않으려고 둔 단계입니다."), 22, MUTED)
    return f


def in_use(t, lang):
    f = Figure(
        t("From scattered reports to action", "사고 정보를 모아 할 일을 찾는다"),
        t("The right-hand column shows what the results can point to. It is not a record of completed measures.",
          "오른쪽은 분류 결과로 찾을 수 있는 할 일이며, 이미 시행한 조치 목록이 아닙니다."),
    )
    for x, w, label in ((60, 340, t("Collect", "모은다")), (500, 280, t("Code and count", "분류하고 센다")), (880, 340, t("Act", "고친다"))):
        f.text(x + w / 2, 145, label, 28, INK, True, "middle")
    on, plan = t("In use", "적용"), t("Planned", "예정")
    sources = (
        (t("Overseas recalls", "해외 리콜정보"), on),
        (t("Early signs of accidents,|e.g. social media", "SNS 등 소비자|사고징후"), on),
        (t("Accidents reported to|an AI call centre", "AI 콜센터|접수 사고"), plan),
    )
    for i, (label, state) in enumerate(sources):
        y = 175 + i * 160
        f.box(60, y, 340, 135, PALE if state == on else "#FFFFFF", INK if state == on else MUTED, dash=state != on)
        f.text(84, y + 42, label, 24, INK, True)
        f.text(84, y + 114, state, 21, DO if state == on else MUTED, True)
        f.arrow((412, y + 67), (488, y + 67))
    f.box(500, 175, 280, 455, "#FFFFFF", INK)
    f.box(530, 205, 220, 100, CAUSE_BG, CAUSE)
    f.text(640, 265, t("Cause", "원인"), 30, CAUSE, True, "middle")
    f.text(640, 350, "×", 40, INK, True, "middle")
    f.box(530, 375, 220, 100, HARM_BG, HARM)
    f.text(640, 435, t("Harm", "피해"), 30, HARM, True, "middle")
    f.text(640, 535, t("Which cause leads|to which harm,|and how often?", "어떤 원인이|어떤 피해로,|얼마나 자주?"), 23, INK, False, "middle")
    acts = (
        t("Fix the product", "제품을 고친다"),
        t("Write or amend a standard", "안전기준을 만들거나 고친다"),
        t("Improve warnings", "경고와 설명을 고친다"),
        t("Stop illegal sales", "불법제품을 막는다"),
    )
    for i, label in enumerate(acts):
        y = 175 + i * 119
        f.box(880, y, 340, 98, DO_BG, DO)
        f.text(1050, y + 58, label, 23, DO, True, "middle")
        f.arrow((792, y + 49), (868, y + 49))
    return f


def history(t, lang):
    f = Figure(
        t("How the cause codes grew", "원인 코드는 이렇게 늘었다"),
        t("Bars show the number of cause codes. All versions are from 2026.", "막대는 원인 코드 개수입니다. 모두 2026년 버전입니다."),
    )
    rows = (
        ("0.2", t("23 Feb", "2.23"), 17, t("Cause and harm|become two lists", "원인과 피해를|두 목록으로")),
        ("0.3", t("24 Feb", "2.24"), 21, t("Chemical and|water hazards", "화학물질,|물놀이 제품")),
        ("0.4", t("27 Feb", "2.27"), 30, t("Rebuilt on|M-SHEL", "M-SHEL로|재설계")),
        ("0.9", t("4 Mar", "3.4"), 46, t("Software, state|of standards", "소프트웨어,|기준의 상태")),
        ("0.9.2", t("Mar", "3월"), 50, t("“Seller” split|into five", "“판매자”를|다섯으로")),
        ("0.9.7", t("27 Apr", "4.27"), len(HF), t("Current|version", "현재 버전")),
    )
    base = 500
    f.parts.append(f'<path d="M60 {base}H1220" stroke="{LINE}" stroke-width="2"/>')
    for i, (ver, date, n, why) in enumerate(rows):
        x, h = 60 + i * 197, n * 6.4
        f.parts.append(f'<rect x="{x + 30}" y="{base - h:.0f}" width="115" height="{h:.0f}" rx="4" fill="{CAUSE}"/>')
        f.text(x + 87, base - h - 14, n, 30, INK, True, "middle")
        f.text(x + 87, base + 38, f"v{ver}", 25, INK, True, "middle")
        f.text(x + 87, base + 68, date, 20, MUTED, False, "middle")
        f.text(x + 87, base + 108, why, 21, INK, False, "middle")
    return f


def cross_table(t, lang):
    f = Figure(
        t("What the pair lets you see", "원인과 피해를 함께 세면"),
        t(f"Main cause and main harm of {len(CASES)} hand-picked US recalls. An illustration, not statistics.",
          f"미국 공개 리콜 {len(CASES)}건의 주 원인과 주 피해입니다. 직접 고른 예시이며 통계가 아닙니다."),
    )
    cols = (
        ("THERMAL", t("Fire,|burns", "화재|화상")), ("ELECTRIC", t("Shock", "감전")),
        ("MECHANICAL", t("Injury,|falls", "상해|낙상")), ("ASPHYX", t("Choking,|drowning", "질식|익사")),
        ("CHEMICAL", t("Poison,|pollution", "중독|환경")), ("BODY", t("Death,|senses", "사망|감각")),
    )
    rows = (
        ("H.ELEC", t("Product: electrical", "제품: 전기")), ("H.PHY", t("Product: physical", "제품: 물리")),
        ("H.CHEM", t("Product: chemical", "제품: 화학")), ("S", t("Standards, information", "기준·안전정보")),
        ("M", t("Management, design", "관리·설계")), ("UNKNOWN", t("No code fits", "맞는 코드 없음")),
    )
    cells = Counter()
    for r in CASES:
        p = r["hf_primary"].split(".")
        cells[".".join(p[1:3]) if p[1] == "H" else p[1], r["dt_codes"].split(";")[0].split(".")[1]] += 1
    shown = sum(cells[a, b] for a, _ in rows for b, _ in cols)
    assert shown == len(CASES), "a recall falls outside the drawn rows and columns"
    shades = {0: "#FFFFFF", 1: "#D6E4F5", 2: "#93B9E4", 3: "#4C86C8", 4: CAUSE}
    f.text(60, 195, t("Main cause", "주 원인"), 22, CAUSE, True)
    f.text(1220, 118, t("Main harm", "주 피해"), 22, HARM, True, "end")
    for j, (_, label) in enumerate(cols):
        f.text(445 + j * 140, 160, label, 21, INK, True, "middle")
    for i, (a, label) in enumerate(rows):
        y = 212 + i * 73
        f.text(60, y + 43, label, 23)
        for j, (b, _) in enumerate(cols):
            n = cells[a, b]
            f.box(380 + j * 140, y, 130, 63, shades[min(n, 4)], LINE, 6)
            if n:
                f.text(445 + j * 140, y + 42, n, 28, "#FFFFFF" if n > 2 else INK, True, "middle")
    return f


def severity(t, lang):
    f = Figure(
        t("Why death has its own level", "사망을 따로 둔 이유"),
        t("Levels are matched by meaning. The match is this project's own reading, not an official table.",
          "뜻이 비슷한 단계끼리 나란히 놓았습니다. 공식 대조표가 아니라 이 프로젝트의 해석입니다."),
    )
    heads = ((60, "EU 2024/3173"), (460, t("Japan, METI handbook", "일본 METI 핸드북")), (860, "PHICS"))
    for x, label in heads:
        f.text(x + 170, 135, label, 26, INK, True, "middle")
    top, h = 160, 80
    both = t("Death and|permanent disability", "사망과 영구장애")
    names = [t("Serious", "중증"), t("Moderate", "보통"), t("Slight", "경미")]
    for x, tag in ((60, "4"), (460, "IV")):
        f.box(x, top, 340, 2 * h - 10, HARM_BG, HARM)
        f.text(x + 24, top + 85, tag, 30, HARM, True)
        f.text(x + 80, top + (66 if "|" in both else 83), both, 23)
        for i, (name, n) in enumerate(zip(names, ("3", "2", "1") if tag == "4" else ("III", "II", "I"))):
            y = top + (i + 2) * h
            f.box(x, y, 340, h - 10, PALE)
            f.text(x + 24, y + 45, n, 28, INK, True)
            f.text(x + 80, y + 44, name, 23)
    f.box(460, top + 5 * h, 340, h - 10, PALE)
    f.text(484, top + 5 * h + 45, "0", 28, INK, True)
    f.text(540, top + 5 * h + 44, t("No harm", "무상해"), 23)
    own = [t("Death", "사망"), t("Life-threatening,|permanent disability", "생명 위협·영구장애")] + names + [t("Negligible, near miss", "무시 가능·아차사고")]
    for i, name in enumerate(own):
        y = top + i * h
        hot = i < 2
        f.box(860, y, 360, h - 10, HARM if i == 0 else HARM_BG if hot else PALE, HARM if hot else LINE)
        f.text(884, y + 45, 5 - i, 28, "#FFFFFF" if i == 0 else HARM if hot else INK, True)
        f.text(940, y + (30 if "|" in name else 44), name, 21 if "|" in name else 23, "#FFFFFF" if i == 0 else INK, i == 0)
    return f


def plan_overview(t, lang):
    f = Figure(
        t("v0.9.8: fifteen corrections in four groups", "v0.9.8에서 고칠 15건, 네 묶음"),
        t("The 50 cause codes and 16 harm codes do not change.", "원인 코드 50개와 피해 코드 16개는 바뀌지 않습니다."),
    )
    for x, w, label in ((60, 440, t("What is wrong", "무엇이 문제인가")), (560, 290, t("Now", "지금")), (930, 290, t("After", "고친 뒤"))):
        f.text(x + w / 2, 135, label, 24, MUTED, True, "middle")
    rows = (
        (4, t("Wrong place cited", "인용한 위치나 문서 이름"), "1, 2, 3, 8", t("ISO 5665, 3.4", "ISO 5665 3.4항"), t("3.1 and 3.17", "3.1항과 3.17항")),
        (6, t("Source does not say it", "원문에서 확인되지 않는 근거"), "4, 5, 6, 7, 10, 11", t("“ISO 5665 severity”", "“ISO 5665 심각도”"), t("“Severity (0 to 5)”", "“심각도(0~5)”")),
        (1, t("Name misspelled", "이름 표기"), "9", "M-SHELL", "M-SHEL"),
        (4, t("Text contradicts itself", "문서 안에서 서로 다름"), "12, 13, 14, 15", t("“30 HF codes”", "“HF 코드 30개”"), t("50 codes", "50개")),
    )
    for i, (n, name, items, now, after) in enumerate(rows):
        y = 155 + i * 124
        f.box(60, y, 440, 106, PALE)
        f.text(105, y + 66, n, 40, INK, True, "middle")
        f.text(150, y + 46, name, 23, INK, True)
        f.text(150, y + 80, t(f"No. {items}", f"{items}번"), 20, MUTED)
        f.box(560, y, 290, 106)
        f.text(705, y + 62, now, 24, INK, False, "middle")
        f.box(930, y, 290, 106, DO_BG, DO)
        f.text(1075, y + 62, after, 24, DO, True, "middle")
        f.arrow((862, y + 53), (918, y + 53))
    return f


def plan_decisions(t, lang):
    f = Figure(t("Three decisions to make first", "먼저 정할 세 가지"))
    cards = (
        (t("Highest severity|for strangulation?", "목 조임의|최고 심각도는?"),
         t("One table says 5,|another says 4", "한 표에는 5,|다른 표에는 4"),
         t("Use 5 in both", "둘 다 5로 맞춘다"),
         t("With 4, the code table|has to change too", "4로 맞추면|코드표도 고쳐야 한다")),
        (t("Add a table of severity|by body part?", "부위별 심각도 표를|만들까?"),
         t("The text points to a|table that is not there", "규격서가 없는 표를|보라고 한다"),
         t("Add it as Annex K", "부록 K로 만든다"),
         t("Remove the reference|and leave it to v1.0", "참조 문장을 지우고|v1.0으로 미룬다")),
        (t("Rename the|database columns?", "DB 열 이름을|바꿀까?"),
         t("iso5665_severity looks|like an ISO scale", "iso5665_severity라서|ISO 척도로 보인다"),
         t("Keep, and explain", "두고 설명을 단다"),
         t("Rename, and check every|system that uses them", "이름을 바꾸고, 쓰는|시스템도 점검한다")),
    )
    for i, (q, now, pick, other) in enumerate(cards):
        x = 60 + i * 395
        f.box(x, 115, 370, 540)
        f.text(x + 24, 160, i + 1, 32, INK, True)
        f.text(x + 60, 158, q, 24, INK, True)
        f.text(x + 24, 255, t("Now", "지금"), 20, MUTED, True)
        f.text(x + 24, 288, now, 23)
        f.box(x + 16, 355, 338, 104, DO_BG, DO)
        f.text(x + 34, 390, t("Proposal", "제안"), 20, DO, True)
        f.text(x + 34, 430, pick, 26, DO, True)
        f.text(x + 24, 515, t("The other way", "다르게 정하면"), 20, MUTED, True)
        f.text(x + 24, 548, other, 23)
    return f


def plan_steps(t, lang):
    f = Figure(
        t("How v0.9.8 will be made", "v0.9.8 작업 순서"),
        t("Work has not started. It begins once step 1 is settled.", "아직 시작하지 않았습니다. 1번을 정하면 시작합니다."),
    )
    steps = (
        (t("Decide", "정한다"), t("Three|questions", "세 가지|질문")),
        (t("Correct", "고친다"), t("Items|1 to 14", "1번부터|14번까지")),
        (t("Add", "만든다"), t("Annex K,|item 15", "부록 K와|15번")),
        (t("Check", "확인한다"), t("Against the|sources", "원문과|다시 대조")),
        (t("Publish", "공개한다"), t("Version|number too", "버전 표기도|함께 변경")),
    )
    for i, (head, body) in enumerate(steps):
        x = 60 + i * 240
        f.box(x, 130, 200, 190, DO_BG if i else "#FFFFFF", DO, dash=i == 0)
        f.text(x + 20, 176, i + 1, 28, DO, True)
        f.text(x + 50, 175, head, 26, INK, True)
        f.text(x + 20, 232, body, 23)
        if i:
            f.arrow((x - 34, 225), (x - 8, 225))
    f.text(60, 405, t("Where it fits", "버전별로 하는 일"), 28, INK, True)
    versions = (
        ("v0.9.7", t("Published", "공개됨"), t("Errors are listed", "알려진 오류를 함께 공개")),
        ("v0.9.8", t("Later", "나중에"), t("Text only, same codes", "문서만 수정, 코드는 그대로")),
        ("v1.0", t("After that", "그다음"), t("New codes and caps", "코드 추가, 심각도 상한 조정")),
    )
    for i, (ver, state, body) in enumerate(versions):
        x = 60 + i * 400
        f.box(x, 440, 360, 170, PALE if i == 0 else "#FFFFFF", INK if i == 0 else MUTED, dash=i > 0)
        f.text(x + 24, 492, ver, 30, INK, True)
        f.text(x + 336, 490, state, 21, MUTED, True, "end")
        f.text(x + 24, 555, body, 23)
        if i:
            f.arrow((x - 34, 525), (x - 8, 525))
    return f


FIGURES = {
    "01-concept": concept,
    "02-why-two-codes": why_two,
    "03-code-map": code_map,
    "04-how-to-code": how_to_code,
    "05-from-reports-to-action": in_use,
    "06-cross-table": cross_table,
    "07-severity": severity,
    "08-history": history,
    "09-plan-overview": plan_overview,
    "10-plan-decisions": plan_decisions,
    "11-plan-steps": plan_steps,
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in FIGURES.items():
        draw(lambda en, ko: en, "en").save(name, "en")
        draw(lambda en, ko: ko, "ko").save(name, "ko")
    print(f"{len(FIGURES) * 2} figures written to {OUT.relative_to(ROOT)}")
