"""Core of ARA 1666 Botany Field Guide Builder — standard library only."""
import math

PORT = 16660
VERSION = "1.0.0"
KEYS = ['leaf_length_cm', 'flower_count', 'id_confidence_percent']
DEMO = [14, 6, 82]
METRIC_LABELS = ['Guide-entry score', 'Trait points from flowers', 'Confidence still missing (%)']


def clamp(x):
    return max(0.0, min(100.0, x))


def verdict(score):
    return "high" if score >= 70 else ("mid" if score >= 40 else "low")


def compute(a, b, c):
    guide = clamp(c * 0.7 + min(b, 10) * 2 + min(a, 30) / 3)
    return (guide, min(b, 10) * 10, 100 - c), guide


def analyze(data):
    vals = [float(data[k]) for k in KEYS]
    if any(not math.isfinite(v) for v in vals):
        raise ValueError("inputs must be finite numbers")
    if vals[1] <= 0:
        raise ValueError("flower_count must be positive")
    metrics, score = compute(*vals)
    score = round(score, 4)
    return {"agente": "ara1666", "input": {k: data[k] for k in KEYS},
            "metrics": [round(m, 4) for m in metrics], "score": score,
            "verdict": verdict(score)}


def demo_result():
    return analyze(dict(zip(KEYS, DEMO)))


def grafico_svg():
    r = demo_result()
    vals = list(r["metrics"]) + [r["score"]]
    labels = METRIC_LABELS + ["Score"]
    top = max([1.0] + [abs(v) for v in vals])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420" role="img">',
           '<rect width="760" height="420" rx="24" fill="#0b1120"/>',
           '<text x="36" y="52" font-family="sans-serif" font-size="28" font-weight="700" fill="#f1f5f9">ARA 1666 — Botany Field Guide Builder</text>']
    for i, v in enumerate(vals):
        y = 96 + i * 76
        w = abs(v) / top * 430
        out.append(f'<text x="36" y="{y + 22}" font-family="sans-serif" font-size="17" fill="#cbd5e1">{labels[i]}</text>')
        out.append(f'<rect x="36" y="{y + 30}" width="{w:.2f}" height="26" rx="13" fill="#fb923c"/>')
        out.append(f'<text x="{48 + w:.2f}" y="{y + 49}" font-family="sans-serif" font-size="17" font-weight="700" fill="#f1f5f9">{v:.2f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
