#!/usr/bin/env python3
"""
Generate the four-panel summary figure figures/track_b_qecc_records.png
from catalog/summary_740.csv and catalog/ranks.txt.
"""

import csv
import os
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator
import numpy as np
from PIL import Image


REPO_ROOT = Path(__file__).resolve().parents[1]


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def main():
    csv_path = REPO_ROOT / "catalog" / "summary_740.csv"
    ranks_path = REPO_ROOT / "catalog" / "ranks.txt"
    dest = REPO_ROOT / "figures" / "track_b_qecc_records.png"

    with open(csv_path, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    require(len(rows) == 740, f"Expected 740 rows in summary_740.csv, got {len(rows)}")

    data = []
    for r in rows:
        data.append({
            "q": int(r["q"]),
            "n": int(r["n"]),
            "k": int(r["k"]),
            "d": int(r["d"]),
            "gain": int(r["gain"]),
            "direct": "(direct)" in r["construction"],
            "mA": r["master_subcode_ancilla"] == "true",
            "mB": r["master_full_ketkar"] == "true",
            "unb4": r["unbeaten_2024_2026_preprints"] == "true",
            "unbW": r["unmatched_wider_2026_public"] == "true",
        })

    tot_unb4 = sum(1 for d in data if d["unb4"])
    tot_unbW = sum(1 for d in data if d["unbW"])
    tot_unbW_direct = sum(1 for d in data if d["unbW"] and d["direct"])
    tot_mA = sum(1 for d in data if d["mA"])
    tot_mB = sum(1 for d in data if d["mB"])
    require(tot_unb4 == 672, f"Expected 672 unmatched vs 4 cited papers, got {tot_unb4}")
    require(tot_unbW == 559 and tot_unbW_direct == 238, f"Expected 559 (238 direct) wider unmatched, got {tot_unbW} ({tot_unbW_direct})")
    require(tot_mA == 313 and tot_mB == 291, f"Expected 313/291 masters, got {tot_mA}/{tot_mB}")

    ink = "#102c42"
    soft = "#495f70"
    line = "#d9e2e8"
    teal = "#087f79"
    blue = "#235c93"
    slate = "#3b768c"
    amber = "#b75319"
    violet = "#684886"

    mpl.rcParams.update({
        "font.family": "DejaVu Sans",
        "text.color": ink,
        "axes.labelcolor": soft,
        "xtick.color": soft,
        "ytick.color": soft,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
        "axes.unicode_minus": False,
        "font.size": 10,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 9,
        "axes.labelsize": 10,
        "axes.titleweight": "bold",
        "axes.titlecolor": ink,
        "axes.titlelocation": "left",
        "axes.titlepad": 9,
        "axes.titlesize": 11,
        "mathtext.fontset": "dejavusans",
    })

    fig = plt.figure(figsize=(16, 11.7), facecolor="white")

    def text(x, y, s, size=10, c=ink, bold=False, ha="left"):
        return fig.text(
            x, y, s, fontsize=size, color=c,
            weight="bold" if bold else "normal", va="center", ha=ha,
        )

    def rule(x, y, w, h=0.001, c=line):
        fig.add_artist(Rectangle((x, y), w, h, transform=fig.transFigure, color=c, linewidth=0))

    def panel(x, y, letter, title):
        text(x, y, letter, 15, teal, True)
        text(x + 0.027, y, title, 14, ink, True)

    def axis(box):
        ax = fig.add_axes(box, facecolor="#f5f8fa")
        ax.tick_params(length=0, pad=5)
        ax.grid(color="#dfe7ec", lw=0.55)
        ax.set_axisbelow(True)
        return ax

    # Header
    text(0.037, 0.958, "Quantum stabilizer codes across four fields", 22, ink, True)
    text(
        0.037,
        0.924,
        "740 certified codetables.de gains (2026-12-29); 672 vs. 4 cited papers; <= 559 vs. wider 2026 repos",
        11.0,
        soft,
    )
    text(0.963, 0.958, "740 codetables.de cells", 19, teal, True, "right")
    text(0.963, 0.924, "<= 559 unmatched (238 direct)  |  313 / 291 masters", 10.5, soft, False, "right")
    rule(0.037, 0.897, 0.926, 0.0015, ink)
    rule(0.499, 0.066, 0.0009, 0.81)
    rule(0.037, 0.481, 0.926)

    panel(0.037, 0.858, "A", "Catalog hierarchy and literature status")
    panel(0.521, 0.858, "B", "Quaternary and quinary frontiers")
    panel(0.037, 0.444, "C", "Binary and ternary frontiers")
    panel(0.521, 0.444, "D", "Frobenius savings in the moment checks")

    # Panel A left: Hierarchy bar chart (740 -> 672 -> 559 -> 313 -> 291)
    ax_a = fig.add_axes([0.041, 0.598, 0.178, 0.175])
    ax_a.set_ylim(0, 860)
    ax_a.set_xlim(-0.55, 4.55)
    ax_a.set_yticks([])
    ax_a.tick_params(length=0, pad=4, labelsize=7.8)
    ax_a.set_xticks(
        [0, 1, 2, 3, 4],
        ["Table\ncells", "vs. 4\npapers", "Wider\n2026*", "Masters\n(S+A)", "Masters\n(Full)"],
    )
    vals_a = [740, tot_unb4, tot_unbW, tot_mA, tot_mB]
    cols_a = [blue, slate, teal, violet, amber]
    for j, (v, col) in enumerate(zip(vals_a, cols_a)):
        ax_a.bar(j, v, width=0.60, color=col)
        lbl = f"<= {v}" if j == 2 else str(v)
        ax_a.text(j, v + 24, lbl, ha="center", weight="bold", fontsize=9.2, color=ink)
    text(0.041, 0.802, "Catalog reduction counts", 11, ink, True)

    # Panel A right: Per-field breakdown table
    text(0.233, 0.802, "Breakdown by field", 11, ink, True)
    cols_x = [0.233, 0.289, 0.326, 0.363, 0.402, 0.439, 0.486]
    headers = ["Field", "Dir.", "Prop.", "Total", "4-pap.", "Wider*", "Masters"]
    for x, s in zip(cols_x, headers):
        text(x, 0.763, s, 8.3, soft, True, "left" if s == "Field" else "right")

    for i, q_opt in enumerate([2, 3, 4, 5, None]):
        y = 0.727 - 0.039 * i
        sub = data if q_opt is None else [d for d in data if d["q"] == q_opt]
        d_cnt = sum(1 for d in sub if d["direct"])
        p_cnt = len(sub) - d_cnt
        t_cnt = len(sub)
        u4_cnt = sum(1 for d in sub if d["unb4"])
        uW_cnt = sum(1 for d in sub if d["unbW"])
        mA_cnt = sum(1 for d in sub if d["mA"])
        mB_cnt = sum(1 for d in sub if d["mB"])
        label = "All" if q_opt is None else f"q = {q_opt}"
        vals_row = [label, str(d_cnt), str(p_cnt), str(t_cnt), str(u4_cnt), str(uW_cnt), f"{mA_cnt}/{mB_cnt}"]
        for x, s in zip(cols_x, vals_row):
            is_bold = (i == 4) or (x == cols_x[3]) or (x == cols_x[5])
            text(x, y, s, 8.6, ink, is_bold, "left" if x == cols_x[0] else "right")
        if i < 4:
            bar_w = 0.253
            rule(0.233, y - 0.014, bar_w, 0.003, "#ecf1f4")
            rule(0.233, y - 0.014, bar_w * d_cnt / 333.0, 0.003, teal)
            rule(0.233 + bar_w * d_cnt / 333.0, y - 0.014, bar_w * p_cnt / 333.0, 0.003, blue)

    text(
        0.037,
        0.537,
        "Masters: subcode+ancilla (313) / Ketkar Lemmas 69-71 & Bag Prop. 4.10 (291). *Wider 2026 count is a ceiling (<= 559).",
        8.0,
        soft,
    )
    text(
        0.037,
        0.514,
        "Overlaps: 68 in 4 cited papers (q=2: 20, q=3: 8, q=4: 9, q=5: 31) + 113 wider 2026 repos (181 total); 369 sub, 6 punc, 58 anc.",
        8.0,
        soft,
    )

    # Panel B & C shared discrete distance palette
    palette = plt.get_cmap("turbo")(np.linspace(0.035, 0.955, 15))
    palette[7, :3] *= 0.88
    cmap = ListedColormap(palette)
    norm = BoundaryNorm(np.arange(4.5, 20), 15)

    def frontier(q, box, xlim, ylim, xt, yt, title):
        ax = axis(box)
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.set_xticks(xt)
        ax.set_yticks(yt)
        ax.set_xlabel("Length n")
        ax.set_ylabel("Logical dimension k")
        ax.set_title(title)
        for o in data:
            if o["q"] != q:
                continue
            ax.add_patch(Rectangle((o["n"] - 0.465, o["k"] - 0.465), 0.93, 0.93, color=cmap(norm(o["d"])), ec="none"))
        return ax

    frontier(4, [0.558, 0.604, 0.179, 0.184], (52, 102), (22, 71), [55, 65, 75, 85, 95, 100], [25, 35, 45, 55, 65], r"$q=4$   $S_{64}$ and $S_{128}$")
    frontier(5, [0.788, 0.604, 0.175, 0.184], (65, 102), (37, 82), [67, 75, 85, 95, 100], [40, 50, 60, 70, 80], r"$q=5$   $S_{125}$")
    text(0.539, 0.524, "Exact d", 10, ink, True)
    for i in range(15):
        x = 0.595 + i * 0.0245
        rule(x, 0.516, 0.0236, 0.017, palette[i])
        text(x + 0.0118, 0.5245, str(i + 5), 9, "white" if i < 4 or i > 11 else ink, True, "center")

    # Panel C: Binary and ternary frontiers (with explicit schematic note for d=7 excluded box)
    b = frontier(2, [0.073, 0.175, 0.174, 0.190], (243, 257), (217, 230.2), [244, 247, 250, 253, 256], [218, 221, 224, 227], r"$q=2$   Distance 5")
    b.add_patch(Rectangle((251.5, 228.0), 4, 1.4, facecolor="#faeee2", edgecolor=amber, hatch="////", linewidth=0.8))
    b.text(250.95, 228.68, "d = 7 excluded\n(schematic)", color=amber, ha="right", va="center", fontsize=7.6, weight="bold")
    frontier(3, [0.299, 0.175, 0.172, 0.190], (73, 102), (40, 62), [75, 80, 85, 90, 95, 100], [42, 46, 50, 54, 58, 62], r"$q=3$   GF(81) and paired sites")

    text(0.048, 0.095, "Schematic box only: d = 7, n = 252-255 binary codes lie near k = 213-216 (published separately in", 8.8, soft)
    text(0.048, 0.074, "waydelyle/qecc-stabilizer-records-255). Each colored tile is one improved (n, k) cell; colors follow Panel B.", 8.8, soft)

    # Panel D: Moment ranks on full supports
    ranks = {}
    for s in ranks_path.read_text(encoding="utf-8").splitlines():
        name, d_str, r_str, *_ = s.split()
        ranks.setdefault(name, {})[int(d_str)] = int(r_str)

    for j, (q, keys, hi) in enumerate([(3, ["F81"], 13), (4, ["S64", "S128"], 19), (5, ["S125"], 16)]):
        ax = axis([0.554 + 0.147 * j, 0.175, 0.113, 0.190])
        ax.set_title(f"q = {q}")
        ax.set_xlabel("Design distance d")
        if j == 0:
            ax.set_ylabel("GF(q) checks")
        ds = np.arange(5 if j != 2 else 7, hi + 1)
        ax.plot(ds, 4 * (ds - 1), color=soft, ls="--", lw=1.5)
        for name in keys:
            x = np.array([i for i in ds if i in ranks[name] and (name != "S64" or i <= 14)])
            y = np.array([ranks[name][i] for i in x])
            ax.plot(x, y, color=violet if name == "S64" else teal, lw=1.55, marker="o", ms=3)
        if j == 0:
            ax.scatter(13, 48, color=amber, marker="D", s=24, zorder=4)
        ax.set_xticks([[5, 7, 9, 11, 13], [5, 8, 11, 14, 17, 19], [7, 9, 11, 13, 16]][j])
        ax.set_ylim([(9, 52), (9, 76), (15, 64)][j])
        ax.yaxis.set_major_locator(MaxNLocator(5, integer=True))

    fig.legend(
        handles=[
            Line2D([], [], ls="--", lw=1.5, color=soft, label="4(d - 1)"),
            Line2D([], [], marker="o", ms=4, lw=1.5, color=teal, label="GF(81), S128, S125"),
            Line2D([], [], marker="o", ms=4, lw=1.5, color=violet, label="S64"),
            Line2D([], [], marker="D", ms=4, lw=0, color=amber, label="Paired sites"),
        ],
        loc="center left",
        bbox_to_anchor=(0.526, 0.095),
        frameon=False,
        ncol=4,
        columnspacing=1.35,
        handlelength=1.65,
        fontsize=9,
    )
    text(0.538, 0.072, "Ranks use full supports before subcodes or ancillas. Paired ternary sites use all 48 checks.", 8.9, soft)

    rule(0.037, 0.047, 0.926)
    text(0.037, 0.025, "Baseline: codetables.de (2026-12-29)   |   737 gains of +1, 3 gains of +2 (q = 4, d = 19)", 8.6, soft, True)
    text(0.963, 0.025, "682 pure codes   |   58 degenerate extensions   |   0 duplicate cells", 8.8, soft, False, "right")

    # Enforce zero em/en dashes in all text elements
    for txt_obj in fig.findobj(mpl.text.Text):
        t = txt_obj.get_text()
        require("\u2013" not in t and "\u2014" not in t, f"Forbidden dash in figure text: {t!r}")

    # Render crisp PNG and optimize cleanly to <= 150 KB via 128-color indexed palette
    raw_tmp = dest.with_suffix(".raw.png")
    fig.savefig(raw_tmp, dpi=150, facecolor="white")
    plt.close(fig)

    with Image.open(raw_tmp) as im:
        rgb = im.convert("RGB")
        pal = rgb.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        pal.save(dest, format="PNG", optimize=True, compress_level=9)
    raw_tmp.unlink()

    size_bytes = os.path.getsize(dest)
    with Image.open(dest) as check_im:
        print(f"Saved {dest} ({check_im.size[0]}x{check_im.size[1]}, {size_bytes} bytes = {size_bytes / 1024:.1f} KB)")
    require(size_bytes <= 150 * 1024, f"PNG exceeds 150 KB: {size_bytes} bytes")


if __name__ == "__main__":
    main()
