import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import tkinter as tk
from tkinter import simpledialog

# =========================
# SETTINGS
# =========================
BG = "#020412"
TEXT = "#e2e8f0"
SUBTEXT = "#94a3b8"
WHITE = "#ffffff"
PANEL = "#08101f"
BORDER = "#1e293b"

CYAN = "#22d3ee"
GOLD = "#facc15"
GREEN = "#4ade80"
RED = "#ef4444"

PHI = (1 + np.sqrt(5)) / 2
GOLDEN_ANGLE_DEG = 360 * (1 - 1 / PHI)

TOTAL_SEEDS = 900
MAX_STEP = 5
step = 0

# =========================
# USER INPUT
# =========================
def get_user_angle():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    angle = simpledialog.askfloat(
        "Choose an angle",
        "Enter any angle in degrees for comparison:\n\nExample: 120",
        minvalue=0.1,
        maxvalue=359.9,
        parent=root
    )

    root.destroy()

    if angle is None:
        return 120.0
    return angle

USER_ANGLE_DEG = get_user_angle()
USER_ANGLE_RAD = np.deg2rad(USER_ANGLE_DEG)
GOLDEN_ANGLE_RAD = np.deg2rad(GOLDEN_ANGLE_DEG)

# =========================
# HELPERS
# =========================
def generate_pattern(angle_rad, total_seeds):
    xs, ys, sizes = [], [], []
    for n in range(total_seeds):
        r = 0.62 * np.sqrt(n)
        theta = n * angle_rad
        xs.append(r * np.cos(theta))
        ys.append(r * np.sin(theta))
        sizes.append(10 + 0.02 * n)
    return np.array(xs), np.array(ys), np.array(sizes)

user_x, user_y, user_sizes = generate_pattern(USER_ANGLE_RAD, TOTAL_SEEDS)
gold_x, gold_y, gold_sizes = generate_pattern(GOLDEN_ANGLE_RAD, TOTAL_SEEDS)

# =========================
# FIGURE
# =========================
fig = plt.figure(figsize=(15, 8), facecolor=BG)
gs = fig.add_gridspec(
    1, 2,
    left=0.04, right=0.97, top=0.88, bottom=0.12,
    wspace=0.08
)

ax_left = fig.add_subplot(gs[0, 0])
ax_right = fig.add_subplot(gs[0, 1])

for ax in [ax_left, ax_right]:
    ax.set_facecolor(BG)
    ax.set_xlim(-20, 20)
    ax.set_ylim(-20, 20)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

# =========================
# TITLES
# =========================
fig.text(
    0.5, 0.95,
    "ANGLE COMPARISON: USER INPUT vs GOLDEN ANGLE",
    ha="center",
    color="white",
    fontsize=23,
    fontweight="bold"
)

fig.text(
    0.5, 0.915,
    "See how different repeated rotations affect the overall growth pattern",
    ha="center",
    color=SUBTEXT,
    fontsize=12
)

fig.text(
    0.04, 0.975,
    "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
    ha="left",
    color=SUBTEXT,
    fontsize=9
)

ax_left.text(
    0, 18.5,
    f"Your Angle: {USER_ANGLE_DEG:.3f}°",
    color=CYAN,
    fontsize=16,
    ha="center",
    fontweight="bold"
)

ax_left.text(
    0, 17.2,
    "Pattern generated from your chosen angle",
    color="#cbd5e1",
    fontsize=11,
    ha="center"
)

ax_right.text(
    0, 18.5,
    f"Golden Angle: {GOLDEN_ANGLE_DEG:.3f}°",
    color=GOLD,
    fontsize=16,
    ha="center",
    fontweight="bold"
)

ax_right.text(
    0, 17.2,
    "Pattern generated from the golden angle",
    color="#cbd5e1",
    fontsize=11,
    ha="center"
)

# =========================
# STAR BACKGROUND
# =========================
np.random.seed(17)
for ax in [ax_left, ax_right]:
    xs = np.random.uniform(-20, 20, 90)
    ys = np.random.uniform(-20, 20, 90)
    ss = np.random.uniform(3, 12, 90)
    aa = np.random.uniform(0.08, 0.35, 90)
    for x, y, s, a in zip(xs, ys, ss, aa):
        ax.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# =========================
# SCATTERS
# =========================
left_scatter = ax_left.scatter([], [], s=[], c=[], alpha=0.9)
right_scatter = ax_right.scatter([], [], s=[], c=[], alpha=0.9)

left_note = ax_left.text(
    0, -18.3,
    "",
    color=TEXT,
    fontsize=11,
    ha="center"
)

right_note = ax_right.text(
    0, -18.3,
    "",
    color=TEXT,
    fontsize=11,
    ha="center"
)

# =========================
# INFO PANELS
# =========================
left_panel = FancyBboxPatch(
    (0.05, 0.02), 0.26, 0.10,
    boxstyle="round,pad=0.012,rounding_size=0.02",
    transform=fig.transFigure,
    facecolor=PANEL,
    edgecolor=BORDER,
    linewidth=1.4,
    alpha=0.96
)
fig.patches.append(left_panel)

right_panel = FancyBboxPatch(
    (0.69, 0.02), 0.26, 0.10,
    boxstyle="round,pad=0.012,rounding_size=0.02",
    transform=fig.transFigure,
    facecolor=PANEL,
    edgecolor=BORDER,
    linewidth=1.4,
    alpha=0.96
)
fig.patches.append(right_panel)

left_info = fig.text(
    0.06, 0.125,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

right_info = fig.text(
    0.70, 0.125,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

story = fig.text(
    0.5, 0.015,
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

    seed_count_map = {
        0: 0,
        1: 40,
        2: 120,
        3: 280,
        4: 550,
        5: TOTAL_SEEDS,
    }
    seed_count = seed_count_map.get(step, TOTAL_SEEDS)

    if seed_count > 0:
        left_colors = np.linspace(0.15, 1.0, seed_count)
        right_colors = np.linspace(0.15, 1.0, seed_count)

        left_scatter.set_offsets(np.column_stack((user_x[:seed_count], user_y[:seed_count])))
        left_scatter.set_sizes(user_sizes[:seed_count])
        left_scatter.set_array(left_colors)
        left_scatter.set_cmap("winter")

        right_scatter.set_offsets(np.column_stack((gold_x[:seed_count], gold_y[:seed_count])))
        right_scatter.set_sizes(gold_sizes[:seed_count])
        right_scatter.set_array(right_colors)
        right_scatter.set_cmap("plasma")

        left_note.set_text(f"Visible seeds: {seed_count}")
        right_note.set_text(f"Visible seeds: {seed_count}")
    else:
        left_scatter.set_offsets(np.empty((0, 2)))
        left_scatter.set_sizes(np.array([]))
        left_scatter.set_array(np.array([]))

        right_scatter.set_offsets(np.empty((0, 2)))
        right_scatter.set_sizes(np.array([]))
        right_scatter.set_array(np.array([]))

        left_note.set_text("")
        right_note.set_text("")

    if step == 0:
        left_info.set_text(
            "YOUR INPUT\n\n"
            f"You chose {USER_ANGLE_DEG:.3f}°.\n"
            "We will compare it directly\n"
            "with the golden angle."
        )
        right_info.set_text(
            "TARGET\n\n"
            f"Golden angle ≈ {GOLDEN_ANGLE_DEG:.3f}°.\n"
            "This angle is famous for\n"
            "efficient distribution."
        )
        story.set_text("Click to begin the comparison.")
        story.set_color(TEXT)

    elif step == 1:
        left_info.set_text(
            "STEP 1\n\n"
            "At first, both patterns may\n"
            "look reasonable with only a\n"
            "small number of seeds."
        )
        right_info.set_text(
            "OBSERVATION\n\n"
            "The difference becomes clearer\n"
            "only after more seeds appear."
        )
        story.set_text("Small samples do not reveal the full story yet.")
        story.set_color(TEXT)

    elif step == 2:
        left_info.set_text(
            "STEP 2\n\n"
            "Your angle starts creating its\n"
            "own visible structure."
        )
        right_info.set_text(
            "STEP 2\n\n"
            "The golden angle continues to\n"
            "spread points more evenly."
        )
        story.set_text("Now the effect of repeated rotation begins to show.")
        story.set_color(TEXT)

    elif step == 3:
        left_info.set_text(
            "STEP 3\n\n"
            "Some angles create noticeable\n"
            "bands, clusters, or repeated\n"
            "alignment patterns."
        )
        right_info.set_text(
            "STEP 3\n\n"
            "The golden angle avoids simple\n"
            "repetition because it is tied\n"
            "to an irrational ratio."
        )
        story.set_text("This is where the real visual difference starts to appear.")
        story.set_color(TEXT)

    elif step == 4:
        left_info.set_text(
            "STEP 4\n\n"
            "Your chosen angle may produce\n"
            "more overlap or directional\n"
            "grouping."
        )
        right_info.set_text(
            "STEP 4\n\n"
            "The golden angle tends to fill\n"
            "space with a more balanced,\n"
            "organic distribution."
        )
        story.set_text("The golden angle usually gives a more efficient packing pattern.")
        story.set_color(TEXT)

    else:
        left_info.set_text(
            "FINAL IDEA\n\n"
            f"Angle {USER_ANGLE_DEG:.3f}°\n"
            "creates one possible pattern —\n"
            "but not the most even one."
        )
        right_info.set_text(
            "FINAL IDEA\n\n"
            "The golden angle stands out\n"
            "because it reduces simple\n"
            "repetition and clustering."
        )
        story.set_text("FINAL MESSAGE: Not every angle grows equally well.")
        story.set_color(GOLD)

    fig.canvas.draw_idle()

# =========================
# CONTROLS
# =========================
def toggle_fullscreen(event=None):
    try:
        manager = plt.get_current_fig_manager()
        manager.full_screen_toggle()
    except Exception:
        pass

def on_key(event):
    global step
    if event.key == "right":
        step = min(step + 1, MAX_STEP)
        redraw()
    elif event.key == "left":
        step = max(step - 1, 0)
        redraw()
    elif event.key == "r":
        step = 0
        redraw()
    elif event.key == "escape":
        plt.close(fig)
    elif event.key == "f11":
        toggle_fullscreen()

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
# START
# =========================
redraw()
plt.show()