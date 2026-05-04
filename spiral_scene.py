# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.patches import Rectangle, Arc

# # =========================
# # SETTINGS
# # =========================
# BG = "#020412"
# TEXT = "#e2e8f0"
# SUBTEXT = "#94a3b8"
# WHITE = "#ffffff"
# GOLD = "#facc15"
# GOLD2 = "#f59e0b"
# CYAN = "#22d3ee"
# PANEL = "#08101f"
# BORDER = "#1e293b"

# MAX_STEP = 10

# # =========================
# # FIGURE
# # =========================
# fig, ax = plt.subplots(figsize=(14, 8))
# fig.patch.set_facecolor(BG)
# ax.set_facecolor(BG)
# ax.set_xlim(-15, 30)
# ax.set_ylim(-30, 25)
# ax.set_xticks([])
# ax.set_yticks([])
# for spine in ax.spines.values():
#     spine.set_visible(False)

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

# def redraw():
#     global step

#     visible_count = min(max(step, 0), len(rectangle_patches))

#     for i, rect in enumerate(rectangle_patches):
#         rect.set_alpha(0.62 if i < visible_count else 0.0)

#     for i, arc in enumerate(arc_patches):
#         arc.set_alpha(1.0 if i < visible_count else 0.0)

#     shown_fib = fib_values[:visible_count]
#     if shown_fib:
#         fib_text.set_text("Fibonacci sizes: " + ", ".join(str(x) for x in shown_fib))
#     else:
#         fib_text.set_text("")

#     # messages by step
#     if step == 0:
#         left_info.set_text(
#             "INTRO\n\n"
#             "The golden spiral can be built\n"
#             "from squares whose side lengths\n"
#             "follow the Fibonacci sequence."
#         )
#         right_info.set_text(
#             "INSTRUCTIONS\n\n"
#             "Click or press Right Arrow\n"
#             "to go forward.\n\n"
#             "Left Arrow = back\nR = reset"
#         )
#         story.set_text("Click to begin building the Fibonacci squares.")
#         story.set_color(TEXT)

#     elif step == 1:
#         left_info.set_text(
#             "STEP 1\n\n"
#             "Start with the first square.\n"
#             "Its side length is 1."
#         )
#         right_info.set_text(
#             "IDEA\n\n"
#             "The construction begins\n"
#             "with the smallest unit."
#         )
#         story.set_text("We begin with the first Fibonacci square.")
#         story.set_color(TEXT)

#     elif step == 2:
#         left_info.set_text(
#             "STEP 2\n\n"
#             "Add another square of side 1.\n"
#             "Now the pattern can grow."
#         )
#         right_info.set_text(
#             "BALANCE\n\n"
#             "The first two squares create\n"
#             "the initial framework."
#         )
#         story.set_text("The second square allows the geometric pattern to expand.")
#         story.set_color(TEXT)

#     elif step == 3:
#         left_info.set_text(
#             "STEP 3\n\n"
#             "Now larger squares appear:\n"
#             "2, 3, 5..."
#         )
#         right_info.set_text(
#             "GROWTH\n\n"
#             "Each new square follows the\n"
#             "next Fibonacci number."
#         )
#         story.set_text("The Fibonacci sequence now becomes visible in geometry.")
#         story.set_color(TEXT)

#     elif step == 4:
#         left_info.set_text(
#             "STEP 4\n\n"
#             "The squares keep expanding:\n"
#             "8, 13..."
#         )
#         right_info.set_text(
#             "PATTERN\n\n"
#             "Number growth becomes\n"
#             "spatial growth."
#         )
#         story.set_text("As the numbers increase, the geometric structure grows with them.")
#         story.set_color(TEXT)

#     elif step == 5:
#         left_info.set_text(
#             "STEP 5\n\n"
#             "Now even larger squares appear:\n"
#             "21, 34"
#         )
#         right_info.set_text(
#             "VISUAL EFFECT\n\n"
#             "The structure now starts to\n"
#             "look like a natural spiral."
#         )
#         story.set_text("With more squares, the Fibonacci construction becomes much more dramatic.")
#         story.set_color(TEXT)

#     elif step == 6:
#         left_info.set_text(
#             "STEP 6\n\n"
#             "Inside each square, draw a\n"
#             "quarter-circle arc."
#         )
#         right_info.set_text(
#             "SPIRAL IDEA\n\n"
#             "Curved arcs connect the squares\n"
#             "into one flowing shape."
#         )
#         story.set_text("Quarter-circle arcs begin transforming squares into a spiral.")
#         story.set_color(TEXT)

#     elif step == 7:
#         left_info.set_text(
#             "STEP 7\n\n"
#             "More arcs reveal a larger\n"
#             "and smoother spiral path."
#         )
#         right_info.set_text(
#             "GEOMETRY\n\n"
#             "Discrete square pieces create\n"
#             "a continuous visual form."
#         )
#         story.set_text("As more arcs appear, the golden spiral becomes clearer.")
#         story.set_color(TEXT)

#     elif step == 8:
#         left_info.set_text(
#             "STEP 8\n\n"
#             "This spiral is inspired by\n"
#             "Fibonacci growth and φ."
#         )
#         right_info.set_text(
#             "CONNECTION\n\n"
#             "Arithmetic and geometry meet\n"
#             "in one elegant construction."
#         )
#         story.set_text("The golden spiral connects the Fibonacci sequence with proportional growth.")
#         story.set_color(TEXT)

#     elif step == 9:
#         left_info.set_text(
#             "STEP 9\n\n"
#             "This kind of pattern is often\n"
#             "used to discuss harmony,\n"
#             "balance, and organic growth."
#         )
#         right_info.set_text(
#             "WHY IT MATTERS\n\n"
#             "Mathematics can create shapes\n"
#             "that feel natural and beautiful."
#         )
#         story.set_text("From simple numbers, mathematics creates forms that look balanced and organic.")
#         story.set_color(TEXT)

#     else:
#         left_info.set_text(
#             "FINAL IDEA\n\n"
#             "The golden spiral is a visual\n"
#             "expression of growth,\n"
#             "proportion, and structure."
#         )
#         right_info.set_text(
#             "CONCLUSION\n\n"
#             "A simple recursive sequence\n"
#             "can generate a striking\n"
#             "geometric form."
#         )
#         story.set_text("FINAL MESSAGE: Mathematics can turn simple numerical rules into powerful visual beauty.")
#         story.set_color(GOLD)

#     fig.canvas.draw_idle()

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
# # STAR BACKGROUND
# # =========================
# np.random.seed(19)
# star_x = np.random.uniform(-15, 30, 220)
# star_y = np.random.uniform(-30, 25, 220)
# star_s = np.random.uniform(3, 16, 220)
# star_a = np.random.uniform(0.12, 0.75, 220)

# for x, y, s, a in zip(star_x, star_y, star_s, star_a):
#     ax.scatter(x, y, s=s, color="white", alpha=a, linewidths=0, zorder=0)

# # =========================
# # TITLES
# # =========================
# ax.text(
#     7.5, 23.0,
#     "GOLDEN SPIRAL",
#     color="white",
#     fontsize=24,
#     fontweight="bold",
#     ha="center"
# )

# ax.text(
#     7.5, 21.6,
#     "Building a spiral from Fibonacci squares",
#     color="#cbd5e1",
#     fontsize=12,
#     ha="center"
# )

# ax.text(
#     -14.3, 24.1,
#     "Click / Right Arrow = next   |   Left Arrow = back   |   R = reset   |   Esc = close   |   F11 = fullscreen",
#     color=SUBTEXT,
#     fontsize=9,
#     ha="left"
# )

# # =========================
# # FIBONACCI SQUARE GEOMETRY
# # =========================
# # Each tuple:
# # (x, y, width, height, arc_center_x, arc_center_y, theta1, theta2)
# rect_data = [
#     (8, 6, 1, 1, 9, 6, 90, 180),
#     (9, 6, 1, 1, 9, 7, 0, 90),
#     (8, 7, 2, 2, 10, 7, 180, 270),
#     (5, 6, 3, 3, 8, 6, 270, 360),
#     (5, 1, 5, 5, 5, 6, 0, 90),
#     (10, 1, 8, 8, 10, 1, 90, 180),
#     (10, 9, 13, 13, 10, 9, 180, 270),
#     (-11, 9, 21, 21, 10, 9, 270, 360),
#     (-11, -25, 34, 34, -11, 9, 0, 90),
# ]

# fib_values = [1, 1, 2, 3, 5, 8, 13, 21, 34]

# rect_colors = [
#     "#1d4ed8",
#     "#0f766e",
#     "#7c3aed",
#     "#b45309",
#     "#be123c",
#     "#0369a1",
#     "#4c1d95",
#     "#166534",
#     "#7f1d1d",
# ]

# rectangle_patches = []
# arc_patches = []

# for i, (x, y, w, h, cx, cy, t1, t2) in enumerate(rect_data):
#     rect = Rectangle(
#         (x, y),
#         w,
#         h,
#         facecolor=rect_colors[i % len(rect_colors)],
#         edgecolor="#dbeafe",
#         linewidth=1.7,
#         alpha=0.0
#     )
#     ax.add_patch(rect)
#     rectangle_patches.append(rect)

#     arc = Arc(
#         (cx, cy),
#         2 * max(w, h), 
#         2 * max(w, h),
#         theta1=t1,
#         theta2=t2,
#         color=GOLD,
#         linewidth=2.4,
#         alpha=0.0
#     )
#     ax.add_patch(arc)
#     arc_patches.append(arc)

# fib_text = ax.text(
#     7.5, -28.0,
#     "",
#     color=TEXT,
#     fontsize=12,
#     ha="center"
# )

# # =========================
# # INFO PANELS
# # =========================
# left_panel_bg = Rectangle(
#     (0.04, 0.05), 0.24, 0.16,
#     transform=fig.transFigure,
#     color=PANEL,
#     ec=BORDER,
#     lw=1.2,
#     alpha=0.92
# )
# right_panel_bg = Rectangle(
#     (0.72, 0.05), 0.24, 0.16,
#     transform=fig.transFigure,
#     color=PANEL,
#     ec=BORDER,
#     lw=1.2,
#     alpha=0.92
# )

# fig.patches.append(left_panel_bg)
# fig.patches.append(right_panel_bg)

# left_info = fig.text(
#     0.05, 0.19,
#     "",
#     color="#dbeafe",
#     fontsize=10.5,
#     va="top"
# )

# right_info = fig.text(
#     0.73, 0.19,
#     "",
#     color="#dbeafe",
#     fontsize=10.5,
#     va="top"
# )

# story = fig.text(
#     0.5, 0.03,
#     "",
#     ha="center",
#     color=TEXT,
#     fontsize=12
# )

# # initial draw
# redraw()

# plt.show()

# import turtle as t
# from math import sqrt
# import random

# # =========================
# # SETTINGS - DARK SPACE THEME
# # =========================
# BG_COLOR = "#020412"
# TEXT_COLOR = "#e2e8f0"
# GOLD = "#facc15"
# GOLD2 = "#f59e0b"

# # =========================
# # GOLDEN SPIRAL CALCULATIONS
# # =========================
# phi = (1 + sqrt(5)) / 2
# const = 500
# base = phi * const
# altura = const

# # =========================
# # SETUP TURTLE
# # =========================
# t.title('Golden Spiral - Fibonacci & The Golden Ratio')
# t.setup(width=900, height=800)
# t.bgcolor(BG_COLOR)
# t.speed(0)
# t.width(3)
# t.tracer(0)  # Turn off animation for faster drawing

# # =========================
# # DRAW GOLDEN RECTANGLE
# # =========================
# t.color(GOLD, BG_COLOR)
# t.penup()
# t.setpos((phi * -const) / 2, -const / 2)
# t.pendown()

# for i in range(2):
#     t.forward(base)
#     t.left(90)
#     t.forward(altura)
#     t.left(90)

# t.forward(altura)
# t.left(90)

# # =========================
# # DRAW THE GOLDEN SPIRAL SQUARES
# # =========================
# novoLado = altura
# for j in range(10):
#     t.forward(novoLado)
#     t.backward(((base - altura) ** (j + 1)) / const ** j)
#     t.right(90)
#     novoLado = ((base - altura) ** (j + 1)) / const ** j

# # =========================
# # DRAW THE GOLDEN SPIRAL ARC
# # =========================
# t.penup()
# t.setpos((phi * -const) / 2, -const / 2)
# t.pendown()
# t.setheading(90)

# arco_90 = altura
# for k in range(10):
#     t.circle(-arco_90, 90)
#     arco_90 = ((base - altura) ** (k + 1)) / const ** k

# # =========================
# # ADD STARS BACKGROUND
# # =========================
# def add_stars():
#     """Add star dots to background"""
#     t.penup()
#     t.color("white")
#     for _ in range(150):
#         x = random.randint(-400, 400)
#         y = random.randint(-350, 350)
#         t.goto(x, y)
#         size = random.randint(1, 3)
#         t.dot(size, random.choice(["white", "#cbd5e1", "#94a3b8"]))

# # Save current position and state
# t.penup()
# t.setposition(0, 0)
# add_stars()

# # =========================
# # ADD TITLE AND INFO TEXT
# # =========================
# t.penup()
# t.goto(0, 320)
# t.color(GOLD)
# t.write("GOLDEN SPIRAL", align="center", font=("Arial", 28, "bold"))

# t.goto(0, 290)
# t.color(TEXT_COLOR)
# t.write("The Fibonacci Spiral & The Golden Ratio φ = 1.618...", 
#         align="center", font=("Arial", 12, "normal"))

# # Fibonacci sequence display
# t.goto(0, -330)
# t.color(TEXT_COLOR)
# t.write("Fibonacci: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55...", 
#         align="center", font=("Arial", 10, "normal"))

# t.goto(0, -355)
# t.color("#94a3b8")
# t.write("Each quarter-circle connects to form one continuous golden spiral", 
#         align="center", font=("Arial", 9, "normal"))

# # =========================
# # ADD DECORATIVE ELEMENTS
# # =========================
# def add_corner_ornaments():
#     """Add decorative corner elements"""
#     t.penup()
#     t.color(GOLD2)
#     t.width(1)
#     corners = [(-420, 350), (420, 350), (-420, -350), (420, -350)]
    
#     for x, y in corners:
#         t.goto(x, y)
#         t.pendown()
#         for _ in range(4):
#             t.forward(15)
#             t.backward(15)
#             t.right(90)
#         t.penup()

# add_corner_ornaments()

# # =========================
# # FINISH
# # =========================
# t.hideturtle()
# t.update()  # Update the screen with all drawings
# t.mainloop()

import turtle as t
from math import sqrt
import random

# =========================
# SETTINGS - DARK SPACE THEME
# =========================
BG_COLOR = "#020412"
TEXT_COLOR = "#e2e8f0"
GOLD = "#facc15"
GOLD2 = "#f59e0b"
CYAN = "#22d3ee"

# =========================
# GOLDEN SPIRAL CALCULATIONS
# =========================
phi = (1 + sqrt(5)) / 2
const = 800  # Increased for higher resolution
base = phi * const
altura = const

# =========================
# SETUP TURTLE WITH HIGH RESOLUTION
# =========================
t.title('Golden Spiral - Fibonacci & The Golden Ratio')
t.setup(width=1.0, height=1.0)  # Full screen setup
t.bgcolor(BG_COLOR)
t.speed(0)
t.width(3)
t.tracer(0, 0)  # Faster drawing with no delay
t.hideturtle()

# Get screen dimensions for full screen
screen = t.getscreen()
screen.setup(width=1.0, height=1.0)
canvas_width = screen.window_width()
canvas_height = screen.window_height()

# =========================
# ESC KEY FUNCTION TO CLOSE
# =========================
def close_window():
    """Close the turtle graphics window"""
    t.bye()  # This closes the turtle window

def close_on_esc():
    """Handle ESC key press to close window"""
    screen.onkeypress(close_window, "Escape")
    screen.listen()

# Register ESC key handler
close_on_esc()

# Also handle window close button
screen._root.protocol("WM_DELETE_WINDOW", close_window)

# Scale everything for better resolution
scale_factor = min(canvas_width, canvas_height) / 1000
const = 600 * scale_factor
base = phi * const
altura = const

# =========================
# FUNCTION TO DRAW GOLDEN RECTANGLE
# =========================
t.color(GOLD, BG_COLOR)
t.penup()
t.setpos((phi * -const) / 2, -const / 2)
t.pendown()

for i in range(2):
    t.forward(base)
    t.left(90)
    t.forward(altura)
    t.left(90)

t.forward(altura)
t.left(90)

# =========================
# DRAW THE GOLDEN SPIRAL SQUARES
# =========================
novoLado = altura
for j in range(12):  # More iterations for better detail
    t.forward(novoLado)
    t.backward(((base - altura) ** (j + 1)) / const ** j)
    t.right(90)
    novoLado = ((base - altura) ** (j + 1)) / const ** j

# =========================
# DRAW THE GOLDEN SPIRAL ARC
# =========================
t.penup()
t.setpos((phi * -const) / 2, -const / 2)
t.pendown()
t.setheading(90)
t.width(4)  # Thicker line for better visibility

arco_90 = altura
for k in range(12):  # More iterations for smoother spiral
    t.circle(-arco_90, 90)
    arco_90 = ((base - altura) ** (k + 1)) / const ** k

# =========================
# DRAW FIBONACCI SQUARES (VISIBLE RECTANGLES)
# =========================
def draw_fibonacci_squares():
    """Draw visible Fibonacci squares for better visualization"""
    t.penup()
    t.color(GOLD2, BG_COLOR)
    t.width(2)
    
    # Fibonacci sequence
    fib = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    
    # Calculate positions for squares
    positions = [
        (const/2, -const/2),
        (const/2, -const/2),
        (const/2, const/2),
        (-const/2, const/2),
        (-const/2, -const/2),
        (const/2, -const/2),
    ]
    
    sizes = [const, const, const, const, const, const]
    
    for i in range(min(len(fib), 8)):
        size = const * (fib[i] / 55)  # Scale to fit
        x = (phi * -const) / 2 + (const / 2)
        y = -const / 2
        
        t.penup()
        t.goto(x + (i * size/2), y + (i * size/3))
        t.pendown()
        
        # Draw square outline
        for _ in range(4):
            t.forward(size)
            t.left(90)
        t.penup()

# Uncomment to draw Fibonacci squares
# draw_fibonacci_squares()

# =========================
# ADD HIGH-RESOLUTION STARS BACKGROUND
# =========================
def add_hd_stars():
    """Add high-definition star dots to background"""
    t.penup()
    for _ in range(400):  # More stars for HD
        x = random.randint(-int(canvas_width/2), int(canvas_width/2))
        y = random.randint(-int(canvas_height/2), int(canvas_height/2))
        t.goto(x, y)
        size = random.randint(1, 5)  # Larger size range for HD
        brightness = random.choice(["white", "#cbd5e1", "#94a3b8", "#64748b", "#475569"])
        alpha = random.uniform(0.3, 1.0)
        t.dot(size, brightness)

# Add twinkling stars (different colors)
def add_colored_stars():
    """Add colored stars for visual interest"""
    t.penup()
    colors = [GOLD, GOLD2, CYAN, "#8b5cf6", "#ec4899"]
    
    for _ in range(100):
        x = random.randint(-int(canvas_width/2), int(canvas_width/2))
        y = random.randint(-int(canvas_height/2), int(canvas_height/2))
        t.goto(x, y)
        size = random.randint(2, 4)
        color = random.choice(colors)
        t.dot(size, color)

t.penup()
t.setposition(0, 0)
add_hd_stars()
add_colored_stars()

# =========================
# ADD GLOW EFFECT AROUND SPIRAL
# =========================
def add_glow_effect():
    """Add subtle glow around the golden spiral"""
    t.penup()
    t.color(GOLD)
    t.width(1)
    
    for i in range(3):
        t.penup()
        t.setpos((phi * -const) / 2, -const / 2)
        t.pendown()
        t.setheading(90)
        t.width(8 - i*2)
        t.color(GOLD if i == 0 else GOLD2, BG_COLOR)
        t.begin_poly()
        
        arco_90 = altura
        for k in range(12):
            t.circle(-arco_90, 90)
            arco_90 = ((base - altura) ** (k + 1)) / const ** k
        t.end_poly()
        t.penup()

# Uncomment for glow effect (may slow down rendering)
# add_glow_effect()

# =========================
# ADD TITLE AND INFO TEXT (SCALED FOR HD)
# =========================
title_font_size = int(36 * scale_factor)
subtitle_font_size = int(16 * scale_factor)
text_font_size = int(12 * scale_factor)
small_font_size = int(10 * scale_factor)

t.penup()
t.goto(0, canvas_height/2 - 80)
t.color(GOLD)
t.write("GOLDEN SPIRAL", align="center", font=("Arial", title_font_size, "bold"))

t.goto(0, canvas_height/2 - 120)
t.color(TEXT_COLOR)
t.write("The Fibonacci Spiral & The Golden Ratio φ = 1.618...", 
        align="center", font=("Arial", subtitle_font_size, "normal"))

# Fibonacci sequence display
t.goto(0, -canvas_height/2 + 100)
t.color(TEXT_COLOR)
t.write("Fibonacci: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144...", 
        align="center", font=("Arial", text_font_size, "normal"))

t.goto(0, -canvas_height/2 + 70)
t.color("#94a3b8")
t.write("Each quarter-circle connects to form one continuous golden spiral", 
        align="center", font=("Arial", small_font_size, "normal"))

# Golden ratio detailed info
t.goto(0, canvas_height/2 - 160)
t.color(GOLD2)
t.write(f"φ = (1 + √5)/2 = {phi:.10f} | Golden Ratio", 
        align="center", font=("Arial", small_font_size, "italic"))

# ESC instruction
t.goto(canvas_width/2 - 200, -canvas_height/2 + 60)
t.color("#64748b")
t.write("Press ESC to close", 
        align="left", font=("Arial", 10, "bold"))

# Resolution info
t.goto(canvas_width/2 - 200, -canvas_height/2 + 30)
t.color("#64748b")
t.write(f"HD Resolution: {canvas_width} x {canvas_height}", 
        align="left", font=("Arial", 8, "normal"))

# =========================
# ADD DECORATIVE ELEMENTS (SCALED)
# =========================
def add_hd_corner_ornaments():
    """Add high-definition decorative corner elements"""
    t.penup()
    t.color(GOLD2)
    t.width(2)
    margin = 50
    corners = [
        (-canvas_width/2 + margin, canvas_height/2 - margin),
        (canvas_width/2 - margin, canvas_height/2 - margin),
        (-canvas_width/2 + margin, -canvas_height/2 + margin),
        (canvas_width/2 - margin, -canvas_height/2 + margin)
    ]
    
    for x, y in corners:
        t.goto(x, y)
        t.pendown()
        for _ in range(4):
            t.forward(25)
            t.backward(25)
            t.right(90)
        t.penup()

add_hd_corner_ornaments()

# =========================
# ADD BORDER FRAME
# =========================
def add_border_frame():
    """Add elegant border frame around the canvas"""
    t.penup()
    t.color(GOLD2)
    t.width(2)
    t.goto(-canvas_width/2 + 20, canvas_height/2 - 20)
    t.pendown()
    
    for _ in range(2):
        t.forward(canvas_width - 40)
        t.right(90)
        t.forward(canvas_height - 40)
        t.right(90)
    t.penup()

add_border_frame()

# =========================
# ADD LEGEND
# =========================
legend_x = -canvas_width/2 + 30
legend_y = -canvas_height/2 + 30

t.penup()
t.goto(legend_x, legend_y)
t.color("#94a3b8")
t.write("Golden Spiral", font=("Arial", 9, "normal"))

t.goto(legend_x, legend_y - 20)
t.color(GOLD)
t.write("● Continuous Spiral Arc", font=("Arial", 9, "normal"))

t.goto(legend_x, legend_y - 40)
t.color(GOLD2)
t.write("■ Golden Rectangle", font=("Arial", 9, "normal"))

# =========================
# ADD CLOSE BUTTON INSTRUCTIONS
# =========================
t.penup()
t.goto(-canvas_width/2 + 30, canvas_height/2 - 30)
t.color(GOLD2)
t.write("✖ Press ESC to exit", font=("Arial", 10, "bold"))

# =========================
# FINISH
# =========================
t.update()  # Update the screen with all drawings

# Keep the window open and listen for ESC key
screen.listen()
t.mainloop()