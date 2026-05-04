import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Arc

# =========================
# SETTINGS
# =========================
BG = "#020412"
TEXT = "#e2e8f0"
SUBTEXT = "#94a3b8"
WHITE = "#ffffff"
GOLD = "#facc15"
GOLD2 = "#f59e0b"
CYAN = "#22d3ee"
GREEN = "#4ade80"
PANEL = "#08101f"
BORDER = "#1e293b"

PHI = (1 + np.sqrt(5)) / 2
GOLDEN_ANGLE_DEG = 137.50776405003785
GOLDEN_ANGLE_RAD = np.deg2rad(GOLDEN_ANGLE_DEG)

MAX_STEP = 7
TOTAL_SEEDS = 900

# =========================
# FIGURE + LAYOUT
# =========================
fig = plt.figure(figsize=(15, 8), facecolor=BG)
gs = fig.add_gridspec(
    2, 2,
    width_ratios=[1.0, 1.1],
    height_ratios=[1, 1],
    left=0.04, right=0.97, top=0.91, bottom=0.08,
    wspace=0.12, hspace=0.18
)

ax_angle = fig.add_subplot(gs[0, 0])
ax_pattern = fig.add_subplot(gs[:, 1])
ax_growth = fig.add_subplot(gs[1, 0])

for ax in [ax_angle, ax_pattern, ax_growth]:
    ax.set_facecolor(BG)

# =========================
# STATE
# =========================
step = 0

# =========================
# FULLSCREEN / KEYS
# =========================
def toggle_fullscreen(event=None):
    try:
        manager = plt.get_current_fig_manager()
        manager.full_screen_toggle()
    except Exception:
        pass

def fade_text(*artists, steps=8, pause=0.012):
    for artist in artists:
        artist.set_alpha(0.0)

    for alpha in np.linspace(0.0, 1.0, steps):
        for artist in artists:
            artist.set_alpha(alpha)
        fig.canvas.draw_idle()
        plt.pause(pause)

def on_key(event):
    global step
    if event.key == "escape":
        plt.close(fig)
    elif event.key == "f11":
        toggle_fullscreen()
    elif event.key == "right":
        step = min(step + 1, MAX_STEP)
        redraw()
    elif event.key == "left":
        step = max(step - 1, 0)
        redraw()
    elif event.key == "r":
        step = 0
        redraw()

def on_click(event):
    global step
    if event.inaxes is not None:
        step = min(step + 1, MAX_STEP)
        redraw()

fig.canvas.mpl_connect("key_press_event", on_key)
fig.canvas.mpl_connect("button_press_event", on_click)

try:
    plt.get_current_fig_manager().full_screen_toggle()
except Exception:
    pass

# =========================
# TITLES
# =========================
fig.text(
    0.5, 0.965,
    "NATURE PATTERNS AND THE GOLDEN ANGLE",
    ha="center",
    color="white",
    fontsize=24,
    fontweight="bold"
)

fig.text(
    0.5, 0.935,
    "How the golden ratio helps create efficient and beautiful growth patterns in nature",
    ha="center",
    color="#cbd5e1",
    fontsize=12
)

fig.text(
    0.04, 0.972,
    "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
    ha="left",
    color=SUBTEXT,
    fontsize=9
)

# =========================
# STAR BACKGROUND DECOR
# =========================
np.random.seed(24)
for ax, xlim, ylim, count in [
    (ax_angle, (0, 10), (0, 10), 60),
    (ax_pattern, (-20, 20), (-20, 20), 80),
    (ax_growth, (0, 10), (0, 10), 50),
]:
    xs = np.random.uniform(*xlim, count)
    ys = np.random.uniform(*ylim, count)
    ss = np.random.uniform(3, 12, count)
    aa = np.random.uniform(0.1, 0.5, count)
    for x, y, s, a in zip(xs, ys, ss, aa):
        ax.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# =========================
# LEFT TOP: GOLDEN ANGLE DIAGRAM
# =========================
ax_angle.set_xlim(0, 10)
ax_angle.set_ylim(0, 10)
ax_angle.set_xticks([])
ax_angle.set_yticks([])
for spine in ax_angle.spines.values():
    spine.set_visible(False)

ax_angle.text(
    5, 9.25,
    "Golden Angle",
    color="white",
    fontsize=16,
    ha="center",
    fontweight="bold"
)

# ქვემოთ ჩამოწეულია, რომ წრეს აღარ დაეჯახოს
ax_angle.text(
    5, 8.25,
    "A rotation that spreads growth efficiently",
    color="#cbd5e1",
    fontsize=11,
    ha="center"
)

center = np.array([5.0, 4.7])
radius = 2.7

main_circle = Circle(
    center, radius,
    edgecolor=WHITE, facecolor="none",
    linewidth=1.8, alpha=0.9
)
ax_angle.add_patch(main_circle)

ray1, = ax_angle.plot([], [], color=CYAN, linewidth=2.5)
ray2, = ax_angle.plot([], [], color=GOLD, linewidth=2.5)

p1 = ax_angle.scatter([], [], s=60, color=CYAN, zorder=5)
p2 = ax_angle.scatter([], [], s=60, color=GOLD, zorder=5)

angle_arc = Arc(
    center, 1.8, 1.8,
    theta1=0, theta2=0,
    color=GOLD2, linewidth=2.0, alpha=0.0
)
ax_angle.add_patch(angle_arc)

small_arc = Arc(
    center, 1.2, 1.2,
    theta1=0, theta2=0,
    color="#94a3b8", linewidth=1.2, alpha=0.0, linestyle="--"
)
ax_angle.add_patch(small_arc)

angle_text = ax_angle.text(
    5, 0.6,
    "",
    color=TEXT,
    fontsize=12,
    ha="center"
)

formula_text = ax_angle.text(
    5, 1.2,
    "",
    color="#dbeafe",
    fontsize=11,
    ha="center"
)

# =========================
# RIGHT: PHYLLOTAXIS PATTERN
# =========================
ax_pattern.set_xlim(-20, 20)
ax_pattern.set_ylim(-20, 20)
ax_pattern.set_aspect("equal")
ax_pattern.set_xticks([])
ax_pattern.set_yticks([])
for spine in ax_pattern.spines.values():
    spine.set_visible(False)

ax_pattern.text(
    0, 18.5,
    "Phyllotaxis / Sunflower-like Seed Pattern",
    color="white",
    fontsize=16,
    ha="center",
    fontweight="bold"
)

ax_pattern.text(
    0, 17.2,
    "Seeds arranged by repeated rotation with the golden angle",
    color="#cbd5e1",
    fontsize=11,
    ha="center"
)

seed_x = []
seed_y = []
seed_sizes = []

for n in range(TOTAL_SEEDS):
    r = 0.62 * np.sqrt(n)
    theta = n * GOLDEN_ANGLE_RAD
    seed_x.append(r * np.cos(theta))
    seed_y.append(r * np.sin(theta))
    seed_sizes.append(10 + 0.02 * n)

seed_x = np.array(seed_x)
seed_y = np.array(seed_y)
seed_sizes = np.array(seed_sizes)

pattern_scatter = ax_pattern.scatter([], [], s=[], c=[], alpha=0.9)

pattern_note = ax_pattern.text(
    0, -18.2,
    "",
    color=TEXT,
    fontsize=11,
    ha="center"
)

# სპირალის ხაზები უკეთესი აღქმისთვის
spiral_lines = []
spiral_turns = 8
points_per_line = 140

for k in range(spiral_turns):
    t = np.linspace(0.4, 18, points_per_line)
    theta = t * 2 * np.pi + (k / spiral_turns) * 2 * np.pi
    r = 0.85 * t
    x = r * np.cos(theta)
    y = r * np.sin(theta)

    line, = ax_pattern.plot(
        x, y,
        color=WHITE,
        alpha=0.0,
        linewidth=0.8,
        zorder=1
    )
    spiral_lines.append(line)

# =========================
# LEFT BOTTOM: GROWTH / EFFICIENCY PANEL
# =========================
ax_growth.set_xlim(0, 10)
ax_growth.set_ylim(0, 10)
ax_growth.set_xticks([])
ax_growth.set_yticks([])
for spine in ax_growth.spines.values():
    spine.set_visible(False)

ax_growth.text(
    5, 9.25,
    "Why This Pattern Matters",
    color="white",
    fontsize=16,
    ha="center",
    fontweight="bold"
)

ax_growth.text(
    5, 8.7,
    "Efficient packing and even exposure",
    color="#cbd5e1",
    fontsize=11,
    ha="center"
)

bullet_text = ax_growth.text(
    0.9, 6.9,
    "",
    color="#dbeafe",
    fontsize=12,
    ha="left",
    va="top"
)

growth_circles = []
circle_positions = [(2.0, 2.5), (3.3, 2.5), (4.6, 2.5), (5.9, 2.5), (7.2, 2.5)]
for i, (x, y) in enumerate(circle_positions):
    c = Circle(
        (x, y), 0.45,
        facecolor=GREEN if i % 2 == 0 else GOLD2,
        edgecolor="none",
        alpha=0.0
    )
    ax_growth.add_patch(c)
    growth_circles.append(c)

# =========================
# LEFT INFO PANEL ONLY
# =========================
info_panel = FancyBboxPatch(
    (0.05, 0.015), 0.24, 0.12,
    boxstyle="round,pad=0.012,rounding_size=0.02",
    transform=fig.transFigure,
    facecolor=PANEL,
    edgecolor=BORDER,
    linewidth=1.4,
    alpha=0.95
)
fig.patches.append(info_panel)

accent = FancyBboxPatch(
    (0.06, 0.142), 0.075, 0.006,
    boxstyle="round,pad=0.002,rounding_size=0.004",
    transform=fig.transFigure,
    facecolor=GOLD,
    edgecolor="none",
    alpha=0.95
)
fig.patches.append(accent)

left_info = fig.text(
    0.06, 0.135,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

story = fig.text(
    0.5, 0.02,
    "",
    ha="center",
    color=TEXT,
    fontsize=12
)

# =========================
# REDRAW
# =========================
def redraw():
    global step

    # ---------------------
    # angle diagram reveal
    # ---------------------
    if step == 0:
        ray1.set_data([], [])
        ray2.set_data([], [])
        p1.set_offsets(np.empty((0, 2)))
        p2.set_offsets(np.empty((0, 2)))
        angle_text.set_text("")
        formula_text.set_text("")
        angle_arc.set_alpha(0.0)
        small_arc.set_alpha(0.0)

    else:
        theta1_deg = 90
        theta2_deg = theta1_deg - GOLDEN_ANGLE_DEG

        theta1 = np.deg2rad(theta1_deg)
        theta2 = np.deg2rad(theta2_deg)

        end1 = center + radius * np.array([np.cos(theta1), np.sin(theta1)])
        end2 = center + radius * np.array([np.cos(theta2), np.sin(theta2)])

        ray1.set_data([center[0], end1[0]], [center[1], end1[1]])
        ray2.set_data([center[0], end2[0]], [center[1], end2[1]])
        p1.set_offsets(np.array([[end1[0], end1[1]]]))
        p2.set_offsets(np.array([[end2[0], end2[1]]]))

        if step >= 2:
            angle_text.set_text(f"Golden angle ≈ {GOLDEN_ANGLE_DEG:.3f}°")
            angle_arc.theta1 = theta2_deg
            angle_arc.theta2 = theta1_deg
            angle_arc.set_alpha(0.95)
        else:
            angle_text.set_text("A special angle appears from φ")
            angle_arc.set_alpha(0.0)

        if step == 3:
            formula_text.set_text("360° / φ² ≈ 137.5°")
            small_arc.theta1 = theta2_deg
            small_arc.theta2 = 90
            small_arc.set_alpha(0.35)
        elif step >= 4:
            formula_text.set_text("Golden angle = 360° × (1 − 1/φ)")
            small_arc.theta1 = theta2_deg
            small_arc.theta2 = 90
            small_arc.set_alpha(0.35)
        else:
            formula_text.set_text("")
            small_arc.set_alpha(0.0)

    # ---------------------
    # pattern reveal
    # ---------------------
    seed_count_map = {
        0: 0,
        1: 30,
        2: 80,
        3: 180,
        4: 350,
        5: 550,
        6: 750,
        7: TOTAL_SEEDS,
    }

    seed_count = seed_count_map.get(step, TOTAL_SEEDS)

    if seed_count > 0:
        colors = np.linspace(0.15, 1.0, seed_count)
        pattern_scatter.set_offsets(np.column_stack((seed_x[:seed_count], seed_y[:seed_count])))
        pattern_scatter.set_sizes(seed_sizes[:seed_count])
        pattern_scatter.set_array(colors)
        pattern_scatter.set_cmap("plasma")
        pattern_note.set_text(f"Visible seeds: {seed_count}")
    else:
        pattern_scatter.set_offsets(np.empty((0, 2)))
        pattern_scatter.set_sizes(np.array([]))
        pattern_scatter.set_array(np.array([]))
        pattern_note.set_text("")

    # spiral line reveal
    if step < 4:
        for line in spiral_lines:
            line.set_alpha(0.0)
    elif step == 4:
        for line in spiral_lines:
            line.set_alpha(0.10)
    elif step == 5:
        for line in spiral_lines:
            line.set_alpha(0.16)
    else:
        for line in spiral_lines:
            line.set_alpha(0.22)

    # ---------------------
    # growth bullets
    # ---------------------
    for i, c in enumerate(growth_circles):
        c.set_alpha(0.8 if step >= 4 and i < min(step - 3, len(growth_circles)) else 0.0)

    if step < 4:
        bullet_text.set_text("")
    elif step == 4:
        bullet_text.set_text(
            "• seeds avoid overlapping too much\n"
            "• pattern fills space evenly"
        )
    elif step == 5:
        bullet_text.set_text(
            "• seeds avoid overlapping too much\n"
            "• pattern fills space evenly\n"
            "• sunlight exposure can be balanced"
        )
    else:
        bullet_text.set_text(
            "• seeds avoid overlapping too much\n"
            "• pattern fills space evenly\n"
            "• sunlight exposure can be balanced\n"
            "• growth stays efficient and stable"
        )

    # ---------------------
    # left info panel
    # ---------------------
    if step == 0:
        left_info.set_text(
            "INTRO\n\n"
            "Plants often grow in patterns\n"
            "that look elegant and efficient."
        )
        story.set_text("Click to begin exploring golden-ratio-inspired patterns in nature.")
        story.set_color(TEXT)

    elif step == 1:
        left_info.set_text(
            "STEP 1\n\n"
            "A repeated angle can generate\n"
            "a growth pattern."
        )
        story.set_text("A simple repeated rotation can build a complex natural pattern.")
        story.set_color(TEXT)

    elif step == 2:
        left_info.set_text(
            "STEP 2\n\n"
            "The golden angle comes from\n"
            "the golden ratio φ."
        )
        story.set_text("The golden angle is closely linked to the golden ratio.")
        story.set_color(TEXT)

    elif step == 3:
        left_info.set_text(
            "STEP 3\n\n"
            "One way to express it is:\n\n"
            "360° / φ² ≈ 137.5°"
        )
        story.set_text("Now we can see how the special angle is obtained mathematically.")
        story.set_color(TEXT)

    elif step == 4:
        left_info.set_text(
            "STEP 4\n\n"
            "As more seeds appear,\n"
            "the spiral-like structure\n"
            "becomes visible."
        )
        story.set_text("Now the natural packing pattern begins to appear.")
        story.set_color(TEXT)

    elif step == 5:
        left_info.set_text(
            "STEP 5\n\n"
            "This arrangement is called\n"
            "phyllotaxis and helps spread\n"
            "elements more evenly."
        )
        story.set_text("Phyllotaxis is one of nature's most beautiful growth patterns.")
        story.set_color(TEXT)

    elif step == 6:
        left_info.set_text(
            "STEP 6\n\n"
            "The pattern is beautiful,\n"
            "but it is also efficient\n"
            "for packing and exposure."
        )
        story.set_text("The pattern is not only beautiful — it is also efficient.")
        story.set_color(TEXT)

    else:
        left_info.set_text(
            "FINAL IDEA\n\n"
            "A simple mathematical rule\n"
            "can create a natural pattern\n"
            "that looks alive and balanced."
        )
        story.set_text("FINAL MESSAGE: Mathematics helps organize beauty, structure, and efficiency in living patterns.")
        story.set_color(GOLD)

    fade_text(left_info, story)
    fig.canvas.draw_idle()

# initial draw
redraw()

plt.show()