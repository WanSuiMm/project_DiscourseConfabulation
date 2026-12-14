"""Draw the two prompt comparisons from the published counts and CIs."""
import argparse
import csv
from pathlib import Path
from xml.sax.saxutils import escape

here = Path(__file__).resolve().parent
palette = ("#006D71", "#AD4918")
ink = "#172D40"
muted = "#506576"


def select():
    out = {}
    for panel in ("core", "secondary"):
        with (here / (panel + ".tsv")).open(encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if (r["contrast"] in ("warn-base", "audit-base") and r["model"] == "all"
                        and r["order"] == "P1" and r["opening"] == "all"):
                    key = (r["subset"], r["event"], r["contrast"])
                    if key in out:
                        raise ValueError(key)
                    out[key] = r
    return out


def draw():
    points = select()
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="814" viewBox="0 0 1140 814" role="img" aria-labelledby="title desc">',
           '<title id="title">Two prompts reduce errors in different ways</title>',
           '<desc id="desc">Under reversed presentation, an order warning shifts choices towards the later plan. Asking for the evolution and allowing uncertainty increases withholding. Whiskers show paired scenario intervals.</desc>',
           '<rect width="1140" height="814" fill="#ffffff"/>',
           '<g font-family="Arial, Helvetica, sans-serif" font-variant-numeric="tabular-nums">']

    def text(x, y, s, size=17, color=ink, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x1, y1, x2, y2, color, width=1):
        svg.append(f'<path d="M{x1:.2f} {y1} L{x2:.2f} {y2}" stroke="{color}" stroke-width="{width}" fill="none"/>')

    def marker(x, y, j):
        if j == 0:
            svg.append(f'<circle cx="{x:.2f}" cy="{y}" r="6.5" fill="{palette[0]}" stroke="white" stroke-width="1"/>')
        else:
            svg.append(f'<rect x="{x-5.7:.2f}" y="{y-5.7:.1f}" width="11.4" height="11.4" fill="{palette[1]}" stroke="white" stroke-width="1"/>')

    def scale(v):
        return 596 + v * 2.8

    text(32, 43, "Two prompts reduce errors in different ways", 30, ink, 700)
    text(32, 76, "Change from a natural summary, in percentage points   /   Reversed presentation   /   Four models", 18, muted)
    marker(40, 111, 0)
    text(57, 117, "Warn that display order may differ from chronology", 17, palette[0], 700)
    marker(559, 111, 1)
    text(577, 117, "Ask for the evolution and allow an uncertain answer", 17, palette[1], 700)
    line(32, 138, 1108, 138, "#BECBD2")
    for n in (-100, -50, 0, 50, 100):
        text(scale(n), 166, str(n) if n <= 0 else f"+{n}", 15, muted, 400, "middle")
    text(965, 166, "Warn", 16, palette[0], 700, "end")
    text(1092, 166, "Evolution + caveat", 14, palette[1], 700, "end")
    groups = [("RR", "Withdrawal", 54, 198), ("GR", "Reinstatement", 18, 426),
              ("UD", "Insufficient evidence", 18, 654)]
    for s, title, ncases, y in groups:
        svg.append(f'<rect x="24" y="{y-21}" width="1092" height="30" fill="#EFF4F6"/>')
        text(32, y, f"{title}   /   {s}", 18, ink, 700)
        text(1092, y, f"{ncases} scenarios", 16, muted, 400, "end")
        rows = [("withheld", "Withheld judgment")]
        if s != "UD":
            rows = [("A1", "Chose the earlier plan"), ("A2", "Chose the later plan")] + rows
        for v in (-100, -50, 0, 50, 100):
            line(scale(v), y+15, scale(v), y+len(rows)*62+9, "#8398A8" if v==0 else "#D8E2E7", 1.5 if v==0 else 1)
        for k, (outcome, label) in enumerate(rows):
            cy = y+46+62*k
            text(32, cy+6, label, 18)
            for j, effect in enumerate(("warn-base", "audit-base")):
                r = points[s, outcome, effect]
                pp, lo, hi = [float(r[f]) for f in ("pp", "lo", "hi")]
                py = cy + 9*(2*j-1)
                line(scale(lo), py, scale(hi), py, palette[j], 3)
                for v in (lo, hi):
                    line(scale(v), py-4, scale(v), py+4, palette[j], 2)
                marker(scale(pp), py, j)
                text((965,1092)[j], cy+6, f"{pp:+.1f}", 19, palette[j], 700, "end")
    line(32, 741, 1108, 741, "#BECBD2")
    text(32, 769, "Points show matched differences. Bars give pointwise 95% intervals from 10,000 resamples of whole scenarios.", 16, muted)
    text(32, 794, "Only direct single-plan choices count as choices here. Mixed and qualified answers remain in the denominator.", 16, muted)
    return "\n".join(svg + ["</g></svg>", ""]).encode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    f = here / "prompts.svg"
    result = draw()
    if f.exists() or args.verify:
        if f.read_bytes() != result:
            raise ValueError("Mismatch in prompts.svg")
    else:
        f.write_bytes(result)
