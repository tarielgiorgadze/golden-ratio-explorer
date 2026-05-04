import numpy as np
import matplotlib.pyplot as plt

# =========================
# SETTINGS
# =========================
BG = "#020412"
TEXT = "#e2e8f0"
SUBTEXT = "#94a3b8"
WHITE = "#ffffff"
GOLD = "#facc15"
CYAN = "#22d3ee"

MAX_STEP = 7

# =========================
# FIGURE
# =========================
fig, ax = plt.subplots(figsize=(15, 8))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 16)
ax.set_ylim(0, 9)
ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)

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
# BACKGROUND STARS
# =========================
np.random.seed(77)
star_x = np.random.uniform(0, 16, 220)
star_y = np.random.uniform(0, 9, 220)
star_s = np.random.uniform(3, 14, 220)
star_a = np.random.uniform(0.06, 0.45, 220)

for x, y, s, a in zip(star_x, star_y, star_s, star_a):
    ax.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# =========================
# TITLES
# =========================
ax.text(
    8, 8.15,
    "FINAL CONCLUSION",
    color="white",
    fontsize=26,
    fontweight="bold",
    ha="center"
)

ax.text(
    8, 7.55,
    "What the golden ratio teaches us about mathematics, nature, art, music, and structure",
    color="#cbd5e1",
    fontsize=12,
    ha="center"
)

ax.text(
    0.35, 8.65,
    "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
    color=SUBTEXT,
    fontsize=9,
    ha="left"
)

# =========================
# TEXT BLOCKS
# =========================
main_quote = ax.text(
    8, 6.5,
    "",
    color=GOLD,
    fontsize=24,
    ha="center",
    va="center",
    fontweight="bold"
)

body_text = ax.text(
    8, 4.9,
    "",
    color=TEXT,
    fontsize=17,
    ha="center",
    va="center",
    linespacing=1.6
)

small_note = ax.text(
    8, 2.7,
    "",
    color=CYAN,
    fontsize=14,
    ha="center",
    va="center"
)

final_line = ax.text(
    8, 1.2,
    "",
    color=TEXT,
    fontsize=15,
    ha="center",
    va="center"
)

# =========================
# REDRAW
# =========================
def redraw():
    global step

    if step == 0:
        main_quote.set_text("The golden ratio is more than a number.")
        body_text.set_text(
            "In this project, we saw it appear through\n"
            "definition, sequence, spiral, nature, art, and music."
        )
        small_note.set_text("")
        final_line.set_text("Click to continue.")
        final_line.set_color(TEXT)

    elif step == 1:
        main_quote.set_text("Mathematics creates structure.")
        body_text.set_text(
            "The golden ratio showed us that simple ideas\n"
            "can produce elegant relationships and balance."
        )
        small_note.set_text("From proportion to pattern.")
        final_line.set_text("")
        final_line.set_color(TEXT)

    elif step == 2:
        main_quote.set_text("Mathematics creates growth.")
        body_text.set_text(
            "Through Fibonacci numbers and spirals,\n"
            "we saw how numerical rules can become visible form."
        )
        small_note.set_text("From numbers to geometry.")
        final_line.set_text("")
        final_line.set_color(TEXT)

    elif step == 3:
        main_quote.set_text("Not every angle creates the same result.")
        body_text.set_text(
            "When we compared a user-chosen angle with the golden angle,\n"
            "we saw that some rotations create clustering, while others spread more evenly."
        )
        small_note.set_text("From comparison to mathematical insight.")
        final_line.set_text("")
        final_line.set_color(TEXT)

    elif step == 4:
        main_quote.set_text("Mathematics appears in nature.")
        body_text.set_text(
            "Patterns inspired by the golden ratio help explain\n"
            "why natural forms can look efficient, ordered, and beautiful."
        )
        small_note.set_text("From growth to living patterns.")
        final_line.set_text("")
        final_line.set_color(TEXT)

    elif step == 5:
        main_quote.set_text("Mathematics also shapes human creativity.")
        body_text.set_text(
            "In art, design, and music, proportional thinking can help describe\n"
            "balance, harmony, climax, and visual or emotional composition."
        )
        small_note.set_text("From nature to art and sound.")
        final_line.set_text("")
        final_line.set_color(TEXT)

    elif step == 6:
        main_quote.set_text("Music showed that timing can also feel mathematical.")
        body_text.set_text(
            "The musical scene suggested that structure, climax, and flow\n"
            "can be understood through proportion as well as feeling."
        )
        small_note.set_text("From visual beauty to emotional timing.")
        final_line.set_text("")
        final_line.set_color(TEXT)

    else:
        main_quote.set_text("Final Message")
        body_text.set_text(
            "Mathematics is not only about solving problems.\n"
            "It is also a language of beauty, order, proportion, and meaning."
        )
        small_note.set_text(
            "The golden ratio is one example of how one idea can connect numbers, growth, art, music, and nature."
        )
        final_line.set_text(
            "Mathematics helps us understand not only how the world works,\n"
            "but also why it can look, grow, and even feel so beautiful."
        )
        final_line.set_color(GOLD)

    fig.canvas.draw_idle()

# initial draw
redraw()

plt.show()