import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import random

# =========================
# PATHS
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# =========================
# SCENE FILE MAP
# =========================
SCENE_FILES = {
    "golden_math": "golden_math_scene.py",
    "fibonacci": "fibonacci_scene.py",
    "spiral": "spiral_scene.py",
    "nature": "nature_scene.py",
    "compare": "compare_scene.py",
    "art": "gallery_scene.py",
    "music": "music_scene.py",
    "conclusion": "conclusion_scene.py",
}

# =========================
# HELPERS
# =========================
def run_scene(scene_key: str):
    if scene_key not in SCENE_FILES:
        messagebox.showerror("Error", f"უცნობი scene key: {scene_key}")
        return

    filename = SCENE_FILES[scene_key]
    path = os.path.join(BASE_DIR, filename)

    if not os.path.exists(path):
        messagebox.showwarning(
            "Scene not found",
            f"ფაილი ვერ მოიძებნა:\n{path}"
        )
        return

    try:
        subprocess.Popen(
            [sys.executable, path],
            cwd=BASE_DIR
        )
    except Exception as e:
        messagebox.showerror("Error", f"Scene ვერ გაეშვა:\n{e}")

# =========================
# BUTTON ACTIONS
# =========================
def open_golden_math():
    run_scene("golden_math")

def open_fibonacci():
    run_scene("fibonacci")

def open_spiral():
    run_scene("spiral")

def open_nature():
    run_scene("nature")

def open_compare():
    run_scene("compare")

def open_art():
    run_scene("art")

def open_music():
    run_scene("music")

def open_conclusion():
    run_scene("conclusion")

# =========================
# WINDOW
# =========================
root = tk.Tk()
root.title("Golden Ratio in the Universe")
root.geometry("1100x700")
root.configure(bg="#020412")
root.resizable(False, False)

is_fullscreen = False
normal_geometry = "1100x700"

def toggle_fullscreen(event=None):
    global is_fullscreen, normal_geometry

    if not is_fullscreen:
        normal_geometry = root.geometry()
        try:
            root.attributes("-fullscreen", True)
        except Exception:
            screen_w = root.winfo_screenwidth()
            screen_h = root.winfo_screenheight()
            root.geometry(f"{screen_w}x{screen_h}+0+0")
        is_fullscreen = True
    else:
        try:
            root.attributes("-fullscreen", False)
        except Exception:
            pass
        root.geometry(normal_geometry)
        is_fullscreen = False

    return "break"

def exit_fullscreen(event=None):
    global is_fullscreen

    if is_fullscreen:
        try:
            root.attributes("-fullscreen", False)
        except Exception:
            pass
        root.geometry(normal_geometry)
        is_fullscreen = False

    return "break"

def force_focus():
    try:
        root.lift()
        root.focus_force()
        root.focus_set()
    except Exception:
        pass

root.bind("<F11>", toggle_fullscreen)
root.bind("<Escape>", exit_fullscreen)
root.bind_all("<F11>", toggle_fullscreen)
root.bind_all("<Escape>", exit_fullscreen)

root.after(100, force_focus)

# =========================
# BACKGROUND
# =========================
canvas = tk.Canvas(root, width=1100, height=700, bg="#020412", highlightthickness=0)
canvas.place(x=0, y=0, relwidth=1, relheight=1)

random.seed(42)
for _ in range(240):
    x = random.randint(0, 1100)
    y = random.randint(0, 700)
    r = random.randint(1, 2)
    color = random.choice(["#ffffff", "#dbeafe", "#cbd5e1", "#f8fafc"])
    canvas.create_oval(x - r, y - r, x + r, y + r, fill=color, outline="")

canvas.create_oval(70, 90, 210, 230, fill="#1e3a8a", outline="")
canvas.create_oval(860, 430, 1015, 585, fill="#7c3aed", outline="")
canvas.create_oval(900, 95, 985, 180, fill="#facc15", outline="")

# =========================
# MAIN PANEL
# =========================
main_frame = tk.Frame(
    root,
    bg="#08101f",
    highlightbackground="#1e293b",
    highlightthickness=1
)
main_frame.place(relx=0.5, rely=0.5, anchor="center", width=660, height=650)

# =========================
# TITLES
# =========================
title = tk.Label(
    main_frame,
    text="GOLDEN RATIO IN THE UNIVERSE",
    font=("Helvetica", 25, "bold"),
    fg="white",
    bg="#08101f"
)
title.pack(pady=(30, 10))

subtitle = tk.Label(
    main_frame,
    text="An interactive Python project about proportion, Fibonacci growth, spirals, nature, comparison, art, and music",
    font=("Helvetica", 11),
    fg="#cbd5e1",
    bg="#08101f",
    wraplength=560,
    justify="center"
)
subtitle.pack(pady=(0, 24))

# =========================
# BUTTON HELPER
# =========================
def menu_button(text, command):
    return tk.Button(
        main_frame,
        text=text,
        command=command,
        font=("Helvetica", 12, "bold"),
        bg="#0f172a",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        width=36,
        height=2,
        bd=0
    )

# =========================
# MENU BUTTONS
# =========================
menu_button("1. What is the Golden Ratio?", open_golden_math).pack(pady=6)
menu_button("2. Fibonacci and φ", open_fibonacci).pack(pady=6)
menu_button("3. Golden Spiral", open_spiral).pack(pady=6)
menu_button("4. Nature Patterns", open_nature).pack(pady=6)
menu_button("5. Compare Your Angle vs Golden Angle", open_compare).pack(pady=6)
menu_button("6. Art and Ancient Design", open_art).pack(pady=6)
menu_button("7. Music and φ", open_music).pack(pady=6)
menu_button("8. Final Conclusion", open_conclusion).pack(pady=6)

# =========================
# LOWER TEXT
# =========================
hint = tk.Label(
    main_frame,
    text="F11 = fullscreen   •   ESC = exit fullscreen",
    font=("Helvetica", 10),
    fg="#94a3b8",
    bg="#08101f"
)
hint.pack(pady=(20, 8))

exit_btn = tk.Button(
    main_frame,
    text="Exit",
    command=root.destroy,
    font=("Helvetica", 12, "bold"),
    bg="#7f1d1d",
    fg="white",
    activebackground="#b91c1c",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    width=36,
    height=2,
    bd=0
)
exit_btn.pack(pady=(6, 10))

footer = tk.Label(
    main_frame,
    text="Python • Tkinter • Matplotlib • NumPy",
    font=("Helvetica", 10),
    fg="#94a3b8",
    bg="#08101f"
)
footer.pack(side="bottom", pady=18)

for widget in [root, canvas, main_frame, title, subtitle, hint, footer, exit_btn]:
    widget.bind("<Button-1>", lambda event: force_focus())

# =========================
# RUN
# =========================
root.mainloop()