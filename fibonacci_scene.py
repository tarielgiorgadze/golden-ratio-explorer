# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.patches import Rectangle

# # =========================
# # SETTINGS
# # =========================
# BG = "#020412"
# TEXT = "#e2e8f0"
# SUBTEXT = "#94a3b8"
# WHITE = "#ffffff"
# GOLD = "#facc15"
# CYAN = "#22d3ee"
# GREEN = "#4ade80"
# PANEL = "#08101f"
# BORDER = "#1e293b"

# PHI = (1 + np.sqrt(5)) / 2
# MAX_STEP = 6

# # =========================
# # FIBONACCI DATA
# # =========================
# def fibonacci(n):
#     seq = [1, 1]
#     while len(seq) < n:
#         seq.append(seq[-1] + seq[-2])
#     return seq

# fib = fibonacci(15)
# ratio_indices = np.arange(2, len(fib) + 1)
# ratios = np.array([fib[i] / fib[i - 1] for i in range(1, len(fib))])
# ratio_diffs = np.abs(ratios - PHI)

# # =========================
# # FIGURE + LAYOUT
# # =========================
# fig = plt.figure(figsize=(15, 8), facecolor=BG)
# gs = fig.add_gridspec(
#     2, 2,
#     width_ratios=[1.0, 1.15],
#     height_ratios=[1, 1],
#     left=0.04, right=0.97, top=0.91, bottom=0.08,
#     wspace=0.12, hspace=0.18
# )

# ax_seq = fig.add_subplot(gs[:, 0])
# ax_graph = fig.add_subplot(gs[0, 1])
# ax_bar = fig.add_subplot(gs[1, 1])

# for ax in [ax_seq, ax_graph, ax_bar]:
#     ax.set_facecolor(BG)

# # =========================
# # STATE
# # =========================
# step = 0

# # =========================
# # FULLSCREEN / KEYS
# # =========================
# def toggle_fullscreen(event=None):
#     try:
#         manager = plt.get_current_fig_manager()
#         manager.full_screen_toggle()
#     except Exception:
#         pass

# def fade_text(*artists, steps=8, pause=0.015):
#     for artist in artists:
#         artist.set_alpha(0.0)

#     for alpha in np.linspace(0.0, 1.0, steps):
#         for artist in artists:
#             artist.set_alpha(alpha)
#         fig.canvas.draw_idle()
#         plt.pause(pause)

# def redraw():
#     global step

#     # ---------------------
#     # number reveal by step
#     # ---------------------
#     visible_terms_map = {
#         0: 0,
#         1: 2,
#         2: 6,
#         3: 10,
#         4: len(fib),
#         5: len(fib),
#         6: len(fib),
#     }

#     visible_terms = visible_terms_map.get(step, len(fib))

#     for i, t in enumerate(fib_texts):
#         t.set_alpha(1.0 if i < visible_terms else 0.0)

#     # sequence rule
#     if step == 0:
#         sequence_rule.set_text("")
#     elif step == 1:
#         sequence_rule.set_text("Start with 1, 1")
#     elif step == 2:
#         sequence_rule.set_text("Then add the previous two terms")
#     else:
#         sequence_rule.set_text("Each new term = previous two terms added together")

#     # ---------------------
#     # ratio graph reveal
#     # ---------------------
#     ratio_count_map = {
#         0: 0,
#         1: 0,
#         2: 2,
#         3: 5,
#         4: 9,
#         5: len(ratios),
#         6: len(ratios),
#     }

#     ratio_count = ratio_count_map.get(step, len(ratios))

#     if ratio_count > 0:
#         ratio_line.set_data(ratio_indices[:ratio_count], ratios[:ratio_count])

#         current_ratio = ratios[ratio_count - 1]
#         current_diff = abs(current_ratio - PHI)

#         ratio_note.set_text(
#             f"Current ratio = {current_ratio:.10f}\n"
#             f"Golden ratio φ = {PHI:.10f}\n"
#             f"Difference = {current_diff:.10f}"
#         )
#     else:
#         ratio_line.set_data([], [])
#         ratio_note.set_text("No ratios shown yet")

#     # ---------------------
#     # bar reveal
#     # ---------------------
#     for bar in bars:
#         bar.set_height(0)

#     if ratio_count > 0:
#         diffs = ratio_diffs[:ratio_count]
#         for i, bar in enumerate(bars):
#             if i < ratio_count:
#                 bar.set_height(diffs[i])

#         latest_diff = diffs[-1]
#         bar_note.set_text(
#             f"Latest error = {latest_diff:.10f}\n"
#             f"Smaller bars mean closer to φ"
#         )
#     else:
#         bar_note.set_text("Error bars will appear later")

#     # ---------------------
#     # centered info panel
#     # ---------------------
#     if step == 0:
#         info_text.set_text(
#             "SEQUENCE IDEA\n\n"
#             "We begin with a simple rule\n"
#             "and a famous number pattern."
#         )
#         story.set_text("Click to begin exploring the Fibonacci sequence.")
#         story.set_color(TEXT)

#     elif step == 1:
#         info_text.set_text(
#             "STEP 1\n\n"
#             "The sequence starts with:\n\n"
#             "1, 1"
#         )
#         story.set_text("The Fibonacci sequence begins with two very simple starting values.")
#         story.set_color(TEXT)

#     elif step == 2:
#         info_text.set_text(
#             "STEP 2\n\n"
#             "Now we continue by adding\n"
#             "the previous two terms:\n\n"
#             "1, 1, 2, 3, 5, 8, ..."
#         )
#         story.set_text("A simple addition rule produces a rich numerical pattern.")
#         story.set_color(TEXT)

#     elif step == 3:
#         info_text.set_text(
#             "STEP 3\n\n"
#             "Now compare consecutive terms:\n\n"
#             "F(n+1) / F(n)"
#         )
#         story.set_text("When we compare neighboring Fibonacci numbers, a hidden pattern begins to appear.")
#         story.set_color(TEXT)

#     elif step == 4:
#         info_text.set_text(
#             "STEP 4\n\n"
#             "More ratios are shown.\n"
#             "They begin to stabilize\n"
#             "near one special number."
#         )
#         story.set_text("As more terms appear, the ratios start settling near the golden ratio.")
#         story.set_color(TEXT)

#     elif step == 5:
#         info_text.set_text(
#             "STEP 5\n\n"
#             "The error bars shrink.\n\n"
#             "That means the ratios are\n"
#             "getting closer to φ."
#         )
#         story.set_text("The pattern becomes clearer: Fibonacci ratios converge toward φ.")
#         story.set_color(TEXT)

#     else:
#         info_text.set_text(
#             "FINAL INSIGHT\n\n"
#             "Fibonacci numbers and the\n"
#             "golden ratio are deeply linked."
#         )
#         story.set_text("FINAL IDEA: A simple integer sequence can lead directly to one of mathematics’ most beautiful constants.")
#         story.set_color(GOLD)

#     fade_text(info_text, story)

# def on_key(event):
#     global step
#     if event.key == "escape":
#         plt.close(fig)
#     elif event.key == "f11":
#         toggle_fullscreen()
#     elif event.key == "right":
#         step = min(step + 1, MAX_STEP)
#         redraw()
#     elif event.key == "left":
#         step = max(step - 1, 0)
#         redraw()
#     elif event.key == "r":
#         step = 0
#         redraw()

# def on_click(event):
#     global step
#     if event.inaxes is not None:
#         step = min(step + 1, MAX_STEP)
#         redraw()

# fig.canvas.mpl_connect("key_press_event", on_key)
# fig.canvas.mpl_connect("button_press_event", on_click)

# try:
#     plt.get_current_fig_manager().full_screen_toggle()
# except Exception:
#     pass

# # =========================
# # STAR BACKGROUND LEFT
# # =========================
# np.random.seed(8)
# star_x = np.random.uniform(0, 10, 120)
# star_y = np.random.uniform(0, 10, 120)
# star_s = np.random.uniform(3, 14, 120)
# star_a = np.random.uniform(0.12, 0.75, 120)

# # =========================
# # TITLES
# # =========================
# fig.text(
#     0.5, 0.965,
#     "FIBONACCI AND φ",
#     ha="center",
#     color="white",
#     fontsize=24,
#     fontweight="bold"
# )

# fig.text(
#     0.5, 0.935,
#     "How the ratios of consecutive Fibonacci numbers approach the golden ratio",
#     ha="center",
#     color="#cbd5e1",
#     fontsize=12
# )

# fig.text(
#     0.04, 0.972,
#     "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
#     ha="left",
#     color=SUBTEXT,
#     fontsize=9
# )

# # =========================
# # LEFT PANEL: SEQUENCE DISPLAY
# # =========================
# ax_seq.set_xlim(0, 10)
# ax_seq.set_ylim(0, 10)
# ax_seq.set_xticks([])
# ax_seq.set_yticks([])
# for spine in ax_seq.spines.values():
#     spine.set_visible(False)

# for x, y, s, a in zip(star_x, star_y, star_s, star_a):
#     ax_seq.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# ax_seq.text(
#     5, 9.4,
#     "Fibonacci Sequence",
#     color="white",
#     fontsize=16,
#     ha="center",
#     fontweight="bold"
# )

# ax_seq.text(
#     5, 8.9,
#     "Each term is the sum of the previous two",
#     color="#cbd5e1",
#     fontsize=11,
#     ha="center"
# )

# fib_texts = []
# positions = [
#     (2.0, 7.4), (3.3, 7.4), (4.6, 7.4), (5.9, 7.4), (7.2, 7.4),
#     (2.0, 6.2), (3.6, 6.2), (5.2, 6.2), (6.8, 6.2),
#     (2.3, 4.8), (4.2, 4.8), (6.1, 4.8),
#     (2.8, 3.2), (5.2, 3.2), (8.0, 3.2)
# ]

# for i, value in enumerate(fib):
#     x, y = positions[i]
#     t = ax_seq.text(
#         x, y, str(value),
#         color=CYAN if i < 2 else GOLD,
#         fontsize=18,
#         fontweight="bold",
#         ha="center",
#         va="center",
#         alpha=0.0
#     )
#     fib_texts.append(t)

# sequence_rule = ax_seq.text(
#     5, 1.2,
#     "",
#     color=TEXT,
#     fontsize=12,
#     ha="center"
# )

# # =========================
# # TOP RIGHT: RATIO GRAPH
# # =========================
# for spine in ax_graph.spines.values():
#     spine.set_color(BORDER)

# ax_graph.tick_params(colors="#cbd5e1")
# ax_graph.set_title("Convergence of F(n+1) / F(n)", color="white", fontsize=15, pad=12, fontweight="bold")
# ax_graph.set_xlabel("n", color="#cbd5e1")
# ax_graph.set_ylabel("Ratio", color="#cbd5e1")
# ax_graph.set_xlim(1.5, len(fib))
# ax_graph.set_ylim(1.4, 1.75)

# ax_graph.axhline(PHI, color=GOLD, linestyle="--", linewidth=1.7, label="Golden ratio φ")
# ratio_line, = ax_graph.plot([], [], color=CYAN, linewidth=2.4, marker="o", markersize=6)

# ratio_note = ax_graph.text(
#     0.04, 0.92,
#     "",
#     transform=ax_graph.transAxes,
#     color="#dbeafe",
#     fontsize=10.5,
#     va="top"
# )

# leg = ax_graph.legend(facecolor=PANEL, edgecolor=BORDER, framealpha=0.95, fontsize=10)
# for t in leg.get_texts():
#     t.set_color("white")

# # =========================
# # BOTTOM RIGHT: BAR ERROR VIEW
# # =========================
# for spine in ax_bar.spines.values():
#     spine.set_color(BORDER)

# ax_bar.tick_params(colors="#cbd5e1")
# ax_bar.set_title("Distance from φ", color="white", fontsize=15, pad=12, fontweight="bold")
# ax_bar.set_xlabel("n", color="#cbd5e1")
# ax_bar.set_ylabel("|ratio - φ|", color="#cbd5e1")
# ax_bar.set_xlim(1.5, len(fib))
# ax_bar.set_ylim(0, max(ratio_diffs) * 1.18)

# bars = ax_bar.bar(ratio_indices, np.zeros_like(ratio_indices, dtype=float), color=GREEN, alpha=0.85)

# bar_note = ax_bar.text(
#     0.04, 0.92,
#     "",
#     transform=ax_bar.transAxes,
#     color="#dbeafe",
#     fontsize=10.5,
#     va="top"
# )

# # =========================
# # CENTER INFO PANEL
# # =========================
# info_panel = Rectangle(
#     (0.05, 0.03), 0.24, 0.12,
#     transform=fig.transFigure,
#     color=PANEL, ec=BORDER, lw=1.2, alpha=0.92
# )
# fig.patches.append(info_panel)

# info_text = fig.text(
#     0.06, 0.135,
#     "",
#     color="#dbeafe",
#     fontsize=10.5,
#     va="top"
# )

# story = fig.text(
#     0.5, 0.02,
#     "",
#     ha="center",
#     color=TEXT,
#     fontsize=12
# )

# # initial draw
# redraw()

# plt.show()

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# =========================
# SETTINGS
# =========================
BG = "#020412"
TEXT = "#e2e8f0"
SUBTEXT = "#94a3b8"
WHITE = "#ffffff"
GOLD = "#facc15"
CYAN = "#22d3ee"
GREEN = "#4ade80"
PANEL = "#08101f"
BORDER = "#1e293b"

PHI = (1 + np.sqrt(5)) / 2
MAX_STEP = 6

# =========================
# FIBONACCI DATA
# =========================
def fibonacci(n):
    seq = [1, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq

fib = fibonacci(15)
ratio_indices = np.arange(2, len(fib) + 1)
ratios = np.array([fib[i] / fib[i - 1] for i in range(1, len(fib))])
ratio_diffs = np.abs(ratios - PHI)

# =========================
# FIGURE + LAYOUT
# =========================
fig = plt.figure(figsize=(15, 8), facecolor=BG)
gs = fig.add_gridspec(
    2, 2,
    width_ratios=[1.0, 1.15],
    height_ratios=[1, 1],
    left=0.04, right=0.97, top=0.91, bottom=0.08,
    wspace=0.12, hspace=0.18
)

ax_seq = fig.add_subplot(gs[:, 0])
ax_graph = fig.add_subplot(gs[0, 1])
ax_bar = fig.add_subplot(gs[1, 1])

for ax in [ax_seq, ax_graph, ax_bar]:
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

def fade_text(*artists, steps=8, pause=0.015):
    for artist in artists:
        artist.set_alpha(0.0)

    for alpha in np.linspace(0.0, 1.0, steps):
        for artist in artists:
            artist.set_alpha(alpha)
        fig.canvas.draw_idle()
        plt.pause(pause)

def redraw():
    global step

    # ---------------------
    # number reveal by step
    # ---------------------
    visible_terms_map = {
        0: 0,
        1: 2,
        2: 6,
        3: 10,
        4: len(fib),
        5: len(fib),
        6: len(fib),
    }

    visible_terms = visible_terms_map.get(step, len(fib))

    for i, t in enumerate(fib_texts):
        t.set_alpha(1.0 if i < visible_terms else 0.0)

    # sequence rule
    if step == 0:
        sequence_rule.set_text("")
    elif step == 1:
        sequence_rule.set_text("Start with 1, 1")
    elif step == 2:
        sequence_rule.set_text("Then add the previous two terms")
    else:
        sequence_rule.set_text("Each new term = previous two terms added together")

    # ---------------------
    # ratio graph reveal
    # ---------------------
    ratio_count_map = {
        0: 0,
        1: 0,
        2: 2,
        3: 5,
        4: 9,
        5: len(ratios),
        6: len(ratios),
    }

    ratio_count = ratio_count_map.get(step, len(ratios))

    if ratio_count > 0:
        ratio_line.set_data(ratio_indices[:ratio_count], ratios[:ratio_count])

        # ---------- Dynamic y‑limits so all visible points are shown ----------
        visible_ratios = ratios[:ratio_count]
        y_min = min(np.min(visible_ratios), PHI) - 0.1
        y_max = max(np.max(visible_ratios), PHI) + 0.1
        ax_graph.set_ylim(y_min, y_max)

        current_ratio = ratios[ratio_count - 1]
        current_diff = abs(current_ratio - PHI)

        ratio_note.set_text(
            f"Current ratio = {current_ratio:.10f}\n"
            f"Golden ratio φ = {PHI:.10f}\n"
            f"Difference = {current_diff:.10f}"
        )
    else:
        ratio_line.set_data([], [])
        # reset to a reasonable default when no data is shown
        ax_graph.set_ylim(0.9, 2.1)
        ratio_note.set_text("No ratios shown yet")

    # ---------------------
    # bar reveal
    # ---------------------
    for bar in bars:
        bar.set_height(0)

    if ratio_count > 0:
        diffs = ratio_diffs[:ratio_count]
        for i, bar in enumerate(bars):
            if i < ratio_count:
                bar.set_height(diffs[i])

        latest_diff = diffs[-1]
        bar_note.set_text(
            f"Latest error = {latest_diff:.10f}\n"
            f"Smaller bars mean closer to φ"
        )
    else:
        bar_note.set_text("Error bars will appear later")

    # ---------------------
    # centered info panel
    # ---------------------
    if step == 0:
        info_text.set_text(
            "SEQUENCE IDEA\n\n"
            "We begin with a simple rule\n"
            "and a famous number pattern."
        )
        story.set_text("Click to begin exploring the Fibonacci sequence.")
        story.set_color(TEXT)

    elif step == 1:
        info_text.set_text(
            "STEP 1\n\n"
            "The sequence starts with:\n\n"
            "1, 1"
        )
        story.set_text("The Fibonacci sequence begins with two very simple starting values.")
        story.set_color(TEXT)

    elif step == 2:
        info_text.set_text(
            "STEP 2\n\n"
            "Now we continue by adding\n"
            "the previous two terms:\n\n"
            "1, 1, 2, 3, 5, 8, ..."
        )
        story.set_text("A simple addition rule produces a rich numerical pattern.")
        story.set_color(TEXT)

    elif step == 3:
        info_text.set_text(
            "STEP 3\n\n"
            "Now compare consecutive terms:\n\n"
            "F(n+1) / F(n)"
        )
        story.set_text("When we compare neighboring Fibonacci numbers, a hidden pattern begins to appear.")
        story.set_color(TEXT)

    elif step == 4:
        info_text.set_text(
            "STEP 4\n\n"
            "More ratios are shown.\n"
            "They begin to stabilize\n"
            "near one special number."
        )
        story.set_text("As more terms appear, the ratios start settling near the golden ratio.")
        story.set_color(TEXT)

    elif step == 5:
        info_text.set_text(
            "STEP 5\n\n"
            "The error bars shrink.\n\n"
            "That means the ratios are\n"
            "getting closer to φ."
        )
        story.set_text("The pattern becomes clearer: Fibonacci ratios converge toward φ.")
        story.set_color(TEXT)

    else:
        info_text.set_text(
            "FINAL INSIGHT\n\n"
            "Fibonacci numbers and the\n"
            "golden ratio are deeply linked."
        )
        story.set_text("FINAL IDEA: A simple integer sequence can lead directly to one of mathematics’ most beautiful constants.")
        story.set_color(GOLD)

    fade_text(info_text, story)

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
# STAR BACKGROUND LEFT
# =========================
np.random.seed(8)
star_x = np.random.uniform(0, 10, 120)
star_y = np.random.uniform(0, 10, 120)
star_s = np.random.uniform(3, 14, 120)
star_a = np.random.uniform(0.12, 0.75, 120)

# =========================
# TITLES
# =========================
fig.text(
    0.5, 0.965,
    "FIBONACCI AND φ",
    ha="center",
    color="white",
    fontsize=24,
    fontweight="bold"
)

fig.text(
    0.5, 0.935,
    "How the ratios of consecutive Fibonacci numbers approach the golden ratio",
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
# LEFT PANEL: SEQUENCE DISPLAY
# =========================
ax_seq.set_xlim(0, 10)
ax_seq.set_ylim(0, 10)
ax_seq.set_xticks([])
ax_seq.set_yticks([])
for spine in ax_seq.spines.values():
    spine.set_visible(False)

for x, y, s, a in zip(star_x, star_y, star_s, star_a):
    ax_seq.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

ax_seq.text(
    5, 9.4,
    "Fibonacci Sequence",
    color="white",
    fontsize=16,
    ha="center",
    fontweight="bold"
)

ax_seq.text(
    5, 8.9,
    "Each term is the sum of the previous two",
    color="#cbd5e1",
    fontsize=11,
    ha="center"
)

fib_texts = []
positions = [
    (2.0, 7.4), (3.3, 7.4), (4.6, 7.4), (5.9, 7.4), (7.2, 7.4),
    (2.0, 6.2), (3.6, 6.2), (5.2, 6.2), (6.8, 6.2),
    (2.3, 4.8), (4.2, 4.8), (6.1, 4.8),
    (2.8, 3.2), (5.2, 3.2), (8.0, 3.2)
]

for i, value in enumerate(fib):
    x, y = positions[i]
    t = ax_seq.text(
        x, y, str(value),
        color=CYAN if i < 2 else GOLD,
        fontsize=18,
        fontweight="bold",
        ha="center",
        va="center",
        alpha=0.0
    )
    fib_texts.append(t)

sequence_rule = ax_seq.text(
    5, 1.2,
    "",
    color=TEXT,
    fontsize=12,
    ha="center"
)

# =========================
# TOP RIGHT: RATIO GRAPH  (FIXED)
# =========================
for spine in ax_graph.spines.values():
    spine.set_color(BORDER)

ax_graph.tick_params(colors="#cbd5e1")
ax_graph.set_title("Convergence of F(n+1) / F(n)", color="white", fontsize=15, pad=12, fontweight="bold")
ax_graph.set_xlabel("n", color="#cbd5e1")
ax_graph.set_ylabel("Ratio", color="#cbd5e1")
ax_graph.set_xlim(1.5, len(fib))

# Improved grid for readability
ax_graph.grid(True, linestyle=':', linewidth=0.6, alpha=0.4, color='#94a3b8')

# Dynamic y-limits will be set in redraw() – here we only define a default
ax_graph.set_ylim(0.9, 2.1)

ax_graph.axhline(PHI, color=GOLD, linestyle="--", linewidth=1.7, label="Golden ratio φ")
ratio_line, = ax_graph.plot([], [], color=CYAN, linewidth=2.8, marker="o", markersize=7, markeredgewidth=1.2)

ratio_note = ax_graph.text(
    0.04, 0.92,
    "",
    transform=ax_graph.transAxes,
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

leg = ax_graph.legend(facecolor=PANEL, edgecolor=BORDER, framealpha=0.95, fontsize=10)
for t in leg.get_texts():
    t.set_color("white")

# =========================
# BOTTOM RIGHT: BAR ERROR VIEW
# =========================
for spine in ax_bar.spines.values():
    spine.set_color(BORDER)

ax_bar.tick_params(colors="#cbd5e1")
ax_bar.set_title("Distance from φ", color="white", fontsize=15, pad=12, fontweight="bold")
ax_bar.set_xlabel("n", color="#cbd5e1")
ax_bar.set_ylabel("|ratio - φ|", color="#cbd5e1")
ax_bar.set_xlim(1.5, len(fib))
ax_bar.set_ylim(0, max(ratio_diffs) * 1.18)

bars = ax_bar.bar(ratio_indices, np.zeros_like(ratio_indices, dtype=float), color=GREEN, alpha=0.85)

bar_note = ax_bar.text(
    0.04, 0.92,
    "",
    transform=ax_bar.transAxes,
    color="#dbeafe",
    fontsize=10.5,
    va="top"
)

# =========================
# CENTER INFO PANEL
# =========================
info_panel = Rectangle(
    (0.05, 0.03), 0.24, 0.12,
    transform=fig.transFigure,
    color=PANEL, ec=BORDER, lw=1.2, alpha=0.92
)
fig.patches.append(info_panel)

info_text = fig.text(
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

# initial draw
redraw()

plt.show()