import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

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
GOLD2 = "#f59e0b"
RED = "#ef4444"
GREEN = "#4ade80"
PURPLE = "#8b5cf6"

PHI = (1 + np.sqrt(5)) / 2
GOLDEN_RATIO_POINT = 1 / PHI   # ≈ 0.618

MAX_STEP = 6
step = 0

# =========================
# FIGURE
# =========================
fig = plt.figure(figsize=(14, 8), facecolor=BG)
gs = fig.add_gridspec(
    2, 1,
    height_ratios=[3.2, 1.25],
    left=0.05, right=0.97, top=0.90, bottom=0.10,
    hspace=0.18
)

ax_main = fig.add_subplot(gs[0, 0])
ax_eq = fig.add_subplot(gs[1, 0])

for ax in [ax_main, ax_eq]:
    ax.set_facecolor(BG)

# =========================
# AXIS SETUP
# =========================
ax_main.set_xlim(0, 100)
ax_main.set_ylim(0, 10)
ax_main.set_xticks([])
ax_main.set_yticks([])
for spine in ax_main.spines.values():
    spine.set_visible(False)

ax_eq.set_xlim(0, 100)
ax_eq.set_ylim(0, 10)
ax_eq.set_xticks([])
ax_eq.set_yticks([])
for spine in ax_eq.spines.values():
    spine.set_visible(False)

# =========================
# TITLE
# =========================
fig.text(
    0.5, 0.955,
    "GOLDEN RATIO IN MUSIC",
    ha="center",
    color="white",
    fontsize=24,
    fontweight="bold"
)

fig.text(
    0.5, 0.925,
    "How timing, climax, and balance in music can align with φ ≈ 0.618",
    ha="center",
    color=SUBTEXT,
    fontsize=12
)

fig.text(
    0.05, 0.972,
    "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
    ha="left",
    color=SUBTEXT,
    fontsize=9
)

# =========================
# STAR BACKGROUND
# =========================
np.random.seed(11)
star_x = np.random.uniform(0, 100, 120)
star_y = np.random.uniform(0, 10, 120)
star_s = np.random.uniform(4, 14, 120)
star_a = np.random.uniform(0.08, 0.35, 120)

for x, y, s, a in zip(star_x, star_y, star_s, star_a):
    ax_main.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# =========================
# MAIN TIMELINE
# =========================
timeline_y = 5.0
timeline_start = 8
timeline_end = 92
phi_x = timeline_start + GOLDEN_RATIO_POINT * (timeline_end - timeline_start)

# glow line
for lw, alpha in [(10, 0.05), (6, 0.08), (3, 0.14)]:
    ax_main.plot(
        [timeline_start, timeline_end],
        [timeline_y, timeline_y],
        color=CYAN,
        linewidth=lw,
        alpha=alpha,
        zorder=1
    )

timeline_line, = ax_main.plot(
    [timeline_start, timeline_end],
    [timeline_y, timeline_y],
    color=WHITE,
    linewidth=2.4,
    zorder=3
)

# timeline endpoints
ax_main.scatter(
    [timeline_start, timeline_end],
    [timeline_y, timeline_y],
    s=35,
    color=WHITE,
    alpha=0.9,
    zorder=4
)

# phi marker
phi_line = ax_main.plot(
    [phi_x, phi_x], [2.2, 7.8],
    color=GOLD, linestyle="--", linewidth=2.2, zorder=2
)[0]

phi_glow = ax_main.plot(
    [phi_x, phi_x], [2.2, 7.8],
    color=GOLD, linewidth=8, alpha=0.08, zorder=1
)[0]

phi_label = ax_main.text(
    phi_x, 8.15,
    "φ point ≈ 61.8%",
    color=GOLD,
    fontsize=11,
    ha="center",
    fontweight="bold"
)

# section labels
start_label = ax_main.text(timeline_start, 3.9, "Beginning", color=SUBTEXT, fontsize=10, ha="left")
mid_label = ax_main.text((timeline_start + timeline_end) / 2, 3.9, "Development", color=SUBTEXT, fontsize=10, ha="center")
end_label = ax_main.text(timeline_end, 3.9, "Ending", color=SUBTEXT, fontsize=10, ha="right")

# playhead
playhead_glow = ax_main.scatter([], [], s=520, color=CYAN, alpha=0.10, zorder=4)
playhead = ax_main.scatter([], [], s=90, color=CYAN, edgecolors="white", linewidths=0.7, zorder=6)

# climax marker
climax_glow = ax_main.scatter([], [], s=900, color=RED, alpha=0.0, zorder=4)
climax = ax_main.scatter([], [], s=120, color=RED, edgecolors="white", linewidths=0.7, zorder=7)

# wave-like decorative curve
wave_x = np.linspace(timeline_start, timeline_end, 400)
wave_y = 6.6 + 0.28 * np.sin(np.linspace(0, 8 * np.pi, 400))
wave_line, = ax_main.plot(wave_x, wave_y, color=PURPLE, linewidth=1.6, alpha=0.0, zorder=2)

# =========================
# TOP ANNOTATIONS
# =========================
main_note = ax_main.text(
    50, 1.25,
    "",
    color=TEXT,
    fontsize=12,
    ha="center"
)

# =========================
# EQUALIZER PANEL
# =========================
ax_eq.text(
    50, 9.2,
    "Dynamic Energy Profile",
    color="white",
    fontsize=15,
    ha="center",
    fontweight="bold"
)

ax_eq.text(
    50, 8.25,
    "A stylized visualization of musical intensity across time",
    color=SUBTEXT,
    fontsize=11,
    ha="center"
)

bar_positions = np.linspace(10, 90, 18)
bars = ax_eq.bar(
    bar_positions,
    np.zeros_like(bar_positions),
    width=2.4,
    color=GREEN,
    alpha=0.85,
    zorder=3
)

# faint baseline
ax_eq.plot([8, 92], [1.0, 1.0], color=BORDER, linewidth=1.2, zorder=1)

# =========================
# INFO PANELS
# =========================
left_panel = FancyBboxPatch(
    (0.05, 0.008), 0.27, 0.08,
    boxstyle="round,pad=0.012,rounding_size=0.02",
    transform=fig.transFigure,
    facecolor=PANEL,
    edgecolor=BORDER,
    linewidth=1.4,
    alpha=0.96
)
fig.patches.append(left_panel)

# left_accent = FancyBboxPatch(
#     (0.06, 0.116), 0.08, 0.006,
#     boxstyle="round,pad=0.002,rounding_size=0.004",
#     transform=fig.transFigure,
#     facecolor=CYAN,
#     edgecolor="none",
#     alpha=0.95
# # )
# fig.patches.append(left_accent)

right_panel = FancyBboxPatch(
    (0.69, 0.008), 0.27, 0.08,
    boxstyle="round,pad=0.012,rounding_size=0.02",
    transform=fig.transFigure,
    facecolor=PANEL,
    edgecolor=BORDER,
    linewidth=1.4,
    alpha=0.96
)
fig.patches.append(right_panel)

# right_accent = FancyBboxPatch(
#     (0.70, 0.116), 0.08, 0.006,
#     boxstyle="round,pad=0.002,rounding_size=0.004",
#     transform=fig.transFigure,
#     edgecolor="none",
#     alpha=0.95
# # )
# fig.patches.append(right_accent)

left_info = fig.text(
    0.06, 0.111,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

right_info = fig.text(
    0.70, 0.111,
    "",
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

story = fig.text(
    0.5, 0.086,
    "",
    ha="center",
    color=TEXT,
    fontsize=12
)

# =========================
# HELPERS
# =========================
def toggle_fullscreen(event=None):
    try:
        manager = plt.get_current_fig_manager()
        manager.full_screen_toggle()
    except Exception:
        pass

def fade_text(*artists, steps=7, pause=0.012):
    for artist in artists:
        artist.set_alpha(0.0)
    for alpha in np.linspace(0.0, 1.0, steps):
        for artist in artists:
            artist.set_alpha(alpha)
        fig.canvas.draw_idle()
        plt.pause(pause)

def set_playhead(x=None):
    if x is None:
        playhead.set_offsets(np.empty((0, 2)))
        playhead_glow.set_offsets(np.empty((0, 2)))
    else:
        playhead.set_offsets([[x, timeline_y]])
        playhead_glow.set_offsets([[x, timeline_y]])

def set_climax(x=None, glow_alpha=0.0):
    if x is None:
        climax.set_offsets(np.empty((0, 2)))
        climax_glow.set_offsets(np.empty((0, 2)))
        climax_glow.set_alpha(0.0)
    else:
        climax.set_offsets([[x, timeline_y]])
        climax_glow.set_offsets([[x, timeline_y]])
        climax_glow.set_alpha(glow_alpha)

# =========================
# REDRAW
# =========================
def redraw():
    global step

    # ---------------------
    # main timeline states
    # ---------------------
    if step == 0:
        set_playhead(None)
        set_climax(None)
        wave_line.set_alpha(0.0)
        main_note.set_text("Click to explore how musical timing can be connected to φ.")
        phi_label.set_alpha(0.35)

    elif step == 1:
        set_playhead(22)
        set_climax(None)
        wave_line.set_alpha(0.0)
        main_note.set_text("A piece of music unfolds across time like a structured journey.")
        phi_label.set_alpha(0.45)

    elif step == 2:
        set_playhead(43)
        set_climax(None)
        wave_line.set_alpha(0.35)
        main_note.set_text("Musical energy rises and falls, building expectation and release.")
        phi_label.set_alpha(0.55)

    elif step == 3:
        set_playhead(phi_x)
        set_climax(None)
        wave_line.set_alpha(0.55)
        main_note.set_text("The golden-ratio point appears near 61.8% of the whole form.")
        phi_label.set_alpha(1.0)

    elif step == 4:
        set_playhead(phi_x)
        set_climax(phi_x, glow_alpha=0.14)
        wave_line.set_alpha(0.65)
        main_note.set_text("A climax placed near φ can feel natural, balanced, and powerful.")
        phi_label.set_alpha(1.0)

    elif step == 5:
        set_playhead(78)
        set_climax(phi_x, glow_alpha=0.18)
        wave_line.set_alpha(0.72)
        main_note.set_text("Even after the peak, the structure still feels organized and coherent.")
        phi_label.set_alpha(1.0)

    else:
        set_playhead(timeline_end)
        set_climax(phi_x, glow_alpha=0.22)
        wave_line.set_alpha(0.78)
        main_note.set_text("Mathematical proportion can support emotional timing in music.")
        phi_label.set_alpha(1.0)

    # ---------------------
    # equalizer bars
    # ---------------------
    if step == 0:
        heights = np.array([0.8, 1.2, 1.1, 1.4, 1.0, 1.3, 1.2, 1.1, 1.0, 1.2, 1.1, 1.0, 1.2, 1.1, 1.0, 1.2, 1.1, 0.9])
    elif step == 1:
        heights = np.array([1.0, 1.6, 1.4, 2.1, 1.8, 2.0, 1.7, 2.2, 1.9, 2.0, 1.8, 1.7, 1.9, 1.8, 1.6, 1.7, 1.4, 1.2])
    elif step == 2:
        heights = np.array([1.2, 1.8, 2.0, 2.5, 2.7, 3.1, 3.3, 3.8, 4.0, 4.2, 3.9, 3.6, 3.4, 3.0, 2.8, 2.4, 2.0, 1.5])
    elif step == 3:
        heights = np.array([1.0, 1.5, 1.8, 2.3, 2.8, 3.4, 4.2, 5.2, 6.2, 6.8, 5.3, 4.3, 3.6, 3.0, 2.6, 2.0, 1.6, 1.2])
    elif step == 4:
        heights = np.array([1.0, 1.3, 1.6, 2.0, 2.8, 3.8, 4.8, 6.1, 8.2, 7.0, 5.2, 4.0, 3.2, 2.7, 2.3, 1.9, 1.5, 1.1])
    elif step == 5:
        heights = np.array([1.0, 1.2, 1.5, 1.8, 2.3, 3.0, 3.7, 4.4, 5.8, 5.1, 4.3, 3.7, 3.0, 2.5, 2.2, 1.8, 1.4, 1.1])
    else:
        heights = np.array([1.1, 1.4, 1.7, 2.1, 2.6, 3.2, 3.9, 4.8, 6.6, 5.8, 4.8, 4.0, 3.3, 2.8, 2.4, 2.0, 1.6, 1.2])

    for bar, h in zip(bars, heights):
        bar.set_height(h)
        bar.set_y(1.0)

    for i, bar in enumerate(bars):
        if i in [7, 8, 9]:
            bar.set_color(GOLD2 if step >= 3 else GREEN)
        else:
            bar.set_color(GREEN)

    # ---------------------
    # info panels
    # ---------------------
    if step == 0:
        left_info.set_text(
            "INTRO\n\n"
            "Music can be studied not only\n"
            "through sound, but also through\n"
            "form, timing, and structure."
        )
        right_info.set_text(
            "IDEA\n\n"
            "One famous proportion is φ.\n"
            "Its key point is about 61.8%\n"
            "through the whole piece."
        )
        story.set_text("Click to begin the musical interpretation of the golden ratio.")
        story.set_color(TEXT)

    elif step == 1:
        left_info.set_text(
            "STEP 1\n\n"
            "A composition moves forward\n"
            "through time like a journey\n"
            "from opening to ending."
        )
        right_info.set_text(
            "VISUAL\n\n"
            "The cyan dot acts like a\n"
            "playhead moving through the\n"
            "musical timeline."
        )
        story.set_text("We first imagine music as a timeline with direction and flow.")
        story.set_color(TEXT)

    elif step == 2:
        left_info.set_text(
            "STEP 2\n\n"
            "Energy in music does not stay\n"
            "flat. It rises, gathers force,\n"
            "and then releases."
        )
        right_info.set_text(
            "GRAPHIC\n\n"
            "The lower bars represent a\n"
            "stylized energy profile rather\n"
            "than exact audio data."
        )
        story.set_text("The shape of a piece often feels purposeful rather than random.")
        story.set_color(TEXT)

    elif step == 3:
        left_info.set_text(
            "STEP 3\n\n"
            "The golden-ratio point appears\n"
            "near 61.8% of the full length."
        )
        right_info.set_text(
            "FORMULA\n\n"
            "Golden-section point ≈ 0.618\n"
            "of the total duration."
        )
        story.set_text("This proportion is often discussed as a possible location for key events.")
        story.set_color(TEXT)

    elif step == 4:
        left_info.set_text(
            "STEP 4\n\n"
            "A climax near φ can feel\n"
            "naturally balanced and strong."
        )
        right_info.set_text(
            "MUSICAL EFFECT\n\n"
            "The peak arrives late enough\n"
            "to build tension, but early\n"
            "enough to resolve clearly."
        )
        story.set_text("The golden-section placement can support emotional impact.")
        story.set_color(TEXT)

    elif step == 5:
        left_info.set_text(
            "STEP 5\n\n"
            "After the climax, the music\n"
            "still needs space to settle,\n"
            "resolve, and breathe."
        )
        right_info.set_text(
            "WHY IT WORKS\n\n"
            "Balance comes from proportion,\n"
            "not just from the loudest or\n"
            "fastest moment."
        )
        story.set_text("Good structure gives the climax a meaningful place in the whole form.")
        story.set_color(TEXT)

    else:
        left_info.set_text(
            "FINAL IDEA\n\n"
            "Mathematics does not replace\n"
            "art — it helps explain why\n"
            "some forms feel so satisfying."
        )
        right_info.set_text(
            "CONNECTION\n\n"
            "Music, geometry, and pattern\n"
            "can all be linked by ideas of\n"
            "proportion and balance."
        )
        story.set_text("FINAL MESSAGE: φ can be a bridge between structure and feeling.")
        story.set_color(GOLD)

    fade_text(left_info, right_info, story)
    fig.canvas.draw_idle()

# =========================
# CONTROLS
# =========================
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