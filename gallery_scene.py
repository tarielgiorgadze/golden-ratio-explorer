import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import Rectangle

# =========================
# PATHS
# =========================
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(CURRENT_DIR)

IMAGE_DIR_CANDIDATES = [
    os.path.join(CURRENT_DIR, "images"),
    os.path.join(PARENT_DIR, "images"),
    CURRENT_DIR,
]

def find_image_path(filename):
    for folder in IMAGE_DIR_CANDIDATES:
        path = os.path.join(folder, filename)
        if os.path.exists(path):
            return path
    return None

# =========================
# SETTINGS
# =========================
BG = "#020412"
TEXT = "#e2e8f0"
SUBTEXT = "#94a3b8"
PANEL = "#08101f"
BORDER = "#1e293b"
GOLD = "#facc15"

MAX_STEP = 6

# =========================
# HELPERS
# =========================
def load_image(filename):
    path = find_image_path(filename)
    if path is None:
        return None
    try:
        return mpimg.imread(path)
    except Exception:
        return None

def draw_placeholder(ax, title, face="#1f2937"):
    ax.add_patch(Rectangle((0, 0), 10, 8, facecolor=face, edgecolor="#334155", linewidth=1.5))
    ax.text(5, 4.2, title, color="white", fontsize=18, ha="center", fontweight="bold")
    ax.text(5, 3.4, "Image not found", color="#cbd5e1", fontsize=11, ha="center")
    ax.text(5, 2.8, "Put image in images/ folder", color="#94a3b8", fontsize=10, ha="center")

def setup_image_axes(ax, title, subtitle):
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.text(5, 7.45, title, color="white", fontsize=15, ha="center", fontweight="bold")
    ax.text(5, 6.95, subtitle, color="#cbd5e1", fontsize=10.5, ha="center")

def show_or_placeholder(ax, image, title, color):
    if image is not None:
        ax.imshow(image, extent=[0, 10, 0, 8], aspect="auto", zorder=1)
    else:
        draw_placeholder(ax, title, face=color)

# =========================
# LOAD IMAGES
# =========================
mona_img = load_image("mona_lisa.jpg")
parthenon_img = load_image("parthenon.jpg")
pyramid_img = load_image("pyramid.jpg")

# =========================
# FIGURE + LAYOUT
# =========================
fig = plt.figure(figsize=(15, 8), facecolor=BG)
gs = fig.add_gridspec(
    2, 2,
    width_ratios=[1, 1],
    height_ratios=[1, 1],
    left=0.04, right=0.97, top=0.91, bottom=0.08,
    wspace=0.12, hspace=0.18
)

ax_mona = fig.add_subplot(gs[0, 0])
ax_parth = fig.add_subplot(gs[0, 1])
ax_pyramid = fig.add_subplot(gs[1, 0])
ax_text = fig.add_subplot(gs[1, 1])

for ax in [ax_mona, ax_parth, ax_pyramid, ax_text]:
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
    "ART, DESIGN, AND THE GOLDEN RATIO",
    ha="center",
    color="white",
    fontsize=24,
    fontweight="bold"
)

fig.text(
    0.5, 0.935,
    "How famous artworks and structures are often discussed in connection with harmonious proportions",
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
# STAR BACKGROUND
# =========================
np.random.seed(31)
for ax, xlim, ylim, count in [
    (ax_mona, (0, 10), (0, 8), 30),
    (ax_parth, (0, 10), (0, 8), 30),
    (ax_pyramid, (0, 10), (0, 8), 30),
    (ax_text, (0, 10), (0, 8), 20),
]:
    xs = np.random.uniform(*xlim, count)
    ys = np.random.uniform(*ylim, count)
    ss = np.random.uniform(3, 10, count)
    aa = np.random.uniform(0.05, 0.18, count)
    for x, y, s, a in zip(xs, ys, ss, aa):
        ax.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# =========================
# AXES STYLING
# =========================
setup_image_axes(ax_mona, "Mona Lisa", "Often associated with balanced composition")
setup_image_axes(ax_parth, "Parthenon", "Frequently discussed in relation to ideal façade proportions")
setup_image_axes(ax_pyramid, "Ancient Pyramid Idea", "Modern interpretations sometimes compare pyramid geometry to φ-like proportions")

ax_text.set_xlim(0, 10)
ax_text.set_ylim(0, 8)
ax_text.set_xticks([])
ax_text.set_yticks([])
for spine in ax_text.spines.values():
    spine.set_visible(False)

ax_text.text(5, 7.45, "Interpretation", color="white", fontsize=15, ha="center", fontweight="bold")
ax_text.text(5, 6.95, "A careful way to talk about φ in art", color="#cbd5e1", fontsize=10.5, ha="center")

# =========================
# DRAW IMAGES / PLACEHOLDERS
# =========================
show_or_placeholder(ax_mona, mona_img, "Mona Lisa", "#3f2f2a")
show_or_placeholder(ax_parth, parthenon_img, "Parthenon", "#4b5563")
show_or_placeholder(ax_pyramid, pyramid_img, "Pyramid", "#6b4f2a")

# =========================
# SMALL NOTES UNDER IMAGES
# =========================
mona_note = ax_mona.text(5, 0.45, "", color=TEXT, fontsize=10.5, ha="center")
parth_note = ax_parth.text(5, 0.45, "", color=TEXT, fontsize=10.5, ha="center")
pyramid_note = ax_pyramid.text(5, 0.35, "", color=TEXT, fontsize=10.5, ha="center")

# =========================
# TEXT PANEL
# =========================
summary_text = ax_text.text(
    0.8, 5.9,
    "",
    color="#dbeafe",
    fontsize=12,
    va="top",
    ha="left"
)

# =========================
# ONLY RIGHT INFO PANEL
# =========================
right_panel = Rectangle(
    (0.71, 0.03), 0.24, 0.12,
    transform=fig.transFigure,
    color=PANEL, ec=BORDER, lw=1.2, alpha=0.92
)
fig.patches.append(right_panel)

right_info = fig.text(
    0.72, 0.135,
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

    mona_note.set_text("Balanced framing is often discussed in visual analysis." if step >= 1 else "")
    parth_note.set_text("Ideal proportion is a common theme in classical architecture." if step >= 2 else "")
    pyramid_note.set_text("Ancient forms are often compared through geometric proportion." if step >= 3 else "")

    if step == 0:
        summary_text.set_text(
            "In art and architecture, the golden ratio is often used as\n"
            "a way to discuss balance, framing, and harmony.\n\n"
            "Good academic style:\n"
            "use careful language,\n"
            "not exaggerated certainty."
        )
    elif step == 1:
        summary_text.set_text(
            "Mona Lisa:\n"
            "People often point to face placement,\n"
            "frame proportions, and compositional balance\n"
            "as being close to harmonious structure."
        )
    elif step == 2:
        summary_text.set_text(
            "Parthenon:\n"
            "It is frequently associated with ideal façade proportions.\n"
            "It is often used in educational discussions\n"
            "of harmony and visual balance."
        )
    elif step == 3:
        summary_text.set_text(
            "Ancient pyramids:\n"
            "Modern interpretations sometimes compare\n"
            "their geometry to elegant proportional ideas.\n"
            "Interesting idea, but not universally settled."
        )
    elif step == 4:
        summary_text.set_text(
            "Best academic conclusion:\n"
            "Humans often notice or prefer balanced proportions.\n"
            "Because of that, φ appears often in design analysis,\n"
            "visual theory, and discussions of harmony."
        )
    elif step == 5:
        summary_text.set_text(
            "The point is not forcing φ everywhere.\n"
            "The point is that mathematics gives us\n"
            "a language for proportion, balance,\n"
            "and visual structure."
        )
    else:
        summary_text.set_text(
            "Final message:\n"
            "Whether exact or approximate,\n"
            "proportional ideas help explain\n"
            "why some designs feel ordered and memorable."
        )

    if step == 0:
        right_info.set_text(
            "INSTRUCTIONS\n\n"
            "Click or press Right Arrow\n"
            "to go forward.\n\n"
            "Left Arrow = back\nR = reset"
        )
        story.set_text("Click to begin exploring proportional ideas in art and architecture.")
        story.set_color(TEXT)
    elif step == 1:
        right_info.set_text(
            "MONA LISA\n\n"
            "Often associated with\n"
            "compositional balance."
        )
        story.set_text("The Mona Lisa is often discussed as an example of balanced visual composition.")
        story.set_color(TEXT)
    elif step == 2:
        right_info.set_text(
            "PARTHENON\n\n"
            "Frequently used in discussions\n"
            "of ideal proportion."
        )
        story.set_text("Classical architecture is often analyzed through ideas of proportion and harmony.")
        story.set_color(TEXT)
    elif step == 3:
        right_info.set_text(
            "ANCIENT PYRAMIDS\n\n"
            "Sometimes interpreted through\n"
            "geometric proportion."
        )
        story.set_text("Ancient design is often connected to harmonious geometry, though claims should stay careful.")
        story.set_color(TEXT)
    elif step == 4:
        right_info.set_text(
            "BIG IDEA\n\n"
            "Mathematics gives us tools\n"
            "to compare shape and balance."
        )
        story.set_text("The value of φ here is not only historical — it also helps us think about aesthetic structure.")
        story.set_color(TEXT)
    elif step == 5:
        right_info.set_text(
            "WHY IT MATTERS\n\n"
            "Math helps explain why some\n"
            "forms seem visually satisfying."
        )
        story.set_text("Mathematics offers a language for discussing visual balance and human perception.")
        story.set_color(TEXT)
    else:
        right_info.set_text(
            "CONCLUSION\n\n"
            "The golden ratio is powerful not\n"
            "only as a number, but as an idea\n"
            "about proportion."
        )
        story.set_text("FINAL MESSAGE: Mathematics helps us describe the harmony people often see in art and design.")
        story.set_color(GOLD)

    fig.canvas.draw_idle()

redraw()
plt.show()