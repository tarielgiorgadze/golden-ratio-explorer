import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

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
PANEL = "#08101f"
BORDER = "#1e293b"

PHI = (1 + np.sqrt(5)) / 2
MAX_STEP = 6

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

    # visibility maps
    show_segment = step >= 1
    show_labels = step >= 2
    show_formula1 = step >= 3
    show_formula2 = step >= 4
    show_formula3 = step >= 5
    show_formula4 = step >= 6

    # segment diagram
    main_segment.set_alpha(1.0 if show_segment else 0.0)
    left_tick.set_alpha(1.0 if show_segment else 0.0)
    right_tick.set_alpha(1.0 if show_segment else 0.0)
    split_tick.set_alpha(1.0 if show_segment else 0.0)

    rect_a.set_alpha(0.7 if show_segment else 0.0)
    rect_b.set_alpha(0.7 if show_segment else 0.0)

    label_a.set_alpha(1.0 if show_labels else 0.0)
    label_b.set_alpha(1.0 if show_labels else 0.0)
    label_whole.set_alpha(1.0 if show_labels else 0.0)

    # formulas
    formula1.set_alpha(1.0 if show_formula1 else 0.0)
    formula2.set_alpha(1.0 if show_formula2 else 0.0)
    formula3.set_alpha(1.0 if show_formula3 else 0.0)
    formula4.set_alpha(1.0 if show_formula4 else 0.0)

    # panels / story
    if step == 0:
        left_info.set_text(
            "INTRO\n\n"
            "We want to divide a line\n"
            "in a very special way."
        )
        right_info.set_text(
            "INSTRUCTIONS\n\n"
            "Click or press Right Arrow\n"
            "to go forward.\n\n"
            "Left Arrow = back\nR = reset"
        )
        story.set_text("Click to begin the mathematical definition of the golden ratio.")
        story.set_color(TEXT)

    elif step == 1:
        left_info.set_text(
            "STEP 1\n\n"
            "Take a segment and split it\n"
            "into two parts."
        )
        right_info.set_text(
            "VISUAL IDEA\n\n"
            "The long part and short part\n"
            "will be related by one ratio."
        )
        story.set_text("We begin with a single line segment divided into two parts.")
        story.set_color(TEXT)

    elif step == 2:
        left_info.set_text(
            "STEP 2\n\n"
            "Call the long part a\n"
            "and the short part b."
        )
        right_info.set_text(
            "WHOLE SEGMENT\n\n"
            "The full segment length is:\n\n"
            "a + b"
        )
        story.set_text("Now we name the two pieces and compare them to the whole.")
        story.set_color(TEXT)

    elif step == 3:
        left_info.set_text(
            "STEP 3\n\n"
            "Golden ratio condition:\n\n"
            "whole / long = long / short"
        )
        right_info.set_text(
            "PROPORTION\n\n"
            "This is the key balance:\n"
            "the part mirrors the whole."
        )
        story.set_text("The golden ratio appears when the whole-to-long ratio equals the long-to-short ratio.")
        story.set_color(TEXT)

    elif step == 4:
        left_info.set_text(
            "STEP 4\n\n"
            "We name this ratio φ.\n\n"
            "So:\n"
            "a / b = φ"
        )
        right_info.set_text(
            "SYMBOL\n\n"
            "φ (phi) is the standard symbol\n"
            "for the golden ratio."
        )
        story.set_text("We denote this special proportion by the symbol φ.")
        story.set_color(TEXT)

    elif step == 5:
        left_info.set_text(
            "STEP 5\n\n"
            "Using algebra, we get:\n\n"
            "1 + 1/φ = φ"
        )
        right_info.set_text(
            "SELF-SIMILARITY\n\n"
            "This ratio repeats itself\n"
            "inside the same structure."
        )
        story.set_text("The defining proportion leads to a self-repeating algebraic relationship.")
        story.set_color(TEXT)

    else:
        left_info.set_text(
            "FINAL RESULT\n\n"
            "φ² = φ + 1\n\n"
            "φ = (1 + √5) / 2"
        )
        right_info.set_text(
            "NUMERICAL VALUE\n\n"
            f"φ ≈ {PHI:.10f}\n\n"
            "This is the golden ratio."
        )
        story.set_text("FINAL IDEA: The golden ratio is a proportion where the part reflects the whole.")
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
np.random.seed(11)
star_x = np.random.uniform(0, 16, 180)
star_y = np.random.uniform(0, 9, 180)
star_s = np.random.uniform(3, 16, 180)
star_a = np.random.uniform(0.12, 0.8, 180)

for x, y, s, a in zip(star_x, star_y, star_s, star_a):
    ax.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# =========================
# TITLES
# =========================
ax.text(
    8, 8.2,
    "WHAT IS THE GOLDEN RATIO?",
    color="white",
    fontsize=24,
    fontweight="bold",
    ha="center",
    va="center"
)

ax.text(
    8, 7.7,
    "A special proportion that repeats itself inside the whole",
    color="#cbd5e1",
    fontsize=12,
    ha="center",
    va="center"
)

ax.text(
    0.4, 8.7,
    "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
    color=SUBTEXT,
    fontsize=9,
    ha="left"
)

# =========================
# MAIN SEGMENT DIAGRAM
# =========================
segment_y = 5.6
segment_x0 = 2.2
segment_x1 = 13.8
total_len = segment_x1 - segment_x0
long_part = total_len / PHI
split_x = segment_x1 - long_part

main_segment = Line2D([segment_x0, segment_x1], [segment_y, segment_y], color=WHITE, linewidth=2.5, alpha=0.0)
left_tick = Line2D([segment_x0, segment_x0], [segment_y - 0.25, segment_y + 0.25], color=WHITE, linewidth=2.0, alpha=0.0)
right_tick = Line2D([segment_x1, segment_x1], [segment_y - 0.25, segment_y + 0.25], color=WHITE, linewidth=2.0, alpha=0.0)
split_tick = Line2D([split_x, split_x], [segment_y - 0.35, segment_y + 0.35], color=CYAN, linewidth=2.4, alpha=0.0)

ax.add_line(main_segment)
ax.add_line(left_tick)
ax.add_line(right_tick)
ax.add_line(split_tick)

label_a = ax.text((split_x + segment_x1) / 2, segment_y + 0.5, "a", color=GOLD, fontsize=16, ha="center", alpha=0.0)
label_b = ax.text((segment_x0 + split_x) / 2, segment_y + 0.5, "b", color=CYAN, fontsize=16, ha="center", alpha=0.0)
label_whole = ax.text((segment_x0 + segment_x1) / 2, segment_y - 0.7, "a + b", color=TEXT, fontsize=15, ha="center", alpha=0.0)

rect_b = Rectangle((segment_x0, 4.45), split_x - segment_x0, 0.35, facecolor=CYAN, edgecolor="none", alpha=0.0)
rect_a = Rectangle((split_x, 4.45), segment_x1 - split_x, 0.35, facecolor=GOLD2, edgecolor="none", alpha=0.0)
ax.add_patch(rect_b)
ax.add_patch(rect_a)

# =========================
# FORMULAS
# =========================
formula1 = ax.text(
    8, 3.8,
    r"$\frac{a+b}{a} = \frac{a}{b}$",
    color=GOLD,
    fontsize=24,
    ha="center",
    alpha=0.0
)

formula2 = ax.text(
    8, 3.0,
    r"Let $\frac{a}{b} = \varphi$",
    color=TEXT,
    fontsize=18,
    ha="center",
    alpha=0.0
)

formula3 = ax.text(
    8, 2.15,
    r"$1 + \frac{1}{\varphi} = \varphi \quad \Rightarrow \quad \varphi^2 = \varphi + 1$",
    color=CYAN,
    fontsize=18,
    ha="center",
    alpha=0.0
)

formula4 = ax.text(
    8, 1.2,
    r"$\varphi = \frac{1+\sqrt{5}}{2} \approx 1.6180339887$",
    color=GOLD,
    fontsize=22,
    ha="center",
    alpha=0.0
)

# =========================
# INFO PANELS
# =========================
left_panel = Rectangle((0.03, 0.05), 0.23, 0.18, transform=fig.transFigure,
                       color=PANEL, ec=BORDER, lw=1.2, alpha=0.92)
right_panel = Rectangle((0.74, 0.05), 0.22, 0.18, transform=fig.transFigure,
                        color=PANEL, ec=BORDER, lw=1.2, alpha=0.92)

fig.patches.append(left_panel)
fig.patches.append(right_panel)

left_info = fig.text(
    0.04, 0.21,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

right_info = fig.text(
    0.75, 0.21,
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