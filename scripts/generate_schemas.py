#!/usr/bin/env python3
"""Generate professional technical drawings — Camping Guinee project.
Standards: cartouche NF, cotes dimensionnelles, echelle graphique, fleche Nord.
"""

from pathlib import Path
from datetime import date
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, Polygon, Circle, FancyArrowPatch, Wedge, FancyBboxPatch
import matplotlib.lines as mlines
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "docs" / "schemas"
OUT.mkdir(parents=True, exist_ok=True)

# --- Normes graphiques (ISO / NF DTU presentation) ---
LW_CUT = 2.5       # coupe / contour principal
LW_VISIBLE = 1.5    # aretes visibles
LW_THIN = 0.6       # grille, details
LW_DIM = 0.9        # lignes de cote

C_WALL = "#000000"
C_WALL_FILL = "#F0F0F0"
C_DIM = "#0055AA"
C_GRID = "#DDDDDD"
C_GRID_MAJOR = "#BBBBBB"
C_TEXT = "#111111"
C_ROAD = "#666666"
C_ROAD_FILL = "#E8E8E8"
C_GREEN = "#D4EDDA"
C_WATER = "#B3E5FC"
C_ZONE_A = "#FFF9C4"
C_ZONE_B = "#FFE0B2"
C_ZONE_C = "#E1BEE7"
C_ZONE_H = "#FFCDD2"
C_ZONE_T = "#CFD8DC"
C_HATCH = "#999999"
C_FOUNDATION = "#8D6E63"
C_STEEL = "#E65100"

PROJECT = "PROJET CAMPING GUINEE"
AUTHOR = "APS — Juillet 2026"
DPI = 300

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.linewidth": 0,
})


def create_figure(title, scale, drawing_no, figsize=(14, 10), margin_bottom=0.14):
    """Figure avec marges reservees pour le cartouche."""
    fig = plt.figure(figsize=figsize, facecolor="white", dpi=100)
    ax = fig.add_axes([0.06, margin_bottom + 0.04, 0.88, 0.88 - margin_bottom])
    ax.set_facecolor("white")
    ax.set_aspect("equal")
    ax.axis("off")
    draw_title_block(fig, drawing_no, title, scale)
    return fig, ax


def draw_title_block(fig, drawing_no, title, scale):
    """Cartouche standard (coin inferieur droit)."""
    tb = fig.add_axes([0.52, 0.01, 0.46, 0.12], facecolor="white")
    tb.set_xlim(0, 100)
    tb.set_ylim(0, 100)
    tb.axis("off")
    for x1, y1, x2, y2 in [(0, 0, 100, 0), (100, 0, 100, 100), (100, 100, 0, 100), (0, 100, 0, 0)]:
        tb.plot([x1, x2], [y1, y2], color=C_WALL, linewidth=LW_CUT)
    tb.plot([0, 100], [55, 55], color=C_WALL, linewidth=LW_THIN)
    tb.plot([55, 55], [0, 55], color=C_WALL, linewidth=LW_THIN)
    tb.text(2, 72, PROJECT, fontsize=8, fontweight="bold", va="center")
    tb.text(2, 58, title, fontsize=7, va="center")
    tb.text(2, 28, f"Echelle : {scale}", fontsize=7, va="center")
    tb.text(2, 12, f"Date : {date.today().strftime('%d/%m/%Y')}", fontsize=6, va="center")
    tb.text(58, 72, f"Plan n° {drawing_no}", fontsize=7, fontweight="bold", va="center")
    tb.text(58, 42, "Phase : APS", fontsize=7, va="center")
    tb.text(58, 18, "Rev. A", fontsize=7, va="center", color="#666")


def draw_north_arrow(ax, x, y, size=1.8):
    """Fleche Nord normalisee."""
    tri = Polygon([(x, y + size), (x - size * 0.35, y), (x + size * 0.35, y)],
                  closed=True, facecolor=C_WALL, edgecolor=C_WALL, linewidth=LW_THIN, zorder=10)
    ax.add_patch(tri)
    ax.text(x, y + size + 0.35, "N", ha="center", va="bottom", fontsize=11, fontweight="bold", zorder=10)
    ax.plot([x - size * 0.5, x + size * 0.5], [y - 0.15, y - 0.15], color=C_WALL, linewidth=LW_THIN, zorder=10)


def draw_scale_bar(ax, x, y, segments_m, label_prefix=""):
    """Barre d'echelle graphique."""
    colors = [C_WALL, "white", C_WALL, "white"]
    xcur = x
    total = sum(segments_m)
    for i, seg in enumerate(segments_m):
        ax.add_patch(Rectangle((xcur, y), seg, 0.25, facecolor=colors[i % 2], edgecolor=C_WALL, linewidth=LW_THIN, zorder=10))
        ax.text(xcur + seg / 2, y - 0.25, f"{seg:g} m", ha="center", va="top", fontsize=7, zorder=10)
        xcur += seg
    ax.text(x + total / 2, y + 0.45, label_prefix or "Echelle graphique", ha="center", fontsize=7, fontweight="bold", zorder=10)


def draw_grid(ax, x0, y0, w, h, step=1, major_every=5):
    """Grille de construction."""
    for x in np.arange(x0, x0 + w + 0.001, step):
        lw = LW_THIN if x % major_every else LW_VISIBLE * 0.5
        col = C_GRID if x % major_every else C_GRID_MAJOR
        ax.plot([x, x], [y0, y0 + h], color=col, linewidth=lw, zorder=0)
    for y in np.arange(y0, y0 + h + 0.001, step):
        lw = LW_THIN if y % major_every else LW_VISIBLE * 0.5
        col = C_GRID if y % major_every else C_GRID_MAJOR
        ax.plot([x0, x0 + w], [y, y], color=col, linewidth=lw, zorder=0)


def dim_h(ax, x1, x2, y, label, offset=0.8, level=0):
    """Cote horizontale ISO."""
    ym = y - offset - level * 0.6
    ax.annotate("", xy=(x2, ym), xytext=(x1, ym),
                arrowprops=dict(arrowstyle="<->", color=C_DIM, lw=LW_DIM, shrinkA=0, shrinkB=0))
    ax.plot([x1, x1], [y, ym - 0.15], color=C_DIM, linewidth=LW_THIN)
    ax.plot([x2, x2], [y, ym - 0.15], color=C_DIM, linewidth=LW_THIN)
    ax.plot([x1, x2], [ym - 0.15, ym - 0.15], color=C_DIM, linewidth=LW_THIN * 0.7)
    ax.text((x1 + x2) / 2, ym - 0.35, label, ha="center", va="top", fontsize=8, color=C_DIM, fontweight="bold")


def dim_v(ax, y1, y2, x, label, offset=0.8, level=0):
    """Cote verticale ISO."""
    xm = x + offset + level * 0.6
    ax.annotate("", xy=(xm, y2), xytext=(xm, y1),
                arrowprops=dict(arrowstyle="<->", color=C_DIM, lw=LW_DIM, shrinkA=0, shrinkB=0))
    ax.plot([x, xm + 0.15], [y1, y1], color=C_DIM, linewidth=LW_THIN)
    ax.plot([x, xm + 0.15], [y2, y2], color=C_DIM, linewidth=LW_THIN)
    ax.text(xm + 0.35, (y1 + y2) / 2, label, ha="left", va="center", fontsize=8, color=C_DIM, fontweight="bold", rotation=90)


def draw_wall_rect(ax, x, y, w, h, fill=True):
    """Mur en plan (epaisseur representee)."""
    ax.add_patch(Rectangle((x, y), w, h, facecolor=C_WALL_FILL if fill else "none",
                           edgecolor=C_WALL, linewidth=LW_CUT, zorder=3))


def draw_wall_line(ax, x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], color=C_WALL, linewidth=LW_CUT, solid_capstyle="butt", zorder=4)


def draw_door(ax, x, y, width, hinge="left", opening=90):
    """Porte avec arc d'ouverture (symbole architecte)."""
    ax.add_patch(Rectangle((x, y - 0.06), width, 0.12, facecolor="white", edgecolor=C_WALL, linewidth=LW_VISIBLE, zorder=6))
    hx, hy = (x, y) if hinge == "left" else (x + width, y)
    ax.add_patch(Wedge((hx, hy), width, 0, opening, width=0.01, facecolor="none",
                       edgecolor=C_DIM, linewidth=LW_THIN, linestyle="--", zorder=6))


def draw_window(ax, x, y, w, h=0.15, label=None):
    """Fenetre en plan."""
    ax.add_patch(Rectangle((x, y), w, h, facecolor=C_WATER, edgecolor=C_WALL, linewidth=LW_VISIBLE, zorder=5))
    ax.plot([x + w / 2, x + w / 2], [y, y + h], color=C_WALL, linewidth=LW_THIN, zorder=6)
    if label:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=5, color=C_TEXT)


def draw_fixture_wc(ax, x, y):
    ax.add_patch(Circle((x, y), 0.18, facecolor="white", edgecolor=C_WALL, linewidth=LW_THIN, zorder=5))
    ax.text(x, y, "WC", ha="center", va="center", fontsize=5)


def draw_fixture_shower(ax, x, y, s=0.35):
    ax.add_patch(Rectangle((x, y), s, s, facecolor="white", edgecolor=C_WALL, linewidth=LW_THIN, zorder=5))
    ax.text(x + s / 2, y + s / 2, "D", ha="center", va="center", fontsize=6, fontweight="bold")


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=DPI, bbox_inches="tight", facecolor="white", pad_inches=0.15)
    plt.close(fig)
    print(f"  OK {path.name}")


# ---------------------------------------------------------------------------
# A-01  PLAN DE MASSE
# ---------------------------------------------------------------------------
def gen_plan_masse():
    fig, ax = create_figure("PLAN DE MASSE — IMPLANTATION GENERALE", "1:500", "A-01", figsize=(16, 12), margin_bottom=0.13)
    ax.set_xlim(-15, 220)
    ax.set_ylim(-18, 168)

    sw, sh = 200, 150
    draw_grid(ax, 0, 0, sw, sh, step=25, major_every=25)

    ax.add_patch(Rectangle((0, 0), sw, sh, facecolor=C_GREEN, edgecolor=C_WALL, linewidth=LW_CUT, alpha=0.35, zorder=1))
    ax.text(sw / 2, sh + 6, "TERRAIN 30 000 m2  (3 ha)", ha="center", fontsize=12, fontweight="bold")

    def unit(bx, by, lbl, col):
        ax.add_patch(Rectangle((bx, by), 4, 2.5, facecolor=col, edgecolor=C_WALL, linewidth=0.7, zorder=3))
        ax.text(bx + 2, by + 1.25, lbl, ha="center", va="center", fontsize=5.5, fontweight="bold")

    for i in range(16):
        r, c = divmod(i, 8)
        unit(25 + c * 16, 108 + r * 12, f"C{i+1:02d}", C_ZONE_C)

    for yrd, lbl in [(98, "RP-1"), (58, "RP-2"), (18, "RP-3")]:
        ax.add_patch(Rectangle((15, yrd), 170, 7, facecolor=C_ROAD_FILL, edgecolor=C_ROAD, linewidth=LW_VISIBLE, zorder=2))
        ax.text(100, yrd + 3.5, f"ROUTE PRINCIPALE  6,00 m  ({lbl})", ha="center", va="center", fontsize=8, fontweight="bold")

    for i in range(17):
        r, c = divmod(i, 9)
        unit(25 + c * 16, 68 + r * 12, f"B{i+1:02d}", C_ZONE_B)

    for i in range(17):
        r, c = divmod(i, 9)
        unit(25 + c * 16, 28 + r * 12, f"A{i+1:02d}", C_ZONE_A)

    hx, hy, hw, hh = 55, 2, 90, 14
    ax.add_patch(Rectangle((hx, hy), hw, hh, facecolor=C_ZONE_H, edgecolor=C_WALL, linewidth=LW_CUT, zorder=2))
    fac = [("ACCUEIL", 57, 9), ("RESTAU.", 77, 9), ("PISCINE", 100, 9),
           ("SANIT.1", 57, 4), ("SANIT.2", 77, 4), ("AIRE JEUX", 100, 4)]
    for nm, fx, fy in fac:
        ax.add_patch(Rectangle((fx, fy), 14, 4, facecolor="white", edgecolor=C_WALL, linewidth=LW_VISIBLE, zorder=3))
        ax.text(fx + 7, fy + 2, nm, ha="center", va="center", fontsize=7, fontweight="bold")

    ax.add_patch(Rectangle((82, -5), 36, 4, facecolor=C_ZONE_T, edgecolor="#C62828", linewidth=LW_CUT, zorder=2))
    ax.text(100, -3, "ENTREE PRINCIPALE  (portail 8 m)", ha="center", va="center", fontsize=9, fontweight="bold", color="#C62828")

    ax.add_patch(Rectangle((168, 4), 22, 12, facecolor=C_ZONE_T, edgecolor=C_WALL, linewidth=LW_VISIBLE, hatch="///", zorder=2))
    ax.text(179, 10, "PARKING\nVISITEURS", ha="center", va="center", fontsize=7, fontweight="bold")

    legend = [
        mpatches.Patch(facecolor=C_ZONE_A, edgecolor=C_WALL, label="Secteur A — 17 logements"),
        mpatches.Patch(facecolor=C_ZONE_B, edgecolor=C_WALL, label="Secteur B — 17 logements"),
        mpatches.Patch(facecolor=C_ZONE_C, edgecolor=C_WALL, label="Secteur C — 16 logements"),
        mpatches.Patch(facecolor=C_ZONE_H, edgecolor=C_WALL, label="Hub central"),
        mpatches.Patch(facecolor=C_ROAD_FILL, edgecolor=C_ROAD, label="Voirie 6 m"),
    ]
    ax.legend(handles=legend, loc="upper left", fontsize=8, framealpha=0.95, title="Legende", title_fontsize=9)

    dim_h(ax, 0, sw, -10, "200,00 m")
    dim_v(ax, 0, sh, sw + 8, "150,00 m")
    draw_north_arrow(ax, 205, 145, 2.5)
    draw_scale_bar(ax, 155, -14, [25, 25], "Echelle 1:500")

    save(fig, "01-plan-masse.png")


# ---------------------------------------------------------------------------
# A-02  ZONAGE
# ---------------------------------------------------------------------------
def gen_zonage():
    fig, ax = create_figure("PLAN DE ZONAGE FONCTIONNEL", "1:500", "A-02", figsize=(14, 11), margin_bottom=0.13)
    ax.set_xlim(-5, 105)
    ax.set_ylim(0, 95)

    zones = [
        (8, 78, 84, 11, C_ZONE_C, "Z-C  SECTEUR C", "16 bungalows", "6 400 m2"),
        (8, 73, 84, 4, C_ROAD_FILL, "VOIRIE", "Route principale", "6,00 m"),
        (8, 59, 84, 12, C_ZONE_B, "Z-B  SECTEUR B", "17 bungalows", "6 800 m2"),
        (8, 54, 84, 4, C_ROAD_FILL, "VOIRIE", "Route principale", "6,00 m"),
        (8, 40, 84, 12, C_ZONE_A, "Z-A  SECTEUR A", "17 bungalows (2 PMR)", "6 800 m2"),
        (8, 24, 84, 14, C_ZONE_H, "Z-H  HUB CENTRAL", "Accueil | Piscine | Restaurant | Sanitaires | Jeux", "2 400 m2"),
        (8, 10, 84, 12, C_ZONE_T, "Z-T  ACCES & TECHNIQUE", "Entree | Guerite | Parking | Local technique", "1 200 m2"),
    ]

    for x, y, w, h, col, zcode, zdesc, zarea in zones:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=col, edgecolor=C_WALL, linewidth=LW_CUT, alpha=0.9, zorder=2))
        ax.text(x + w / 2, y + h * 0.62, zcode, ha="center", va="center", fontsize=11, fontweight="bold", zorder=3)
        ax.text(x + w / 2, y + h * 0.38, zdesc, ha="center", va="center", fontsize=8, zorder=3)
        if zarea:
            ax.text(x + w / 2, y + h * 0.15, zarea, ha="center", va="center", fontsize=8, color="#444", zorder=3)

    ax.add_patch(Rectangle((0, 38), 6, 50, facecolor=C_GREEN, edgecolor=C_WALL, linewidth=LW_VISIBLE, alpha=0.8, zorder=2))
    ax.text(3, 63, "Z-V\nVegetal", ha="center", va="center", fontsize=8, fontweight="bold", rotation=90, zorder=3)

    legend = [
        mpatches.Patch(facecolor=C_ZONE_A, edgecolor=C_WALL, label="Z-A Logements"),
        mpatches.Patch(facecolor=C_ZONE_B, edgecolor=C_WALL, label="Z-B Logements"),
        mpatches.Patch(facecolor=C_ZONE_C, edgecolor=C_WALL, label="Z-C Logements"),
        mpatches.Patch(facecolor=C_ZONE_H, edgecolor=C_WALL, label="Z-H Hub"),
        mpatches.Patch(facecolor=C_ZONE_T, edgecolor=C_WALL, label="Z-T Technique"),
        mpatches.Patch(facecolor=C_GREEN, edgecolor=C_WALL, label="Z-V Vegetal"),
    ]
    ax.legend(handles=legend, loc="upper right", fontsize=8, framealpha=0.95, title="Legende", bbox_to_anchor=(0.98, 0.98))

    draw_north_arrow(ax, 96, 88, 2.0)
    save(fig, "02-zonage.png")


# ---------------------------------------------------------------------------
# A-03  PLAN RDC BUNGALOW  7,50 x 4,00 = 30 m2
# ---------------------------------------------------------------------------
def gen_bungalow_plan():
    fig, ax = create_figure("PLAN RDC — BUNGALOW TYPE B-30", "1:50", "A-03", figsize=(13, 9), margin_bottom=0.14)
    ax.set_xlim(-1.5, 11)
    ax.set_ylim(-2.5, 6.5)

    ox, oy = 0.5, 0.5
    W, D = 7.5, 4.0  # 30 m2

    draw_grid(ax, ox - 0.5, oy - 0.5, W + 1, D + 1, step=0.5, major_every=1)

    # Contour exterieur
    draw_wall_rect(ax, ox, oy, W, D)

    # Cloisons : Ch1 3m | Ch2 2.5m | SDB 2m  (largeur) x profondeur 2.4m
    d1 = 2.4  # profondeur chambres / SDB
    draw_wall_line(ax, ox + 3.0, oy, ox + 3.0, oy + d1)
    draw_wall_line(ax, ox + 5.5, oy, ox + 5.5, oy + d1)
    draw_wall_line(ax, ox, oy + d1, ox + W, oy + d1)

    # Terrasse 1.5 x 2.0
    ax.add_patch(Rectangle((ox - 1.5, oy), 1.5, 2.0, facecolor="#FAFAFA", edgecolor=C_WALL,
                           linewidth=LW_VISIBLE, hatch="...", zorder=2))
    ax.text(ox - 0.75, oy + 1.0, "TERRASSE\n3,0 m2", ha="center", va="center", fontsize=7)

    # Pieces — surfaces exactes
    rooms = [
        (ox + 1.5, oy + 1.2, "CHAMBRE 1\n7,50 m2\n3,00 x 2,50"),
        (ox + 4.25, oy + 1.2, "CHAMBRE 2\n6,25 m2\n2,50 x 2,50"),
        (ox + 6.5, oy + 1.2, "SDB\n4,80 m2\n2,00 x 2,40"),
        (ox + 3.75, oy + 3.2, "SALON / CUISINE\n11,25 m2\n7,50 x 1,50"),
    ]
    for rx, ry, txt in rooms:
        ax.text(rx, ry, txt, ha="center", va="center", fontsize=8, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none", alpha=0.7))

    # Mobilier
    ax.add_patch(Rectangle((ox + 0.3, oy + 0.4), 2.0, 1.5, facecolor="none", edgecolor=C_HATCH, linewidth=LW_THIN, linestyle="--"))
    ax.text(ox + 1.3, oy + 1.15, "Lit 140", ha="center", va="center", fontsize=6, color="#555")
    ax.add_patch(Rectangle((ox + 3.3, oy + 0.4), 1.8, 1.5, facecolor="none", edgecolor=C_HATCH, linewidth=LW_THIN, linestyle="--"))
    ax.text(ox + 4.2, oy + 1.15, "Lit 140", ha="center", va="center", fontsize=6, color="#555")

    draw_fixture_shower(ax, ox + 5.7, oy + 0.6, 0.55)
    draw_fixture_wc(ax, ox + 6.8, oy + 1.5)

    # Portes
    draw_door(ax, ox - 0.02, oy + d1 - 0.5, 0.9, hinge="left")          # entree
    draw_door(ax, ox + 3.05, oy + 0.05, 0.75, hinge="left")             # ch1
    draw_door(ax, ox + 5.05, oy + 0.05, 0.75, hinge="left")             # ch2
    draw_door(ax, ox + 6.0, oy + d1 - 0.05, 0.65, hinge="right")        # sdb

    # Fenetres
    draw_window(ax, ox + 0.8, oy + D - 0.08, 1.2, label="F1")
    draw_window(ax, ox + 3.5, oy + D - 0.08, 1.0, label="F2")
    draw_window(ax, ox + 6.0, oy + D - 0.08, 0.8, label="F3")
    draw_window(ax, ox + 2.0, oy - 0.02, 1.5, h=0.12)  # facade sud / terrasse

    # Cotes principales (mm)
    dim_h(ax, ox, ox + W, oy - 0.9, "7 500", offset=0.5)
    dim_v(ax, oy, oy + D, ox + W, "4 000", offset=0.5)
    dim_h(ax, ox, ox + 3.0, oy + D + 0.4, "3 000", offset=0.3, level=0)
    dim_h(ax, ox + 3.0, ox + 5.5, oy + D + 0.4, "2 500", offset=0.3, level=0)
    dim_h(ax, ox + 5.5, ox + W, oy + D + 0.4, "2 000", offset=0.3, level=0)
    dim_v(ax, oy, oy + d1, ox - 0.9, "2 400", offset=0.3)

    ax.text(ox + W / 2, oy - 2.3, "Surface habitable : 30,00 m2  |  Mur porteur : brique cuite 20 cm",
            ha="center", fontsize=8, style="italic")

    draw_north_arrow(ax, 9.5, 5.5, 1.2)
    draw_scale_bar(ax, 7.5, -2.0, [1, 1], "Echelle 1:50")

    save(fig, "03-bungalow-plan-rdc.png")


# ---------------------------------------------------------------------------
# A-04  ELEVATION SUD
# ---------------------------------------------------------------------------
def gen_bungalow_elevation():
    fig, ax = create_figure("ELEVATION FAÇADE SUD", "1:50", "A-04", figsize=(13, 8), margin_bottom=0.14)
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-1.2, 4.5)

    ox, W = 1.0, 7.5
    h_mur, h_fait = 2.4, 2.8

    draw_grid(ax, 0, 0, 10, 3.5, step=0.5, major_every=1)
    ax.axhline(0, color=C_WALL, linewidth=LW_CUT)
    ax.fill_between([0, 10], -0.8, 0, color="#EEEEEE", zorder=0)

    ax.add_patch(Rectangle((ox, 0), W, h_mur, facecolor=C_WALL_FILL, edgecolor=C_WALL, linewidth=LW_CUT))
    ax.add_patch(Polygon([(ox - 0.08, h_mur), (ox + W / 2, h_fait), (ox + W + 0.08, h_mur)],
                         closed=True, facecolor="#FFCC80", edgecolor=C_WALL, linewidth=LW_CUT))
    ax.add_patch(Rectangle((ox, -0.12), 1.5, 0.12, facecolor="#BDBDBD", edgecolor=C_WALL, linewidth=LW_VISIBLE))

    for wx, ww in [(ox + 0.8, 1.2), (ox + 5.0, 1.2)]:
        ax.add_patch(Rectangle((wx, 0.9), ww, 1.1, facecolor=C_WATER, edgecolor=C_WALL, linewidth=LW_VISIBLE))
    ax.add_patch(Rectangle((ox + 2.8, 0), 0.9, 2.1, facecolor="white", edgecolor=C_WALL, linewidth=LW_CUT))

    ax.text(ox + W / 2, h_fait + 0.25, "FAITAGE  +2,80 m", ha="center", fontsize=9, fontweight="bold")
    ax.annotate("+2,40", xy=(ox - 0.1, h_mur), xytext=(ox - 0.55, h_mur), fontsize=8, color=C_DIM,
                arrowprops=dict(arrowstyle="-", color=C_DIM, lw=LW_THIN))
    ax.annotate("±0,00", xy=(ox - 0.1, 0), xytext=(ox - 0.55, 0), fontsize=8, color=C_DIM,
                arrowprops=dict(arrowstyle="-", color=C_DIM, lw=LW_THIN))

    dim_h(ax, ox, ox + W, -0.5, "7 500")
    dim_v(ax, 0, h_mur, ox + W + 0.3, "2 400")
    dim_v(ax, h_mur, h_fait, ox + W + 0.3, "400", level=1)

    ax.text(ox + W / 2, -0.95, "Enduit ciment  |  Brique cuite 20 cm  |  Tole bac acier  |  Pente 15%",
            ha="center", fontsize=8, style="italic")

    save(fig, "04-bungalow-elevation-sud.png")


# ---------------------------------------------------------------------------
# A-05  COUPE TRANSVERSALE
# ---------------------------------------------------------------------------
def gen_bungalow_section():
    fig, ax = create_figure("COUPE TRANSVERSALE B-B", "1:50", "A-05", figsize=(13, 8), margin_bottom=0.14)
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-1.5, 4.5)

    ox, W = 1.0, 7.5
    walls = [0, 3.0, 5.5, 7.5]
    names = ["CH.1", "CH.2", "SDB", "SALON"]

    draw_grid(ax, 0, 0, 10, 3.5, step=0.5, major_every=1)
    ax.axhline(0, color=C_WALL, linewidth=LW_CUT)

    ax.add_patch(Rectangle((ox - 0.35, -0.85), W + 0.7, 0.85, facecolor="#D7CCC8", edgecolor=C_FOUNDATION,
                           linewidth=LW_VISIBLE, hatch="///", zorder=1))
    ax.text(ox + W / 2, -0.42, "SEMELLE FILANTE  60 x 30 cm  —  BA C25/30", ha="center", fontsize=8, color=C_FOUNDATION, fontweight="bold")
    ax.add_patch(Rectangle((ox, -0.1), W, 0.1, facecolor="#9E9E9E", edgecolor=C_WALL, linewidth=LW_VISIBLE, zorder=2))

    for px in walls:
        draw_wall_line(ax, ox + px, 0, ox + px, 2.4)

    ax.plot([ox, ox + W], [2.4, 2.4], color=C_WALL, linewidth=LW_CUT)
    ax.plot([ox, ox + W / 2, ox + W], [2.4, 2.85, 2.4], color=C_STEEL, linewidth=LW_VISIBLE)
    ax.text(ox + W / 2, 2.62, "Charpente metallique IPE", ha="center", fontsize=7, color=C_STEEL, fontweight="bold")
    ax.fill_between([ox, ox + W], 2.35, 2.4, color="#FFF9C4", alpha=0.9)
    ax.text(ox + W / 2, 2.37, "Isolation 50 mm", ha="center", fontsize=6)

    for i in range(len(walls) - 1):
        cx = ox + (walls[i] + walls[i + 1]) / 2
        ax.text(cx, 1.1, names[i], ha="center", va="center", fontsize=9, fontweight="bold")

    dim_h(ax, ox, ox + W, -1.15, "7 500")
    dim_v(ax, 0, 2.4, ox + W + 0.3, "2 400")
    dim_v(ax, 2.4, 2.85, ox + W + 0.3, "450", level=1)

    save(fig, "04-bungalow-coupe-transversale.png")


# ---------------------------------------------------------------------------
# A-06  FONDATIONS
# ---------------------------------------------------------------------------
def gen_structure():
    fig, ax = create_figure("PLAN DE FONDATIONS", "1:50", "A-06", figsize=(13, 9), margin_bottom=0.14)
    ax.set_xlim(-1.5, 11)
    ax.set_ylim(-2.5, 6.5)

    ox, oy, W, D = 0.5, 0.5, 7.5, 4.0
    draw_grid(ax, ox - 0.5, oy - 0.5, W + 1, D + 1, step=0.5, major_every=1)

    ax.add_patch(Rectangle((ox - 0.35, oy - 0.85), W + 0.7, D + 1.0, facecolor="none",
                           edgecolor=C_FOUNDATION, linewidth=LW_CUT, linestyle="--", zorder=1))
    ax.text(ox + W / 2, oy - 0.55, "SEMELLE FILANTE  60 x 30 cm", ha="center", fontsize=9, color=C_FOUNDATION, fontweight="bold")

    ax.add_patch(Rectangle((ox, oy), W, D, facecolor="#ECEFF1", edgecolor=C_WALL, linewidth=LW_VISIBLE, hatch="++", alpha=0.6, zorder=2))
    ax.text(ox + W / 2, oy + D / 2, "DALLE BA 8 cm\n+ Carrelage", ha="center", va="center", fontsize=10, fontweight="bold")

    for lx, ly, lw, lh in [(ox, oy, W, 0.22), (ox, oy + D - 0.22, W, 0.22), (ox, oy, 0.22, D), (ox + W - 0.22, oy, 0.22, D)]:
        ax.add_patch(Rectangle((lx, ly), lw, lh, facecolor=C_WALL, alpha=0.85, zorder=3))
    draw_wall_line(ax, ox + 3.0, oy, ox + 3.0, oy + 2.4)
    draw_wall_line(ax, ox + 5.5, oy, ox + 5.5, oy + 2.4)
    draw_wall_line(ax, ox, oy + 2.4, ox + W, oy + 2.4)

    for cy, lbl in [(oy + D - 0.05, "Chainage haut  HA10"), (oy + 0.05, "Chainage bas  HA10")]:
        ax.plot([ox, ox + W], [cy, cy], color="#C62828", linewidth=LW_VISIBLE, zorder=4)
        ax.text(ox + W + 0.25, cy, lbl, fontsize=7, color="#C62828", va="center")

    dim_h(ax, ox, ox + W, oy - 1.2, "7 500")
    dim_v(ax, oy - 0.85, oy, ox + W + 0.3, "850")

    save(fig, "05-fondations.png")


# ---------------------------------------------------------------------------
# A-07  VRD
# ---------------------------------------------------------------------------
def gen_vrd():
    fig, ax = create_figure("SYNOPTIQUE VRD — RESEAUX", "Schema", "A-07", figsize=(14, 10), margin_bottom=0.13)
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 16)
    ax.set_aspect("equal")

    def node(x, y, w, h, text, color="#E3F2FD"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2", facecolor=color,
                                    edgecolor=C_WALL, linewidth=LW_VISIBLE))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8, fontweight="bold")

    def flow(x1, y1, x2, y2, label="", color=C_DIM):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=LW_VISIBLE, connectionstyle="arc3,rad=0.0"))
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mx + 0.2, my, label, fontsize=7, color=color, fontweight="bold",
                    bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.8))

    node(7, 13.5, 6, 1.5, "FORAGE + RESERVOIR\n50 m3", "#B3E5FC")
    node(7, 11, 6, 1.5, "COMPTEUR GENERAL EAU", "#B3E5FC")
    node(1, 8, 4.5, 1.5, "SOLAIRE\n80 kWc", "#FFF9C4")
    node(7.75, 8, 4.5, 1.5, "TGBT", "#FFCDD2")
    node(14.5, 8, 4.5, 1.5, "GROUPE\n100 kVA", "#FFF9C4")
    node(1, 4.5, 4.5, 1.5, "SECTEUR A\n17 branchements", C_ZONE_A)
    node(7.75, 4.5, 4.5, 1.5, "SECTEUR B\n17 branchements", C_ZONE_B)
    node(14.5, 4.5, 4.5, 1.5, "SECTEUR C\n16 branchements", C_ZONE_C)
    node(7, 1.5, 6, 1.5, "STATION TRAITEMENT\n200 EH", C_GREEN)

    flow(10, 13.5, 10, 12.5, "PEHD Ø63", "#0277BD")
    flow(10, 11, 10, 9.5, "PEHD Ø63", "#0277BD")
    flow(10, 8, 3.25, 6, "BT 3x6", "#F57C00")
    flow(10, 8, 10, 6, "BT 3x6", "#F57C00")
    flow(10, 8, 16.75, 6, "BT 3x6", "#F57C00")
    flow(3.25, 4.5, 10, 3, "EU Ø100", "#2E7D32")
    flow(10, 4.5, 10, 3, "EU Ø160", "#2E7D32")
    flow(16.75, 4.5, 10, 3, "EU Ø100", "#2E7D32")

    legend = [
        mlines.Line2D([], [], color="#0277BD", linewidth=2, label="Eau potable"),
        mlines.Line2D([], [], color="#F57C00", linewidth=2, label="Electricite BT"),
        mlines.Line2D([], [], color="#2E7D32", linewidth=2, label="Eaux usees"),
    ]
    ax.legend(handles=legend, loc="upper left", fontsize=8, title="Legende reseaux")

    save(fig, "06-vrd-synoptique.png")


# ---------------------------------------------------------------------------
# A-08  HUB CENTRAL
# ---------------------------------------------------------------------------
def gen_hub():
    fig, ax = create_figure("PLAN HUB CENTRAL — EQUIPEMENTS COMMUNS", "1:200", "A-08", figsize=(15, 10), margin_bottom=0.13)
    ax.set_xlim(-2, 48)
    ax.set_ylim(-2, 32)

    draw_grid(ax, 0, 0, 44, 28, step=5, major_every=5)

    bld = [
        (2, 16, 11, 9, "ACCUEIL\n80 m2", "#E3F2FD"),
        (15, 16, 13, 9, "RESTAURANT\n120 m2", "#FFF9C4"),
        (30, 16, 12, 9, "BASSIN\n150 m2", C_WATER),
        (2, 5, 9, 9, "SANITAIRE 1\n60 m2", "#F3E5F5"),
        (13, 5, 9, 9, "SANITAIRE 2\n60 m2", "#F3E5F5"),
        (24, 5, 11, 9, "AIRE JEUX\n200 m2", C_GREEN),
        (37, 5, 7, 9, "LAVERIE\n30 m2", "#FFE0B2"),
        (2, 26, 7, 4, "GUERITE\n12 m2", C_ZONE_T),
        (15, 26, 14, 4, "TERRASSE RESTAU.\n60 m2", "#FFF9C4"),
        (31, 26, 11, 4, "PLAGE PISCINE\n200 m2", C_WATER),
    ]
    for x, y, w, h, lbl, col in bld:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=col, edgecolor=C_WALL, linewidth=LW_CUT))
        ax.text(x + w / 2, y + h / 2, lbl, ha="center", va="center", fontsize=8, fontweight="bold")

    ax.add_patch(Rectangle((12, 0.5), 20, 2.5, facecolor=C_ROAD_FILL, edgecolor=C_ROAD, linewidth=LW_VISIBLE))
    ax.text(22, 1.75, "ACCES PIETON  (secteurs A / B / C)", ha="center", va="center", fontsize=8, fontweight="bold")

    dim_h(ax, 0, 44, -0.8, "44 m (echelle indicative)")
    draw_north_arrow(ax, 43, 28, 1.5)
    save(fig, "07-hub-central.png")


# ---------------------------------------------------------------------------
# A-09  EVACUATION
# ---------------------------------------------------------------------------
def gen_evacuation():
    fig, ax = create_figure("PLAN EVACUATION INCENDIE", "1:500", "A-09", figsize=(14, 10), margin_bottom=0.13)
    ax.set_xlim(-5, 108)
    ax.set_ylim(-18, 88)

    ax.add_patch(Rectangle((5, 5), 95, 72, facecolor=C_GREEN, edgecolor=C_WALL, linewidth=LW_CUT, alpha=0.25, zorder=0))

    sectors = [
        (10, 58, 85, 16, "SECTEUR C\n(16 logements)", C_ZONE_C),
        (10, 38, 85, 14, "SECTEUR B\n(17 logements)", C_ZONE_B),
        (10, 18, 85, 14, "SECTEUR A\n(17 logements)", C_ZONE_A),
        (25, 5, 55, 10, "HUB CENTRAL", C_ZONE_H),
    ]
    for x, y, w, h, lbl, col in sectors:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=col, edgecolor=C_WALL, linewidth=LW_VISIBLE, alpha=0.75, zorder=1))
        ax.text(x + w / 2, y + h / 2, lbl, ha="center", va="center", fontsize=10, fontweight="bold", zorder=2)

    for ys in [66, 45, 25, 10]:
        for x in np.arange(18, 88, 14):
            ax.annotate("", xy=(x, ys - 10), xytext=(x, ys),
                        arrowprops=dict(arrowstyle="-|>", color="#C62828", lw=LW_VISIBLE))

    ax.add_patch(Circle((52.5, -6), 5, facecolor="#FFCDD2", edgecolor="#C62828", linewidth=LW_CUT, zorder=3))
    ax.text(52.5, -6, "POINT DE\nREGROUPEMENT\n200 m2", ha="center", va="center", fontsize=9, fontweight="bold", zorder=4)
    ax.annotate("", xy=(52.5, -14), xytext=(52.5, -11),
                arrowprops=dict(arrowstyle="-|>", color="#C62828", lw=LW_CUT))
    ax.text(52.5, -16, "SORTIE PRINCIPALE", ha="center", fontsize=10, fontweight="bold", color="#C62828")

    for px, py in [(20, 66), (52, 66), (84, 66), (20, 45), (52, 45), (84, 45), (20, 25), (52, 25), (84, 25)]:
        ax.add_patch(Circle((px, py), 1.0, facecolor="#C62828", edgecolor=C_WALL, linewidth=LW_THIN, zorder=3))
        ax.text(px, py, "E", ha="center", va="center", fontsize=7, color="white", fontweight="bold", zorder=4)

    legend = [
        mlines.Line2D([], [], color="#C62828", marker=">", linestyle="-", linewidth=2, label="Sens evacuation"),
        mpatches.Patch(facecolor="#C62828", label="Extincteur"),
        mpatches.Patch(facecolor="#FFCDD2", edgecolor="#C62828", label="Point regroupement"),
    ]
    ax.legend(handles=legend, loc="upper right", fontsize=8, title="Legende securite")
    ax.text(8, 82, "Ordre evacuation :  C  →  B  →  A  →  Hub  →  Sortie", fontsize=9, fontweight="bold")

    save(fig, "08-evacuation.png")


# ---------------------------------------------------------------------------
# A-00  VUE ENSEMBLE
# ---------------------------------------------------------------------------
def gen_architecture_overview():
    from matplotlib.image import imread
    items = [
        ("03-bungalow-plan-rdc.png", "A-03  Plan RDC  1:50"),
        ("04-bungalow-elevation-sud.png", "A-04  Elevation Sud  1:50"),
        ("04-bungalow-coupe-transversale.png", "A-05  Coupe B-B  1:50"),
        ("05-fondations.png", "A-06  Fondations  1:50"),
    ]
    fig = plt.figure(figsize=(18, 14), facecolor="white")
    fig.suptitle(f"{PROJECT}\nVUE D'ENSEMBLE — BUNGALOW TYPE B-30", fontsize=14, fontweight="bold", y=0.98)
    for i, (fname, title) in enumerate(items):
        ax = fig.add_subplot(2, 2, i + 1)
        ax.imshow(imread(OUT / fname))
        ax.set_title(title, fontsize=10, fontweight="bold", pad=6)
        ax.axis("off")
    plt.tight_layout(rect=[0, 0.02, 1, 0.94])
    save(fig, "00-architecture-overview.png")


def main():
    print("Generation des plans techniques (300 DPI)...")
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
    print(f"\nTermine — {len(list(OUT.glob('*.png')))} fichiers -> {OUT}")


if __name__ == "__main__":
    main()
