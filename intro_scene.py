import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from matplotlib.lines import Line2D
# =========================
# SETTINGS
# =========================
BG = "#020412"
TEXT = "#e2e8f0"
SUBTEXT = "#94a3b8"
GOLD = "#facc15"
GOLD2 = "#f59e0b"
CYAN = "#22d3ee"
WHITE = "#ffffff"

PHI = (1 + np.sqrt(5)) / 2
MAX_STEP = 5

# =========================
# FIGURE
# =========================
fig, ax = plt.subplots(figsize=(14, 8))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)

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

def redraw():
    global step

    # visibility by step
    show_segment = step >= 1
    show_labels = step >= 2
    show_formula = step >= 3
    show_circles = step >= 4

    main_segment.set_alpha(1.0 if show_segment else 0.0)
    short_tick.set_alpha(1.0 if show_segment else 0.0)
    left_tick.set_alpha(1.0 if show_segment else 0.0)
    right_tick.set_alpha(1.0 if show_segment else 0.0)

    label_a.set_alpha(1.0 if show_labels else 0.0)
    label_b.set_alpha(1.0 if show_labels else 0.0)
    label_ab.set_alpha(1.0 if show_labels else 0.0)

    formula.set_alpha(1.0 if show_formula else 0.0)
    phi_text.set_alpha(1.0 if show_formula else 0.0)

    for c in circles:
        c.set_alpha(1.0 if show_circles else 0.0)

    # panel/story text
    if step == 0:
        left_info.set_text(
            "INTRO\n\n"
            "This project explores\n"
            "how mathematics appears\n"
            "in beauty, structure,\n"
            "nature, and design."
        )
        right_info.set_text(
            "INSTRUCTIONS\n\n"
            "Click or press Right Arrow\n"
            "to go forward.\n\n"
            "Left Arrow = back\nR = reset"
        )
        story.set_text("Click to begin the introduction to the golden ratio.")
        story.set_color(TEXT)

    elif step == 1:
        left_info.set_text(
            "STEP 1\n\n"
            "Start with a line segment.\n"
            "We will divide it into\n"
            "two meaningful parts."
        )
        right_info.set_text(
            "VISUAL IDEA\n\n"
            "The golden ratio begins\n"
            "with proportion."
        )
        story.set_text("The story of the golden ratio begins with a simple segment.")
        story.set_color(TEXT)

    elif step == 2:
        left_info.set_text(
            "STEP 2\n\n"
            "Call the parts:\n\n"
            "a = long part\n"
            "b = short part"
        )
        right_info.set_text(
            "WHOLE AND PARTS\n\n"
            "The full segment is:\n\n"
            "a + b"
        )
        story.set_text("We label the pieces so we can compare the part to the whole.")
        story.set_color(TEXT)

    elif step == 3:
        left_info.set_text(
            "STEP 3\n\n"
            "Golden ratio condition:\n\n"
            "(a+b)/a = a/b = φ"
        )
        right_info.set_text(
            "MEANING\n\n"
            "The same ratio appears\n"
            "between the whole and the part."
        )
        story.set_text("The golden ratio is a balance where the whole and the part share the same proportion.")
        story.set_color(TEXT)

    elif step == 4:
        left_info.set_text(
            "STEP 4\n\n"
            "This proportion is often\n"
            "linked to harmony,\n"
            "balance, and elegance."
        )
        right_info.set_text(
            "SYMBOL\n\n"
            f"φ ≈ {PHI:.10f}\n\n"
            "An irrational constant."
        )
        story.set_text("The golden ratio is often associated with visual harmony and mathematical beauty.")
        story.set_color(TEXT)

    else:
        left_info.set_text(
            "FINAL IDEA\n\n"
            "Mathematics is not only\n"
            "about calculation.\n\n"
            "It also describes beauty."
        )
        right_info.set_text(
            "WHAT COMES NEXT\n\n"
            "Next scenes will show\n"
            "Fibonacci numbers,\n"
            "spirals, nature,\n"
            "and design."
        )
        story.set_text("FINAL MESSAGE: Mathematics can explain not only how the world works, but also why it looks beautiful.")
        story.set_color(GOLD)

    fig.canvas.draw_idle()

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
# STAR BACKGROUND
# =========================
np.random.seed(42)
star_x = np.random.uniform(0, 16, 220)
star_y = np.random.uniform(0, 9, 220)
star_sizes = np.random.uniform(4, 20, 220)
star_alpha = np.random.uniform(0.15, 0.9, 220)

for x, y, s, a in zip(star_x, star_y, star_sizes, star_alpha):
    ax.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

glow1 = Circle((2.2, 7.3), 1.0, color="#1e3a8a", alpha=0.10)
glow2 = Circle((13.8, 1.5), 1.2, color="#7c3aed", alpha=0.10)
glow3 = Circle((13.6, 7.2), 0.6, color=GOLD, alpha=0.20)
ax.add_patch(glow1)
ax.add_patch(glow2)
ax.add_patch(glow3)

# =========================
# TITLES
# =========================
ax.text(
    8, 7.7,
    "GOLDEN RATIO IN THE UNIVERSE",
    color="white",
    fontsize=26,
    fontweight="bold",
    ha="center",
    va="center"
)

ax.text(
    8, 7.0,
    "An interactive exploration of beauty, structure, nature, and mathematics",
    color="#cbd5e1",
    fontsize=12,
    ha="center",
    va="center"
)

ax.text(
    0.4, 8.55,
    "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
    color=SUBTEXT,
    fontsize=9,
    ha="left",
    va="center"
)

# =========================
# GOLDEN RATIO VISUAL
# =========================
segment_y = 4.8
segment_x0 = 3.0
segment_x1 = 13.0
segment_total = segment_x1 - segment_x0

long_part = segment_total / PHI
split_x = segment_x1 - long_part

main_segment = Line2D([segment_x0, segment_x1], [segment_y, segment_y], color=WHITE, linewidth=2.2, alpha=0.0)
short_tick = Line2D([split_x, split_x], [segment_y - 0.35, segment_y + 0.35], color=CYAN, linewidth=2.2, alpha=0.0)
left_tick = Line2D([segment_x0, segment_x0], [segment_y - 0.25, segment_y + 0.25], color=WHITE, linewidth=1.8, alpha=0.0)
right_tick = Line2D([segment_x1, segment_x1], [segment_y - 0.25, segment_y + 0.25], color=WHITE, linewidth=1.8, alpha=0.0)

ax.add_line(main_segment)
ax.add_line(short_tick)
ax.add_line(left_tick)
ax.add_line(right_tick)

label_a = ax.text((split_x + segment_x1) / 2, segment_y + 0.48, "a", color=GOLD, fontsize=15, ha="center", alpha=0.0)
label_b = ax.text((segment_x0 + split_x) / 2, segment_y + 0.48, "b", color=CYAN, fontsize=15, ha="center", alpha=0.0)
label_ab = ax.text((segment_x0 + segment_x1) / 2, segment_y - 0.75, "a + b", color=TEXT, fontsize=14, ha="center", alpha=0.0)

formula = ax.text(
    8, 3.5,
    r"$\frac{a+b}{a} = \frac{a}{b} = \varphi \approx 1.6180339887$",
    color=GOLD,
    fontsize=24,
    ha="center",
    va="center",
    alpha=0.0
)

phi_text = ax.text(
    8, 2.5,
    "The golden ratio is a proportion often associated with harmony and balance.",
    color=TEXT,
    fontsize=13,
    ha="center",
    va="center",
    alpha=0.0
)

# =========================
# DECORATIVE GOLD CIRCLES
# =========================
circles = []
circle_centers = [(4.2, 2.2), (5.6, 1.8), (7.2, 1.5), (9.2, 1.8), (11.0, 2.3)]
circle_radii = [0.18, 0.26, 0.36, 0.52, 0.74]

for (cx, cy), r in zip(circle_centers, circle_radii):
    c = Circle((cx, cy), r, edgecolor=GOLD2, facecolor="none", linewidth=1.8, alpha=0.0)
    ax.add_patch(c)
    circles.append(c)

# =========================
# INFO PANELS
# =========================
left_panel_bg = Rectangle((0.04, 0.05), 0.23, 0.16, transform=fig.transFigure,
                          color="#08101f", ec="#1e293b", lw=1.2, alpha=0.92)
right_panel_bg = Rectangle((0.74, 0.05), 0.22, 0.16, transform=fig.transFigure,
                           color="#08101f", ec="#1e293b", lw=1.2, alpha=0.92)

fig.patches.append(left_panel_bg)
fig.patches.append(right_panel_bg)

left_info = fig.text(
    0.05, 0.19,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

right_info = fig.text(
    0.75, 0.19,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

story = fig.text(
    0.5, 0.03,
    "",
    ha="center",
    color=TEXT,
    fontsize=12
)

# initial draw
redraw()

plt.show()
