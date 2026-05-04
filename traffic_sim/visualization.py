import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ---------------------------------------------------------------
# Junction layout: 2 columns x 3 rows  (matches updated topology)
#
#   J1 (left,  top)    J2 (right, top)
#   J3 (left,  mid)    J4 (right, mid)
#   J5 (left,  bot)    J6 (right, bot)
#
# External connections (all bi-directional stubs):
#   Left  side : Source S1,S4 <-> J1  |  Source S2,S5 <-> J3  |  Sink K3,K4 <-> J5
#   Right side : Sink   K2    <-> J2  |  Source S3     <-> J4  |  Sink K1,K5  <-> J6
#
# Coordinate system: x right, y up  (matches the y-up x-right axes in the image)
# ---------------------------------------------------------------
POS = {
    "J1": (1, 3),   # top-left
    "J2": (3, 3),   # top-right
    "J3": (1, 2),   # mid-left
    "J4": (3, 2),   # mid-right
    "J5": (1, 1),   # bot-left
    "J6": (3, 1),   # bot-right
}

OFFSET     = 0.045   # perpendicular lane separation (data units)
ARROW_FRAC = 0.55    # fractional position of the mid-road arrowhead
HEAD_W     = 0.07
HEAD_L     = 0.07
STUB       = 0.75    # length of connector stubs to source/sink boxes


def _perp(x1, y1, x2, y2):
    """Left-hand-side unit perpendicular to the direction p1->p2."""
    dx, dy = x2 - x1, y2 - y1
    L = np.hypot(dx, dy)
    return -dy / L, dx / L


def _arrow(ax, xA, yA, xB, yB):
    """Draw a small arrowhead at (xA,yA) pointing toward (xB,yB)."""
    ax.annotate(
        "", xy=(xB, yB), xytext=(xA, yA),
        arrowprops=dict(
            arrowstyle=f"->, head_width={HEAD_W}, head_length={HEAD_L}",
            color='black', lw=1.2,
        ),
        annotation_clip=False,
    )


def draw_bidirectional_road(ax, x1, y1, x2, y2):
    """
    Draw a bi-directional road (two parallel lanes, arrows in opposite directions).
      Lane A (left offset)  : p1 -> p2
      Lane B (right offset) : p2 -> p1
    """
    px, py = _perp(x1, y1, x2, y2)

    # Lane A: p1 -> p2
    ax1, ay1 = x1 + px * OFFSET, y1 + py * OFFSET
    ax2, ay2 = x2 + px * OFFSET, y2 + py * OFFSET
    ax.plot([ax1, ax2], [ay1, ay2], color='black', lw=1.8, solid_capstyle='butt', zorder=2)
    mx  = ax1 + (ax2 - ax1) * ARROW_FRAC
    my  = ay1 + (ay2 - ay1) * ARROW_FRAC
    dx, dy = ax2 - ax1, ay2 - ay1
    L = np.hypot(dx, dy)
    _arrow(ax, mx, my, mx + dx / L * HEAD_L, my + dy / L * HEAD_L)

    # Lane B: p2 -> p1
    bx1, by1 = x1 - px * OFFSET, y1 - py * OFFSET
    bx2, by2 = x2 - px * OFFSET, y2 - py * OFFSET
    ax.plot([bx1, bx2], [by1, by2], color='black', lw=1.8, solid_capstyle='butt', zorder=2)
    mx2 = bx1 + (bx2 - bx1) * (1 - ARROW_FRAC)
    my2 = by1 + (by2 - by1) * (1 - ARROW_FRAC)
    dx2, dy2 = bx1 - bx2, by1 - by2
    L2 = np.hypot(dx2, dy2)
    _arrow(ax, mx2, my2, mx2 + dx2 / L2 * HEAD_L, my2 + dy2 / L2 * HEAD_L)


def draw_frame(sim):
    fig, ax = plt.subplots(figsize=(8, 9))

    # ------------------------------------------------------------------
    # 1. INTERNAL GRID ROADS
    # ------------------------------------------------------------------
    # Horizontal rows
    draw_bidirectional_road(ax, *POS["J1"], *POS["J2"])   # top row
    draw_bidirectional_road(ax, *POS["J3"], *POS["J4"])   # mid row
    draw_bidirectional_road(ax, *POS["J5"], *POS["J6"])   # bot row

    # Vertical columns (split into two segments per column)
    draw_bidirectional_road(ax, *POS["J1"], *POS["J3"])   # left col top segment
    draw_bidirectional_road(ax, *POS["J3"], *POS["J5"])   # left col bot segment
    draw_bidirectional_road(ax, *POS["J2"], *POS["J4"])   # right col top segment
    draw_bidirectional_road(ax, *POS["J4"], *POS["J6"])   # right col bot segment

    # ------------------------------------------------------------------
    # 2. CONNECTOR STUBS to source/sink boxes
    # ------------------------------------------------------------------
    # Left stubs
    draw_bidirectional_road(ax, POS["J1"][0] - STUB, POS["J1"][1], *POS["J1"])  # S1,S4
    draw_bidirectional_road(ax, POS["J3"][0] - STUB, POS["J3"][1], *POS["J3"])  # S2,S5
    draw_bidirectional_road(ax, POS["J5"][0] - STUB, POS["J5"][1], *POS["J5"])  # K3,K4

    # Right stubs
    draw_bidirectional_road(ax, *POS["J2"], POS["J2"][0] + STUB, POS["J2"][1])  # K2
    draw_bidirectional_road(ax, *POS["J4"], POS["J4"][0] + STUB, POS["J4"][1])  # S3
    draw_bidirectional_road(ax, *POS["J6"], POS["J6"][0] + STUB, POS["J6"][1])  # K1,K5

    # ------------------------------------------------------------------
    # 3. JUNCTIONS  (open white circles)
    # ------------------------------------------------------------------
    for jid, (x, y) in POS.items():
        circ = plt.Circle((x, y), 0.13, color='white', ec='black', lw=2.0, zorder=5)
        ax.add_patch(circ)

    # ------------------------------------------------------------------
    # 4. VEHICLES
    # ------------------------------------------------------------------
    if sim is not None:
        for road in sim.roads:
            if len(road.queue) == 0:
                continue
            x1, y1 = POS[road.start.id]
            x2, y2 = POS[road.end.id]
            for i, (v, t) in enumerate(road.queue):
                ratio = (i + 1) / (len(road.queue) + 1)
                vx = x1 + (x2 - x1) * ratio
                vy = y1 + (y2 - y1) * ratio
                color = plt.cm.tab10(v.id % 10)
                ax.scatter(vx, vy, s=45, color=color, zorder=6)

    # ------------------------------------------------------------------
    # 5. SOURCE / SINK BOXES
    # ------------------------------------------------------------------
    box_src  = dict(facecolor='#c8f0c8', edgecolor='#2a8a2a', lw=1.8,
                    boxstyle='round,pad=0.45')
    box_sink = dict(facecolor='#ffd5d5', edgecolor='#cc2222', lw=1.8,
                    boxstyle='round,pad=0.45')

    lx = POS["J1"][0] - STUB - 0.05
    rx = POS["J2"][0] + STUB + 0.05

    ax.text(lx, POS["J1"][1], "Source\nS1, S4", ha='center', va='center',
            fontsize=9.5, bbox=box_src)
    ax.text(lx, POS["J3"][1], "Source\nS2, S5", ha='center', va='center',
            fontsize=9.5, bbox=box_src)
    ax.text(lx, POS["J5"][1], "Sink\nK3, K4",  ha='center', va='center',
            fontsize=9.5, bbox=box_sink)

    ax.text(rx, POS["J2"][1], "Sink\nK2",      ha='center', va='center',
            fontsize=9.5, bbox=box_sink)
    ax.text(rx, POS["J4"][1], "Source\nS3",    ha='center', va='center',
            fontsize=9.5, bbox=box_src)
    ax.text(rx, POS["J6"][1], "Sink\nK1, K5", ha='center', va='center',
            fontsize=9.5, bbox=box_sink)

    # ------------------------------------------------------------------
    # 6. LEGEND  (lower-right area)
    # ------------------------------------------------------------------
    lx_leg = rx - 0.25
    ly_leg = POS["J6"][1] - 0.55
    legend_w, legend_h = 1.80, 1.15

    ax.add_patch(mpatches.FancyBboxPatch(
        (lx_leg - 0.05, ly_leg - legend_h), legend_w, legend_h,
        boxstyle='round,pad=0.06', lw=1.0,
        edgecolor='black', facecolor='white', zorder=8))

    ax.text(lx_leg + legend_w / 2 - 0.05, ly_leg - 0.07, "Legend",
            ha='center', va='top', fontsize=8.5, fontweight='bold', zorder=9)

    # bi-directional road symbol
    ry0 = ly_leg - 0.28
    ax.annotate("", xy=(lx_leg + 0.48, ry0 + 0.025),
                xytext=(lx_leg + 0.10, ry0 + 0.025),
                arrowprops=dict(arrowstyle='->', color='black', lw=1.1), zorder=9)
    ax.annotate("", xy=(lx_leg + 0.10, ry0 - 0.025),
                xytext=(lx_leg + 0.48, ry0 - 0.025),
                arrowprops=dict(arrowstyle='->', color='black', lw=1.1), zorder=9)
    ax.text(lx_leg + 0.57, ry0, "Bi-directional road\n(one lane each direction)",
            va='center', fontsize=6.5, zorder=9)

    # junction circle
    ry1 = ly_leg - 0.56
    ax.add_patch(plt.Circle((lx_leg + 0.27, ry1), 0.08,
                             color='white', ec='black', lw=1.5, zorder=9))
    ax.text(lx_leg + 0.57, ry1, "Junction\n(3-way or 4-way)",
            va='center', fontsize=6.5, zorder=9)

    # source swatch
    ry2 = ly_leg - 0.80
    ax.add_patch(mpatches.FancyBboxPatch(
        (lx_leg + 0.07, ry2 - 0.08), 0.34, 0.17,
        boxstyle='round,pad=0.02', lw=1,
        edgecolor='#2a8a2a', facecolor='#c8f0c8', zorder=9))
    ax.text(lx_leg + 0.57, ry2, "Source (traffic entry)",
            va='center', fontsize=6.5, zorder=9)

    # sink swatch
    ry3 = ly_leg - 1.02
    ax.add_patch(mpatches.FancyBboxPatch(
        (lx_leg + 0.07, ry3 - 0.08), 0.34, 0.17,
        boxstyle='round,pad=0.02', lw=1,
        edgecolor='#cc2222', facecolor='#ffd5d5', zorder=9))
    ax.text(lx_leg + 0.57, ry3, "Sink (traffic exit)",
            va='center', fontsize=6.5, zorder=9)

    # ------------------------------------------------------------------
    # 7. AXIS ARROWS  (bottom-left, y-up x-right)
    # ------------------------------------------------------------------
    ax_ox, ax_oy = 0.12, 0.30
    ax.annotate("", xy=(ax_ox + 0.30, ax_oy), xytext=(ax_ox, ax_oy),
                arrowprops=dict(arrowstyle='->', color='black', lw=1.3))
    ax.text(ax_ox + 0.33, ax_oy, "x", va='center', fontsize=10)

    ax.annotate("", xy=(ax_ox, ax_oy + 0.30), xytext=(ax_ox, ax_oy),
                arrowprops=dict(arrowstyle='->', color='black', lw=1.3))
    ax.text(ax_ox, ax_oy + 0.33, "y", ha='center', fontsize=10)

    # ------------------------------------------------------------------
    # 8. FINAL FORMATTING
    # ------------------------------------------------------------------
    ax.set_xlim(-0.10, 5.80)
    ax.set_ylim( 0.05, 4.20)
    ax.set_aspect('equal')
    ax.axis('off')

    title = f"Time: {sim.time}" if sim is not None else "Traffic Network"
    ax.set_title(title, fontsize=11, pad=6)

    fig.tight_layout()
    fig.canvas.draw()
    buf = fig.canvas.buffer_rgba()
    img = np.asarray(buf)[..., :3]
    plt.close(fig)
    return img


# ------------------------------------------------------------------
# Quick standalone test (no simulation object needed)
# ------------------------------------------------------------------
if __name__ == "__main__":
    img = draw_frame(None)
    fig, ax = plt.subplots(figsize=(8, 9))
    ax.imshow(img)
    ax.axis('off')
    plt.tight_layout()
    plt.savefig("/mnt/user-data/outputs/topology_preview.png", dpi=150, bbox_inches='tight')
    print("Saved topology_preview.png")