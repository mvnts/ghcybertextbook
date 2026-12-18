"""Generate the textbook's figures as vector PDFs in figures/.

Run from the repo root:  python3 figures/src/make_figures.py
Needs matplotlib and Graphviz (the `dot` command).
"""

import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent
SRC = Path(__file__).resolve().parent

INK = "#1F2933"
MUTED = "#6B7280"
NAVY = "#1F3A5F"
TEAL = "#2A7F8E"
SKY = "#DCE7F2"
SAND = "#F3E9D8"
RUST = "#B45309"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "text.color": INK,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "pdf.fonttype": 42,
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def gantt(name, rows, total, ticks, xlabel, colors):
    """rows: list of (label, start, end, note)."""
    fig, ax = plt.subplots(figsize=(7.2, 0.62 * len(rows) + 0.9))
    for i, (label, start, end, note) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.barh(y, end - start, left=start, height=0.58, color=colors[i],
                edgecolor="white", linewidth=1)
        ax.text(start + total * 0.015, y, note, va="center", ha="left", fontsize=8.5,
                color="white" if colors[i] in (NAVY, TEAL, RUST) else INK)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in reversed(rows)], fontsize=9.5)
    ax.set_xlim(0, total)
    ax.set_xticks(ticks)
    ax.set_xlabel(xlabel, fontsize=9)
    ax.grid(axis="x", color="#E5E7EB", linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    save(fig, name)


def round_timeline():
    rows = [
        ("Triage & README  (0-15)", 0, 15, ""),
        ("Forensics first  (15-45)", 15, 45, ""),
        ("Systematic hardening  (45-180)", 45, 180, "Check the Scoring Report every 15-20 min"),
        ("Cross-audit & Cisco check  (180-225)", 180, 225, ""),
        ("Final verification  (225-240)", 225, 240, ""),
    ]
    gantt("round-timeline", rows, 240, [0, 15, 45, 90, 135, 180, 225, 240],
          "Minutes into the 4-hour round",
          [MUTED, TEAL, NAVY, TEAL, MUTED])


def first_15():
    rows = [
        ("1. Map & snapshot  (0-3)", 0, 3, ""),
        ("2. Egress lockdown  (3-7)", 3, 7, ""),
        ("3. Credential reset & session purge  (5-12)", 5, 12, ""),
        ("4. Persistence sweep  (10-25)", 10, 25, "Keys, PAM, cron, services, tasks, WMI, web roots"),
    ]
    gantt("first-15-minutes", rows, 25, [0, 3, 5, 7, 10, 12, 15, 20, 25],
          "Minutes after the Red Team clock starts (phases overlap)",
          [MUTED, RUST, NAVY, TEAL])


def defense_in_depth():
    layers = [
        ("Monitoring", "auditing, logs", SAND),
        ("Network", "firewall, open ports", SKY),
        ("Host", "OS updates, services", "#C9D9EA"),
        ("Identity", "users, passwords, groups", "#A9C1DB"),
        ("Data", "file permissions, shares", NAVY),
    ]
    fig, ax = plt.subplots(figsize=(6.6, 4.3))
    cx, cy = 2.35, 2.15
    radii = [2.1, 1.7, 1.3, 0.9, 0.5]
    for (name, _, color), r in zip(layers, radii):
        ax.add_patch(Circle((cx, cy), r, facecolor=color, edgecolor="white", linewidth=2))
    for i, ((name, desc, color), r) in enumerate(zip(layers, radii)):
        inner = radii[i + 1] if i + 1 < len(radii) else 0
        ytxt = cy + (r + inner) / 2 if inner else cy
        ax.text(cx, ytxt, name, ha="center", va="center", fontsize=9.5,
                fontweight="bold", color="white" if color == NAVY else INK)
        # right-hand legend
        ly = 3.75 - i * 0.62
        ax.add_patch(FancyBboxPatch((4.75, ly - 0.17), 0.34, 0.34,
                                    boxstyle="round,pad=0.02", facecolor=color,
                                    edgecolor=MUTED, linewidth=0.5))
        ax.text(5.22, ly + 0.07, name, va="center", fontsize=9.5, fontweight="bold")
        ax.text(5.22, ly - 0.17, desc, va="center", fontsize=8.5, color=MUTED)
    ax.annotate("If one layer fails,\nthe next still stands",
                xy=(cx + 1.48, cy - 1.48), xytext=(4.75, 0.1), fontsize=8.5,
                color=RUST, arrowprops=dict(arrowstyle="->", color=RUST, lw=1))
    ax.set_xlim(0, 7.4)
    ax.set_ylim(0, 4.3)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "defense-in-depth")


def permission_anatomy():
    chars = list("-rw-r-----+")
    groups = [  # (start, end, label, value, color)
        (0, 1, "Type", "- = file", MUTED),
        (1, 4, "Owner (user)", "rw- = 4+2+0 = 6", NAVY),
        (4, 7, "Group", "r-- = 4+0+0 = 4", TEAL),
        (7, 10, "Others", "--- = 0", RUST),
        (10, 11, "ACL", "+ = extra entries", MUTED),
    ]
    w = 0.8
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    for i, c in enumerate(chars):
        color = next(g[4] for g in groups if g[0] <= i < g[1])
        ax.add_patch(FancyBboxPatch((i * w + 0.04, 2.0), w - 0.08, 0.8,
                                    boxstyle="round,pad=0,rounding_size=0.08",
                                    facecolor=color, edgecolor="none"))
        ax.text(i * w + w / 2, 2.4, c, ha="center", va="center", fontsize=20,
                family="DejaVu Sans Mono", color="white", fontweight="bold")
    for s_, e, label, value, color in groups:
        x1, x2 = s_ * w + 0.06, e * w - 0.06
        ax.plot([x1, x1, x2, x2], [1.86, 1.76, 1.76, 1.86], color=color, lw=1.2)
        mid = (x1 + x2) / 2
        ax.text(mid, 1.55, label, ha="center", va="top", fontsize=9, fontweight="bold", color=color)
        ax.text(mid, 1.18, value, ha="center", va="top", fontsize=8, color=INK)
    ax.text(11 * w + 0.3, 2.4, "= 640 + ACL", va="center", fontsize=13,
            fontweight="bold", family="DejaVu Sans Mono", color=INK)

    specials = [("rwsr-xr-x", "SUID (4000)"), ("rwxr-sr-x", "SGID (2000)"),
                ("rwxrwxrwt", "Sticky bit (1000)")]
    ax.text(0, 0.42, "Special bits replace an x:", fontsize=8.5, color=MUTED, va="center")
    for k, (pat, name) in enumerate(specials):
        x = 3.2 + k * 2.6
        ax.text(x, 0.42, pat, fontsize=9, family="DejaVu Sans Mono", va="center", color=INK)
        ax.text(x, 0.12, name, fontsize=8, va="center", color=MUTED)
    ax.set_xlim(-0.05, 11.2)
    ax.set_ylim(0, 2.9)
    ax.axis("off")
    save(fig, "linux-permissions")


def lockout_timeline():
    """Five bad passwords inside the reset window lock the account for the lockout duration."""
    fig, ax = plt.subplots(figsize=(7.2, 2.3))
    fails = [1, 3, 4.5, 6, 8]
    for i, t in enumerate(fails, 1):
        ax.plot(t, 1, marker="X", markersize=11, color=RUST, linestyle="none")
        ax.text(t, 1.32, f"fail {i}", ha="center", fontsize=8, color=INK)
    ax.annotate("", xy=(fails[0], 0.55), xytext=(fails[-1], 0.55),
                arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1))
    ax.text((fails[0] + fails[-1]) / 2, 0.3,
            "5 failures inside the 15-minute reset window", ha="center", fontsize=8.5, color=MUTED)
    ax.barh(1, 15, left=8.3, height=0.42, color=NAVY)
    ax.text(15.8, 1, "Locked for the lockout duration (30 min)", ha="center", va="center",
            fontsize=8.5, color="white")
    ax.text(24.2, 1, "Unlocks\nautomatically", va="center", fontsize=8.5, color=TEAL)
    ax.set_xlim(0, 28)
    ax.set_ylim(0, 1.7)
    ax.set_yticks([])
    ax.set_xticks([0, 5, 10, 15, 20, 25])
    ax.set_xticklabels(["0", "5", "10", "15", "20", "25+"])
    ax.set_xlabel("Minutes (lockout bar not to scale)", fontsize=8.5)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    save(fig, "account-lockout")


def graphviz(name):
    subprocess.run(["dot", "-Tpdf", str(SRC / f"{name}.dot"), "-o", str(OUT / f"{name}.pdf")],
                   check=True)


if __name__ == "__main__":
    round_timeline()
    first_15()
    defense_in_depth()
    permission_anatomy()
    graphviz("decode-decision-tree")
    graphviz("service-triage")
    graphviz("windows-account-audit")
    graphviz("uac-tokens")
    graphviz("share-ntfs-access")
    graphviz("windows-policy-layers")
    graphviz("windows-event-trail")
    lockout_timeline()
    print("Figures written to", OUT)
