"""scores.json으로 본문 그래프 3장을 만든다. 표준 라이브러리와 로컬 Chrome만 쓴다."""
import json
import math
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
D = json.loads((HERE / "scores.json").read_text())
W = 720
INK, SUB, GRID = "#191919", "#5f5f5f", "#e4e4e4"
COLOR = {"o": "#257de0", "a": "#f47230", "g": "#00b894"}
MAKER = {"o": "OpenAI", "a": "앤트로픽", "g": "구글"}


def text(x, y, s, size=19, fill=INK, weight=400, anchor="start", halo=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {halo}>{s}</text>')


def line(x1, y1, x2, y2, color=GRID, width=1):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')


def legend(x, y):
    out = []
    for key in "oag":
        out.append(f'<circle cx="{x + 7}" cy="{y - 6}" r="7" fill="{COLOR[key]}"/>')
        out.append(text(x + 21, y, MAKER[key], 18, SUB))
        x += 120
    return "".join(out)


def save(name, height, body):
    html = (f'<meta charset="utf-8"><style>body{{margin:0;background:#fff}}'
            f'text{{font-family:"Pretendard","Apple SD Gothic Neo",sans-serif}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}">'
            f'<rect width="{W}" height="{height}" fill="#fff"/>{body}</svg>')
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "chart.html"
        page.write_text(html)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={tmp}/profile", "--force-device-scale-factor=2",
                        f"--window-size={W},{height}", f"--screenshot={ASSETS / name}",
                        page.as_uri()], check=True, capture_output=True)


def arena():
    panels = [("text", "일반 대화 (Text)", 1440, 1580, 40),
              ("webdev", "웹 개발 (WebDev)", 1720, 1980, 60),
              ("agent", "에이전트 작업 (Agent)", 1180, 1480, 60)]
    out = [text(24, 42, "AI 아레나 분야별 점수", 27, weight=700), legend(24, 78),
           text(24, 108, "비교하는 8개 모델만 표시. 가로선은 오차 범위, 눈금은 분야마다 다름", 18, SUB)]
    x0, x1, y = 300, 620, 156
    for key, title, lo, hi, step in panels:
        out.append(text(24, y, title, 22, weight=700))
        rows = D["arena"][key]["rows"]
        top, bottom = y + 16, y + 16 + 36 * len(rows)
        pos = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
        tick = math.ceil(lo / step) * step
        while tick <= hi:
            out.append(line(pos(tick), top, pos(tick), bottom))
            out.append(text(pos(tick), bottom + 21, f"{tick:,}", 16, SUB, anchor="middle"))
            tick += step
        for i, (model, setting, maker, rank, score, err, _) in enumerate(rows):
            cy = top + 18 + 36 * i
            out.append(text(24, cy + 6, f"{rank}위", 18, SUB))
            out.append(text(76, cy + 6, f'{model} <tspan fill="{SUB}" font-size="15">{setting}</tspan>', 19))
            out.append(line(pos(score - err), cy, pos(score + err), cy, COLOR[maker], 3))
            out.append(f'<circle cx="{pos(score):.1f}" cy="{cy}" r="7.5" fill="{COLOR[maker]}" stroke="#fff" stroke-width="2"/>')
            out.append(text(696, cy + 6, f"{score:,}", 19, weight=600, anchor="end"))
        y = bottom + 68
    out.append(text(24, y - 12, "자료: arena.ai, Text 12월 18일·WebDev와 Agent 12월 19일 집계", 16, SUB))
    save("arena-scores-20261220.png", int(y + 10), "".join(out))


def cost():
    x0, x1, y0, y1, h = 70, 690, 170, 520, 618
    pos_x = lambda v: x0 + math.log(v / 0.8) / math.log(50 / 0.8) * (x1 - x0)
    pos_y = lambda v: y1 - (v - 50) / 13 * (y1 - y0)
    out = [text(24, 42, "종합 점수와 작업당 평가 비용", 27, weight=700), legend(24, 78),
           text(24, 108, "왼쪽 위로 갈수록 점수가 높고 비용이 적게 듭니다.", 18, SUB)]
    out.append(text(24, y0 - 18, "종합 점수", 17, SUB))
    for v in (50, 54, 58, 62):
        out += [line(x0, pos_y(v), x1, pos_y(v)), text(x0 - 12, pos_y(v) + 6, v, 17, SUB, anchor="end")]
    for v in (1, 2, 5, 10, 20, 40):
        out.append(text(pos_x(v), y1 + 28, f"${v}", 17, SUB, anchor="middle"))
    out.append(text((x0 + x1) / 2, y1 + 56, "작업 하나를 처리하는 데 든 평균 비용 (로그 눈금)", 17, SUB, anchor="middle"))
    # 이름표가 겹치지 않도록 점마다 놓을 방향을 지정한다
    place = {"Claude Fable 5.2": (64, 36, "end"), "GPT-6.3 Astra": (-16, 6, "end"),
             "Gemini 4 Neon": (-16, 6, "end"), "Claude Opus 5.5": (16, 2, "start"),
             "Gemini 4 Carbon": (-4, -18, "middle"), "Gemini Helium": (-16, 6, "end"),
             "GPT-6.2 Sol": (0, 34, "middle"), "Claude Sonnet 5.5": (16, 6, "start")}
    for model, _, maker, score, usd, *_ in D["aa"]["rows"]:
        x, y = pos_x(usd), pos_y(score)
        dx, dy, anchor = place[model]
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{COLOR[maker]}" stroke="#fff" stroke-width="2"/>')
        out.append(text(x + dx, y + dy, f'{model} <tspan fill="{SUB}" font-size="16">${usd:.2f}</tspan>', 18, anchor=anchor,
                        halo='stroke="#fff" stroke-width="6" paint-order="stroke" stroke-linejoin="round"'))
    out.append(text(24, h - 10, "자료: Artificial Analysis Intelligence Index v5.1, 12월 20일 확인", 16, SUB))
    save("aa-score-cost-20261220.png", h, "".join(out))


def answers():
    parts = [("정답", "#6a4ce2", "#fff"), ("모른다고 하거나 일부만 답함", "#d4d4d4", INK), ("오답", "#ec4647", INK)]
    out = [text(24, 42, "지식 문항 3,000개에 답한 결과", 27, weight=700)]
    x = 24
    for name, color, _ in parts:
        out.append(f'<rect x="{x}" y="64" width="16" height="16" rx="4" fill="{color}"/>')
        out.append(text(x + 24, 79, name, 18, SUB))
        x += 24 + len(name) * 13.5 + 34
    rows = []
    for model, setting, _, _, _, _, acc, hall, _ in D["aa"]["rows"]:
        wrong = (1 - acc) * hall
        rows.append((wrong, model, [acc, 1 - acc - wrong, wrong]))
    x0, width, y = 206, 490, 112
    for _, model, shares in sorted(rows):
        out.append(text(24, y + 21, model, 19))
        x = x0
        for share, (_, color, ink) in zip(shares, parts):
            w = share * width
            out.append(f'<rect x="{x + 1:.1f}" y="{y}" width="{w - 2:.1f}" height="28" rx="4" fill="{color}"/>')
            if w > 38:
                out.append(text(x + 9, y + 20, f"{share * 100:.0f}%", 17, ink, 600))
            elif w > 20:
                out.append(text(x + w / 2, y + 20, f"{share * 100:.0f}", 15, ink, 600, "middle"))
            x += w
        y += 44
    out.append(text(24, y + 24, "자료: Artificial Analysis AA-Omniscience v1.1, 12월 20일 확인.", 16, SUB))
    out.append(text(24, y + 46, "공개된 정답률과 환각률로 전체 문항 대비 비율을 계산했습니다.", 16, SUB))
    save("answer-breakdown-20261220.png", y + 64, "".join(out))


arena()
cost()
answers()
