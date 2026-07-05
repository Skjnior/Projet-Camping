#!/usr/bin/env python3
"""Generate professional CAD-style technical drawings for Camping Guinée project."""

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon, Circle, FancyArrowPatch, Wedge
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "docs" / "schemas"
OUT.mkdir(parents=True, exist_ok=True)

# CAD-style constants
WALL = "#1a1a1a"
WALL_FILL = "#e8e8e8"
DIM = "#0066cc"
GRID = "#cccccc"
TEXT = "#1a1a1a"
ROAD = "#888888"
ROAD_FILL = "#d0d0d0"
GREEN = "#c8e6c9"
WATER = "#81d4fa"
ZONE_A = "#fff9c4"
ZONE_B = "#ffe0b2"
ZONE_C = "#e1bee7"
ZONE_H = "#ffcdd2"
ZONE_T = "#cfd8dc"


def setup_ax(title, subtitle="", figsize=(14, 10), xlim=None, ylim=None):
    fig, ax = plt.subplots(figsize=figsize, facecolor="white")
    ax.set_facecolor("white")
    ax.set_aspect("equal")
    ax.axis("off")
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)
    # Title block
    ax.text(0.02, 0.02, f"PROJET CAMPING GUINÉE\n{title}\n{subtitle}",
            transform=ax.transAxes, fontsize=9, va="bottom", ha="left",
            fontfamily="monospace", bbox=dict(boxstyle="round,pad=0.4", facecolor="white", edgecolor=WALL, linewidth=1.5))
    return fig, ax


def draw_grid(ax, x0, y0, w, h, step=5):
    for x in np.arange(x0, x0 + w + 0.01, step):
        ax.plot([x, x], [y0, y0 + h], color=GRID, linewidth=0.3, zorder=0)
    for y in np.arange(y0, y0 + h + 0.01, step):
        ax.plot([x0, x0 + w], [y, y], color=GRID, linewidth=0.3, zorder=0)


def dim_h(ax, x1, x2, y, label, offset=1.2):
    ym = y - offset
    ax.annotate("", xy=(x2, ym), xytext=(x1, ym), arrowprops=dict(arrowstyle="<->", color=DIM, lw=0.8))
    ax.plot([x1, x1], [y, ym - 0.3], color=DIM, linewidth=0.5)
    ax.plot([x2, x2], [y, ym - 0.3], color=DIM, linewidth=0.5)
    ax.text((x1 + x2) / 2, ym - 0.6, label, ha="center", va="top", fontsize=7, color=DIM, fontweight="bold")


def dim_v(ax, y1, y2, x, label, offset=1.2):
    xm = x - offset
    ax.annotate("", xy=(xm, y2), xytext=(xm, y1), arrowprops=dict(arrowstyle="<->", color=DIM, lw=0.8))
    ax.plot([x, xm - 0.3], [y1, y1], color=DIM, linewidth=0.5)
    ax.plot([x, xm - 0.3], [y2, y2], color=DIM, linewidth=0.5)
    ax.text(xm - 0.5, (y1 + y2) / 2, label, ha="right", va="center", fontsize=7, color=DIM, fontweight="bold", rotation=90)


def draw_wall(ax, x, y, w, h, thickness=0.15):
    rect = FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0",
                          facecolor=WALL_FILL, edgecolor=WALL, linewidth=2, zorder=3)
    ax.add_patch(rect)
    # hatching
    for i in np.arange(x + 0.3, x + w - 0.1, 0.4):
        ax.plot([i, i + 0.2], [y + 0.1, y + h - 0.1], color="#aaaaaa", linewidth=0.3, zorder=4)


def draw_door(ax, x, y, w, swing="in"):
    ax.add_patch(Rectangle((x, y), w, 0.08, facecolor="white", edgecolor=WALL, linewidth=1.5, zorder=5))
    arc = Wedge((x, y), w, 0, 90, width=0.01, facecolor="none", edgecolor=DIM, linewidth=0.8, linestyle="--", zorder=5)
    ax.add_patch(arc)


def draw_window(ax, x, y, w, h=0.12):
    ax.add_patch(Rectangle((x, y), w, h, facecolor="#b3e5fc", edgecolor=WALL, linewidth=1.5, zorder=5))
    ax.plot([x + w / 2, x + w / 2], [y, y + h], color=WALL, linewidth=1, zorder=6)


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close(fig)
    print(f"  ✓ {path.name}")


def gen_bungalow_plan():
    fig, ax = setup_ax("PLAN RDC — BUNGALOW TYPE B-30", "Échelle 1:50 — Cotes en mm", figsize=(12, 8), xlim=(-2, 12), ylim=(-3, 7))

    ox, oy = 1, 1
    W, H = 7.5, 4.0  # meters

    draw_grid(ax, ox - 1, oy - 1, W + 2, H + 2, step=1)

    # Outer walls
    draw_wall(ax, ox, oy, W, H)

    # Internal walls
    ax.plot([ox + 3.0, ox + 3.0], [oy, oy + 3.0], color=WALL, linewidth=2, zorder=4)
    ax.plot([ox + 5.5, ox + 5.5], [oy, oy + 3.0], color=WALL, linewidth=2, zorder=4)
    ax.plot([ox, ox + 4.5], [oy + 3.0, oy + 3.0], color=WALL, linewidth=2, zorder=4)
    ax.plot([ox + 4.5, ox + 4.5], [oy + 3.0, oy + 1.0], color=WALL, linewidth=2, zorder=4)

    # Terrasse
    ax.add_patch(Rectangle((ox, oy - 0.5), 1.5, 0.5, facecolor="#f5f5f5", edgecolor=WALL, linewidth=1.5, hatch="...", zorder=2))
    ax.text(ox + 0.75, oy - 0.25, "TERRASSE\n3 m²", ha="center", va="center", fontsize=7)

    # Labels rooms
    rooms = [
        (ox + 1.5, oy + 1.5, "CHAMBRE 1\n9,00 m²\n(3,00×3,00)"),
        (ox + 4.25, oy + 1.5, "CHAMBRE 2\n7,50 m²\n(2,50×3,00)"),
        (ox + 2.25, oy + 3.75, "SALON / CUISINE\n13,50 m²"),
        (ox + 6.0, oy + 3.75, "SDB\n3,00 m²"),
    ]
    for rx, ry, txt in rooms:
        ax.text(rx, ry, txt, ha="center", va="center", fontsize=8, fontweight="bold", color=TEXT)

    # Furniture symbols
    ax.add_patch(FancyBboxPatch((ox + 0.3, oy + 0.3), 1.2, 2.0, boxstyle="round,pad=0.05", facecolor="none", edgecolor="#999", linewidth=0.8, linestyle="--"))
    ax.text(ox + 0.9, oy + 1.3, "Lit\n140", ha="center", va="center", fontsize=6, color="#666")
    ax.add_patch(FancyBboxPatch((ox + 3.8, oy + 0.3), 1.0, 2.0, boxstyle="round,pad=0.05", facecolor="none", edgecolor="#999", linewidth=0.8, linestyle="--"))
    ax.text(ox + 4.3, oy + 1.3, "Lit\n140", ha="center", va="center", fontsize=6, color="#666")

    # Door
    draw_door(ax, ox + 0.5, oy + 3.0, 0.9)
    ax.text(ox + 0.95, oy + 2.7, "Porte 90", ha="center", fontsize=6, color=DIM)

    # Windows
    draw_window(ax, ox + 1.0, oy + H - 0.05, 1.2)
    draw_window(ax, ox + 4.0, oy + H - 0.05, 1.0)
    draw_window(ax, ox + 1.0, oy + H + 0.02, 1.5)  # salon - south side shown at top

    # Dimensions
    dim_h(ax, ox, ox + W, oy - 1.5, "7 500")
    dim_v(ax, oy, oy + H, ox + W + 1.0, "4 000")
    dim_h(ax, ox, ox + 3.0, oy + H + 0.8, "3 000")
    dim_h(ax, ox + 3.0, ox + 5.5, oy + H + 0.8, "2 500")
    dim_h(ax, ox + 5.5, ox + W, oy + H + 0.8, "4 500")

    # North arrow
    ax.annotate("N", xy=(10.5, 5.5), xytext=(10.5, 4.5), arrowprops=dict(arrowstyle="->", color=WALL, lw=2), fontsize=12, fontweight="bold", ha="center")

    # Scale bar
    ax.plot([8, 9], [-1.8, -1.8], color=WALL, linewidth=2)
    ax.text(8.5, -2.2, "1 m", ha="center", fontsize=7)

    save(fig, "03-bungalow-plan-rdc.png")


def gen_bungalow_elevation():
    fig, ax = setup_ax("ÉLÉVATION FAÇADE SUD", "Échelle 1:50 — Bungalow B-30", figsize=(12, 7), xlim=(-1, 11), ylim=(-1, 5))

    ox, oy = 1, 0
    W = 7.5
    h_wall = 2.4
    h_ridge = 2.8

    draw_grid(ax, 0, 0, 10, 4, step=1)

    # Ground
    ax.axhline(oy, color=WALL, linewidth=2)
    ax.fill_between([0, 10], -0.5, 0, color="#e0e0e0", alpha=0.5)

    # Walls
    ax.add_patch(Rectangle((ox, oy), W, h_wall, facecolor=WALL_FILL, edgecolor=WALL, linewidth=2))

    # Roof
    roof = Polygon([(ox - 0.1, h_wall), (ox + W / 2, h_ridge), (ox + W + 0.1, h_wall)],
                   closed=True, facecolor="#ffcc80", edgecolor=WALL, linewidth=2)
    ax.add_patch(roof)

    # Terrace
    ax.add_patch(Rectangle((ox, oy - 0.15), 1.5, 0.15, facecolor="#bdbdbd", edgecolor=WALL, linewidth=1))

    # Windows
    for wx, ww in [(ox + 1.0, 1.2), (ox + 4.5, 1.2)]:
        ax.add_patch(Rectangle((wx, oy + 0.8), ww, 1.0, facecolor="#b3e5fc", edgecolor=WALL, linewidth=1.5))

    # Door
    ax.add_patch(Rectangle((ox + 3.0, oy), 0.9, 2.1, facecolor="white", edgecolor=WALL, linewidth=2))

    # Labels
    ax.text(ox + W / 2, h_ridge + 0.3, "FAÎTAGE +2,80", ha="center", fontsize=8, fontweight="bold")
    ax.text(ox - 0.5, h_wall, "+2,40", ha="right", fontsize=7, color=DIM)
    ax.text(ox - 0.5, oy, "±0,00", ha="right", fontsize=7, color=DIM)

    dim_h(ax, ox, ox + W, oy - 0.6, "7 500")
    dim_v(ax, oy, h_wall, ox + W + 0.5, "2 400")
    dim_v(ax, h_wall, h_ridge, ox + W + 0.5, "0 400")

    ax.text(ox + W / 2, -0.8, "Enduit ciment — Brique cuite 20 cm — Tôle bac acier", ha="center", fontsize=8, style="italic")

    save(fig, "04-bungalow-elevation-sud.png")


def gen_bungalow_section():
    fig, ax = setup_ax("COUPE TRANSVERSALE B-B", "Échelle 1:50 — Structure", figsize=(12, 7), xlim=(-1, 11), ylim=(-1.5, 5))

    ox, oy = 1, 0
    W = 7.5
    positions = [0, 3.0, 5.5, 7.5]
    labels = ["CH.1", "CH.2", "SALON", "SDB"]

    draw_grid(ax, 0, 0, 10, 4, step=1)
    ax.axhline(oy, color=WALL, linewidth=2)

    # Foundation
    ax.add_patch(Rectangle((ox - 0.3, oy - 0.8), W + 0.6, 0.8, facecolor="#bdbdbd", edgecolor=WALL, linewidth=1.5, hatch="///"))
    ax.text(ox + W / 2, oy - 0.4, "SEMELLE FILANTE 60×30 cm — BA C25/30", ha="center", fontsize=7)

    # Slab
    ax.add_patch(Rectangle((ox, oy - 0.08), W, 0.08, facecolor="#9e9e9e", edgecolor=WALL, linewidth=1))

    # Walls
    for px in positions:
        ax.plot([ox + px, ox + px], [oy, oy + 2.4], color=WALL, linewidth=3)

    # Roof structure
    ax.plot([ox, ox + W], [2.4, 2.4], color=WALL, linewidth=2)
    ax.plot([ox, ox + W / 2, ox + W], [2.4, 2.8, 2.4], color="#ff9800", linewidth=2, linestyle="-")
    ax.text(ox + W / 2, 2.55, "Charpente métal IPE", ha="center", fontsize=7, color="#e65100")

    # Insulation
    ax.fill_between([ox, ox + W], 2.35, 2.4, color="#fff9c4", alpha=0.8)
    ax.text(ox + W / 2, 2.37, "Laine verre 50mm", ha="center", fontsize=6)

    for i, (px, lb) in enumerate(zip(positions[:-1], labels)):
        cx = ox + (px + positions[i + 1]) / 2
        ax.text(cx, 1.2, lb, ha="center", fontsize=8, fontweight="bold")

    dim_v(ax, oy, oy + 2.4, ox + W + 0.8, "2 400")
    dim_v(ax, oy + 2.4, oy + 2.8, ox + W + 0.8, "0 400")
    dim_h(ax, ox, ox + W, oy - 1.2, "7 500")

    save(fig, "04-bungalow-coupe-transversale.png")


def gen_plan_masse():
    fig, ax = setup_ax("PLAN DE MASSE", "Échelle 1:500 — 3 hectares (200×150 m)", figsize=(16, 12), xlim=(-10, 210), ylim=(-10, 160))

    site_w, site_h = 200, 150
    draw_grid(ax, 0, 0, site_w, site_h, step=25)

    # Site boundary
    ax.add_patch(Rectangle((0, 0), site_w, site_h, facecolor=GREEN, edgecolor=WALL, linewidth=3, alpha=0.4, zorder=1))
    ax.text(site_w / 2, site_h + 5, "TERRAIN 30 000 m² — 3 HA", ha="center", fontsize=12, fontweight="bold")

    def draw_bungalow(bx, by, label, color="#fffde7"):
        ax.add_patch(Rectangle((bx, by), 3, 2, facecolor=color, edgecolor=WALL, linewidth=0.8, zorder=3))
        ax.text(bx + 1.5, by + 1, label, ha="center", va="center", fontsize=4, fontweight="bold")

    def draw_sector(y_base, prefix, count, cols, color):
        idx = 1
        for row in range(2):
            for col in range(cols // 2):
                bx = 30 + col * 14
                by = y_base + row * 10
                draw_bungalow(bx, by, f"{prefix}{idx:02d}", color)
                idx += 1
            if idx > count:
                break

    # Sector C (top)
    for i in range(16):
        row, col = divmod(i, 8)
        draw_bungalow(30 + col * 14, 110 + row * 10, f"C{i + 1:02d}", ZONE_C)

    # Road
    ax.add_patch(Rectangle((20, 98), 160, 6, facecolor=ROAD_FILL, edgecolor=ROAD, linewidth=1.5, zorder=2))
    ax.text(100, 101, "ROUTE PRINCIPALE 6 m", ha="center", va="center", fontsize=8, fontweight="bold")

    # Sector B
    for i in range(17):
        row, col = divmod(i, 9)
        draw_bungalow(30 + col * 14, 68 + row * 10, f"B{i + 1:02d}", ZONE_B)

    ax.add_patch(Rectangle((20, 58), 160, 6, facecolor=ROAD_FILL, edgecolor=ROAD, linewidth=1.5, zorder=2))

    # Sector A
    for i in range(17):
        row, col = divmod(i, 9)
        draw_bungalow(30 + col * 14, 28 + row * 10, f"A{i + 1:02d}", ZONE_A)

    ax.add_patch(Rectangle((20, 18), 160, 6, facecolor=ROAD_FILL, edgecolor=ROAD, linewidth=1.5, zorder=2))

    # Hub central
    hub_x, hub_y, hub_w, hub_h = 60, 2, 80, 14
    ax.add_patch(Rectangle((hub_x, hub_y), hub_w, hub_h, facecolor=ZONE_H, edgecolor=WALL, linewidth=2, zorder=2))
    facilities = [("ACCUEIL", 62, 8), ("RESTAU.", 82, 8), ("PISCINE", 105, 8), ("SANIT.", 62, 4), ("SANIT.2", 82, 4), ("JEUX", 105, 4)]
    for name, fx, fy in facilities:
        ax.add_patch(Rectangle((fx, fy), 12, 4, facecolor="white", edgecolor=WALL, linewidth=1, zorder=3))
        ax.text(fx + 6, fy + 2, name, ha="center", va="center", fontsize=6, fontweight="bold")

    # Entrance
    ax.add_patch(Rectangle((85, -3), 30, 3, facecolor=ZONE_T, edgecolor=WALL, linewidth=2))
    ax.text(100, -1.5, "▼ ENTRÉE PRINCIPALE", ha="center", fontsize=9, fontweight="bold", color="#c62828")

    # Parking
    ax.add_patch(Rectangle((155, 5), 25, 10, facecolor=ZONE_T, edgecolor=WALL, linewidth=1.5, hatch="xxx"))
    ax.text(167.5, 10, "PARKING\nVISITEURS", ha="center", va="center", fontsize=7)

    # Legend
    legend_items = [
        mpatches.Patch(facecolor=ZONE_A, edgecolor=WALL, label="Secteur A (17)"),
        mpatches.Patch(facecolor=ZONE_B, edgecolor=WALL, label="Secteur B (17)"),
        mpatches.Patch(facecolor=ZONE_C, edgecolor=WALL, label="Secteur C (16)"),
        mpatches.Patch(facecolor=ZONE_H, edgecolor=WALL, label="Hub central"),
        mpatches.Patch(facecolor=ROAD_FILL, edgecolor=ROAD, label="Voirie"),
    ]
    ax.legend(handles=legend_items, loc="upper right", fontsize=8, framealpha=0.9)

    dim_h(ax, 0, site_w, -7, "200 m")
    dim_v(ax, 0, site_h, site_w + 5, "150 m")

    # North
    ax.annotate("N", xy=(195, 145), xytext=(195, 135), arrowprops=dict(arrowstyle="->", color=WALL, lw=2.5), fontsize=14, fontweight="bold", ha="center")

    save(fig, "01-plan-masse.png")


def gen_zonage():
    fig, ax = setup_ax("PLAN DE ZONAGE FONCTIONNEL", "Echelle 1:500 — Camping Guinee 3 ha", figsize=(14, 11), xlim=(-2, 102), ylim=(-8, 92))

    # Layout vertical sans chevauchement (bas -> haut)
    layout = [
        (5, 78, 90, 10, ZONE_C, "Z-C  SECTEUR C\n16 bungalows  |  6 400 m2"),
        (5, 72, 90, 4, ROAD_FILL, "VOIRIE PRINCIPALE  —  6 m"),
        (5, 58, 90, 12, ZONE_B, "Z-B  SECTEUR B\n17 bungalows  |  6 800 m2"),
        (5, 52, 90, 4, ROAD_FILL, "VOIRIE PRINCIPALE  —  6 m"),
        (5, 38, 90, 12, ZONE_A, "Z-A  SECTEUR A\n17 bungalows (2 PMR)  |  6 800 m2"),
        (5, 22, 90, 14, ZONE_H, "Z-H  HUB CENTRAL  —  2 400 m2\nAccueil  |  Piscine  |  Restaurant  |  Sanitaires  |  Aire jeux"),
        (5, 10, 90, 8, ZONE_T, "Z-T  ACCES & TECHNIQUE\nEntree  |  Guerite  |  Parking visiteurs  |  Local technique"),
    ]

    for x, y, w, h, color, label in layout:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=color, edgecolor=WALL, linewidth=2, alpha=0.85))
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=10, fontweight="bold", linespacing=1.4)

    # Zone vegetale laterale
    ax.add_patch(Rectangle((0, 38), 4, 50, facecolor=GREEN, edgecolor=WALL, linewidth=1.5, alpha=0.7))
    ax.text(2, 63, "Z-V\nVegetal\nTampon", ha="center", va="center", fontsize=8, fontweight="bold", rotation=90)

    # Legende
    legend_items = [
        mpatches.Patch(facecolor=ZONE_A, edgecolor=WALL, label="Z-A Logements (17)"),
        mpatches.Patch(facecolor=ZONE_B, edgecolor=WALL, label="Z-B Logements (17)"),
        mpatches.Patch(facecolor=ZONE_C, edgecolor=WALL, label="Z-C Logements (16)"),
        mpatches.Patch(facecolor=ZONE_H, edgecolor=WALL, label="Z-H Hub central"),
        mpatches.Patch(facecolor=ZONE_T, edgecolor=WALL, label="Z-T Technique"),
        mpatches.Patch(facecolor=GREEN, edgecolor=WALL, label="Z-V Vegetal"),
    ]
    ax.legend(handles=legend_items, loc="upper right", fontsize=8, framealpha=0.95, title="Legende")

    save(fig, "02-zonage.png")


def gen_structure():
    fig, ax = setup_ax("PLAN DE FONDATIONS", "Échelle 1:50 — Bungalow B-30", figsize=(12, 8), xlim=(-2, 12), ylim=(-3, 7))

    ox, oy = 1, 1
    W, H = 7.5, 4.0

    draw_grid(ax, ox - 1, oy - 1, W + 2, H + 2, step=1)

    # Semelle outline
    ax.add_patch(Rectangle((ox - 0.3, oy - 0.8), W + 0.6, H + 1.1, facecolor="none", edgecolor="#795548", linewidth=2, linestyle="--"))
    ax.text(ox + W / 2, oy - 0.4, "SEMELLE FILANTE 60×30 cm", ha="center", fontsize=8, color="#795548", fontweight="bold")

    # Dalle
    ax.add_patch(Rectangle((ox, oy), W, H, facecolor="#e0e0e0", edgecolor=WALL, linewidth=1.5, hatch="++", alpha=0.5))
    ax.text(ox + W / 2, oy + H / 2, "DALLE BA 8 cm\n+ CARRELAGE", ha="center", va="center", fontsize=9, fontweight="bold")

    # Wall footprints
    ax.add_patch(Rectangle((ox, oy), W, 0.2, facecolor=WALL, alpha=0.8))
    ax.add_patch(Rectangle((ox, oy + H - 0.2), W, 0.2, facecolor=WALL, alpha=0.8))
    ax.add_patch(Rectangle((ox, oy), 0.2, H, facecolor=WALL, alpha=0.8))
    ax.add_patch(Rectangle((ox + W - 0.2, oy), 0.2, H, facecolor=WALL, alpha=0.8))
    ax.plot([ox + 3.0, ox + 3.0], [oy, oy + 3.0], color=WALL, linewidth=4)
    ax.plot([ox + 5.5, ox + 5.5], [oy, oy + 3.0], color=WALL, linewidth=4)

    # Chainings
    chainings = [(ox, oy + H - 0.1, "Chaînage haut HA10"), (ox, oy - 0.1, "Chaînage bas HA10")]
    for cx, cy, lbl in chainings:
        ax.plot([ox, ox + W], [cy, cy], color="#c62828", linewidth=3, marker="s", markersize=2)
        ax.text(ox + W + 0.3, cy, lbl, fontsize=7, color="#c62828", va="center")

    dim_h(ax, ox, ox + W, oy - 1.5, "7 500")
    dim_v(ax, oy - 0.8, oy, ox + W + 1.0, "800")

    save(fig, "05-fondations.png")


def gen_vrd():
    fig, ax = setup_ax("SYNOPTIQUE VRD — RÉSEAUX", "Camping Guinée — 50 bungalows", figsize=(14, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    def box(x, y, w, h, text, color="#e3f2fd"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15", facecolor=color, edgecolor=WALL, linewidth=2))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8, fontweight="bold")

    def arrow(x1, y1, x2, y2, label="", color=DIM):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color=color, lw=2))
        if label:
            ax.text((x1 + x2) / 2 + 0.2, (y1 + y2) / 2, label, fontsize=7, color=color, fontweight="bold")

    box(3.5, 8.5, 3, 1, "FORAGE + RÉSERVOIR 50 m³", "#b3e5fc")
    box(3.5, 6.5, 3, 1, "COMPTEUR GÉNÉRAL EAU", "#b3e5fc")
    box(0.5, 4.5, 2.5, 1, "SOLAIRE\n80 kWc", "#fff9c4")
    box(3.75, 4.5, 2.5, 1, "TGBT", "#ffcdd2")
    box(7, 4.5, 2.5, 1, "GROUPE\n100 kVA", "#fff9c4")
    box(0.5, 2, 2.5, 1, "SECTEUR A\n×17", ZONE_A)
    box(3.75, 2, 2.5, 1, "SECTEUR B\n×17", ZONE_B)
    box(7, 2, 2.5, 1, "SECTEUR C\n×16", ZONE_C)
    box(3.75, 0.3, 2.5, 1, "STATION TRAITEMENT\n200 EH", "#c8e6c9")

    arrow(5, 8.5, 5, 7.5, "PEHD Ø63")
    arrow(5, 6.5, 5, 5.5, "")
    arrow(5, 4.5, 1.75, 3, "BT")
    arrow(5, 4.5, 5, 3, "BT")
    arrow(5, 4.5, 8.25, 3, "BT")
    arrow(1.75, 2, 5, 1.3, "EU Ø100", "#2e7d32")
    arrow(5, 2, 5, 1.3, "EU Ø160", "#2e7d32")
    arrow(8.25, 2, 5, 1.3, "EU Ø100", "#2e7d32")

    save(fig, "06-vrd-synoptique.png")


def gen_hub():
    fig, ax = setup_ax("PLAN HUB CENTRAL — ÉQUIPEMENTS COMMUNS", "Échelle 1:200", figsize=(14, 9), xlim=(-2, 42), ylim=(-2, 28))

    draw_grid(ax, 0, 0, 40, 25, step=5)

    buildings = [
        (2, 14, 10, 8, "ACCUEIL\n80 m²", "#e3f2fd"),
        (14, 14, 12, 8, "RESTAURANT\n120 m²", "#fff9c4"),
        (28, 14, 10, 8, "PISCINE\n150 m²", WATER),
        (2, 4, 8, 8, "SANITAIRE 1\n60 m²", "#f3e5f5"),
        (12, 4, 8, 8, "SANITAIRE 2\n60 m²", "#f3e5f5"),
        (22, 4, 10, 8, "AIRE JEUX\n200 m²", GREEN),
        (34, 4, 6, 8, "LAVERIE\n30 m²", "#ffe0b2"),
        (2, 22, 6, 4, "GUÉRITE\n12 m²", ZONE_T),
        (14, 22, 12, 4, "TERRASSE\nRESTAU. 60 m²", "#fff9c4"),
        (28, 22, 10, 4, "PLAGE\nPISCINE 200 m²", WATER),
    ]

    for x, y, w, h, label, color in buildings:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=color, edgecolor=WALL, linewidth=2))
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=8, fontweight="bold")

    ax.add_patch(Rectangle((10, 0), 20, 2, facecolor=ROAD_FILL, edgecolor=ROAD, linewidth=1.5))
    ax.text(20, 1, "ACCÈS PIÉTON DEPUIS SECTEURS A/B/C", ha="center", va="center", fontsize=7)

    save(fig, "07-hub-central.png")


def gen_evacuation():
    fig, ax = setup_ax("PLAN ÉVACUATION INCENDIE", "Échelle 1:500 — Sens et points de regroupement", figsize=(14, 10), xlim=(-5, 105), ylim=(-10, 85))

    ax.add_patch(Rectangle((0, 0), 100, 75, facecolor=GREEN, edgecolor=WALL, linewidth=2, alpha=0.3))

    sectors = [
        (10, 55, 80, 15, "SECTEUR C", ZONE_C),
        (10, 35, 80, 12, "SECTEUR B", ZONE_B),
        (10, 15, 80, 12, "SECTEUR A", ZONE_A),
        (25, 0, 50, 10, "HUB CENTRAL", ZONE_H),
    ]
    for x, y, w, h, name, color in sectors:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=color, edgecolor=WALL, linewidth=1.5, alpha=0.6))
        ax.text(x + w / 2, y + h / 2, name, ha="center", va="center", fontsize=10, fontweight="bold")

    # Evacuation arrows
    for y_start in [62, 41, 21, 5]:
        for x in np.arange(15, 85, 12):
            ax.annotate("", xy=(x, y_start - 8), xytext=(x, y_start),
                        arrowprops=dict(arrowstyle="->", color="#c62828", lw=2.5))

    # Assembly point
    ax.add_patch(Circle((50, -5), 4, facecolor="#ffcdd2", edgecolor="#c62828", linewidth=3))
    ax.text(50, -5, "POINT\nREGROUPEMENT\n200 m²", ha="center", va="center", fontsize=8, fontweight="bold")

    # Exit
    ax.annotate("", xy=(50, -12), xytext=(50, -9), arrowprops=dict(arrowstyle="->", color="#c62828", lw=3))
    ax.text(50, -13, "SORTIE PRINCIPALE", ha="center", fontsize=10, fontweight="bold", color="#c62828")

    # Extinguishers
    for px, py in [(20, 60), (50, 60), (80, 60), (20, 40), (50, 40), (80, 40), (20, 20), (50, 20), (80, 20)]:
        ax.add_patch(Circle((px, py), 0.8, facecolor="#c62828", edgecolor=WALL, linewidth=1))
        ax.text(px, py, "E", ha="center", va="center", fontsize=6, color="white", fontweight="bold")

    ax.text(5, 80, "● Extincteur   → Sens évacuation   ■ Point regroupement", fontsize=9)

    save(fig, "08-evacuation.png")


def gen_architecture_overview():
    from matplotlib.image import imread
    files = [
        ("03-bungalow-plan-rdc.png", "Plan RDC 1:50"),
        ("04-bungalow-elevation-sud.png", "Élévation Sud 1:50"),
        ("04-bungalow-coupe-transversale.png", "Coupe B-B 1:50"),
        ("05-fondations.png", "Plan Fondations 1:50"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(18, 14), facecolor="white")
    fig.suptitle("ARCHITECTURE — VUE D'ENSEMBLE DES PLANS\nCamping Guinée — Bungalow B-30", fontsize=14, fontweight="bold", y=0.98)
    for ax, (fname, title) in zip(axes.flat, files):
        img = imread(OUT / fname)
        ax.imshow(img)
        ax.set_title(title, fontsize=11, fontweight="bold", pad=8)
        ax.axis("off")
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    save(fig, "00-architecture-overview.png")


def main():
    print("Génération des schémas techniques...")
    gen_plan_masse()
    gen_zonage()
    gen_bungalow_plan()
    gen_bungalow_elevation()
    gen_bungalow_section()
    gen_structure()
    gen_vrd()
    gen_hub()
    gen_evacuation()
    gen_architecture_overview()
    print(f"\nTerminé — {len(list(OUT.glob('*.png')))} fichiers dans {OUT}")


if __name__ == "__main__":
    main()
