import tkinter as tk
from tkinter import font as tkfont
from tkinter import messagebox
import random
import subprocess
import math

try:
    from PIL import Image, ImageDraw, ImageTk, ImageEnhance
    PIL_OK = True
except ImportError:
    PIL_OK = False


ASCII_HEADS = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣰⣾⠁⠀⢦⣾⣤⠆⠀⠻⣧⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢠⣼⠏⠀⠀⠀⠀⣿⡇⠀⠀⠀⠈⢷⣄⠀⠀⠀⠀
⠀⠀⢀⣸⣿⠃⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⢿⣧⡀⠀⠀
⠀⢰⣾⣿⡁⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⢀⣿⣿⠖⠀
⠀⠀⠈⠻⣿⣦⣄⠀⠀⠀⠀⣿⡇⠀⠀⠀⢀⣴⣿⠟⠁⠀⠀
⠀⠀⠀⠀⠈⠻⢿⣷⣄⡀⠀⣿⡇⠀⣠⣾⣿⠟⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠙⢿⣿⣦⣿⣧⣾⣿⠟⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢙⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⣴⣿⣿⠟⠁⣻⣿⠈⠙⢿⣿⣦⡀⠀⠀⠀⠀
⠀⠀⠀⢀⣴⣿⡿⠋⠀⠀⠀⣽⣿⠀⠀⠀⠙⢿⣿⣦⣄⠀⠀
⠀⣠⣴⣿⡿⠋⠀⠀⠀⠀⠀⢼⣿⠀⠀⠀⠀⠀⠈⢻⣿⣷⣄
⠈⠙⢿⣿⣦⣄⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⠀⣠⣾⣿⠟⠁
⠀⠀⠀⠙⢿⣿⣷⣄⠀⠀⠀⢸⣿⠀⠀⠀⣠⣾⣿⠟⠁⠀⠀
⠀⠀⠀⠀⠀⠙⢻⣿⣷⡄⠀⢸⣿⠀⠀⣼⣿⣿⠃⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⠻⢿⣿⣦⣸⣿⣠⣾⣿⠟⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⢿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""

ASCII_TAILS = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠱⣆⡀⠀⠀⠀⠀⠀⡠⠊⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠃⠂⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⠁⠂⠁⠘⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠰⢀⣀⣤⣤⣶⡀⢂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢄⠑⠈⢹⣿⡟⢵⣾⣽⡈⠫⠓⢦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⠀⠀⠈⣛⣫⣤⣈⣛⣶⣾⣶⣶⡶⠢⠤⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡞⠉⠀⠀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⡅⠀⠐⠝⠷⣦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡶⠂⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⣤⣤⡈⠻⢿⣦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⢠⣾⣿⣿⣿⣿⣿⣿⣿⡿⣿⡏⡍⢯⡻⢿⡟⢻⣄⣹⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣀⡀⠀⢸⣿⣿⣿⣿⠟⣻⡙⡏⠘⢸⡅⠢⠈⠻⠷⠔⠛⠛⢛⢻⡿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣿⣿⣿⣷⠀⢼⣿⣿⣿⡿⡶⠋⠰⠉⠐⡀⠈⢢⣄⠀⠀⢠⠊⣩⡝⢉⣉⠫⣜⠝⢿⣦⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⡄⠐⠿⢋⡥⢖⢩⣥⣤⡑⣤⡀⡀⢡⢀⣿⣿⣮⡣⠢⢈⡛⠠⠄⠂⢉⠂⣾⣿⣿⣧⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⢀⠜⣵⢠⠖⢦⠘⣿⡿⢠⡇⠀⠠⠀⣼⣿⣿⣷⡔⣖⠨⡤⣭⣤⣄⠃⠝⣿⣿⣿⣇⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣇⡏⣸⣿⡘⠗⠋⡀⡫⡰⡱⢡⡧⠀⠸⣿⣿⣿⣿⣿⣆⢠⡀⠁⠉⢻⣷⣄⢊⣿⣿⣿⡆⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⠻⢀⠻⠿⠛⠛⡉⠊⢂⡴⣣⣿⣧⠀⠀⠹⣿⣿⣿⣿⣿⡌⣳⢦⣄⠀⠉⢿⡆⠘⢿⣿⣿⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣁⣀⣀⠀⢹⡅⣾⣿⣿⣿⣿⣿⣥⠀⠀⡋⠸⣿⣿⣿⣿⠹⠿⢍⠓⠀⠀⢿⠀⢨⡿⢿⡆⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⢿⢿⡿⣿⣿⣿⣿⣿⣄⠀⡇⣿⣿⣿⣿⣿⣿⠛⠁⣹⡇⠄⠻⣿⠿⠟⠀⠀⣾⣿⣦⡀⠈⠦⠴⠁⢼⡇⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠘⢸⠁⣙⣿⣿⣿⣿⣿⠀⠇⣿⣿⣿⣿⣿⠏⣰⡆⠙⠁⠀⠄⠉⣀⠠⠀⢠⡿⠛⣛⠇⠀⡀⠀⢀⣾⡇⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡄⠀⠀⠐⠉⣿⣿⣿⣿⡀⡆⣿⣿⣿⣿⡏⣸⣿⣿⣤⡀⠀⣤⢀⠀⠶⠖⣫⣴⡟⠉⢻⣦⠣⠁⣦⣿⡇⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠰⠀⠀⠀⠀⠐⠟⢿⠿⣇⢀⡛⠟⠈⡌⢠⣿⣿⠟⣋⣩⣥⣤⣤⣶⣾⠿⠛⡉⣶⣽⡤⢁⡁⡄⠭⢿⠃⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⠈⠈⡀⠀⠀⢀⣾⣿⢁⡾⠋⡀⣄⣤⢠⣤⣰⡠⣿⣿⡜⣯⢅⢰⣇⠁⠀⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢆⠀⢧⣀⠀⠀⠀⡀⡀⠀⠀⠀⢸⣿⡇⣾⠁⣼⣇⣿⣿⡟⠿⠿⠃⣩⣷⡆⢨⢸⢸⣿⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠉⢑⢄⠀⠹⡑⡀⠈⣚⠸⣿⠠⠃⣄⢫⡋⠘⣷⠷⠶⠶⠿⢛⣫⠤⢟⠔⢰⣿⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠱⠃⠀⢄⢃⡁⢥⣤⣀⠻⠟⢿⡾⣷⣇⠿⡿⠋⠛⠈⣀⣴⣾⠋⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠤⠈⠻⣿⣦⣀⠒⠀⠂⢁⣠⣄⣤⣾⡿⠟⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⡿⠿⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠂⠠⢄⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣤⣤⠴⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠤⢈⣙⣛⣿⣿⣿⣿⣿⣿⠿⠟⠉⠀⡀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠀⠨⠭⠽⢿⣿⣿⣿⣿⣿⣤⣶⡖⠒⠃⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣉⣋⣛⣛⣛⡿⠛⠋⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠩⢉⣉⠥⠤⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠤⠀⠀⠭⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""


def braille_dots(ch):
    code = ord(ch)
    if not (0x2800 <= code <= 0x28FF):
        return None
    bits = code - 0x2800


    return [
        [bool(bits & 0x01), bool(bits & 0x08)],
        [bool(bits & 0x02), bool(bits & 0x10)],
        [bool(bits & 0x04), bool(bits & 0x20)],
        [bool(bits & 0x40), bool(bits & 0x80)],
    ]


def render_braille_art(art_text, dot_px=4, supersample=4):
    lines = art_text.strip("\n").split("\n")
    n_rows, n_cols = len(lines), max(len(l) for l in lines)

    cell_w = 2 * dot_px * supersample
    cell_h = 4 * dot_px * supersample
    dot_r = max(1, int(dot_px * supersample * 0.42))

    img = Image.new("L", (n_cols * cell_w, n_rows * cell_h), 0)
    draw = ImageDraw.Draw(img)

    for row, line in enumerate(lines):
        for col, ch in enumerate(line):
            grid = braille_dots(ch)
            if not grid:
                continue
            bx, by = col * cell_w, row * cell_h
            for r in range(4):
                for c in range(2):
                    if grid[r][c]:
                        cx = bx + c * dot_px * supersample + (dot_px * supersample) // 2
                        cy = by + r * dot_px * supersample + (dot_px * supersample) // 2
                        draw.ellipse((cx - dot_r, cy - dot_r, cx + dot_r, cy + dot_r), fill=255)

    small = img.resize(
        (max(1, img.width // supersample), max(1, img.height // supersample)),
        Image.LANCZOS,
    )
    return Image.merge("RGB", (small, small, small))


COIN_DIAMETER = 340
RIM_WIDTH = 6
INNER_MARGIN = 26


def bake_coin_face(art_text):
    art = render_braille_art(art_text)

    inner = COIN_DIAMETER - 2 * INNER_MARGIN
    scale = min(inner / art.width, inner / art.height)
    art = art.resize(
        (max(1, int(art.width * scale)), max(1, int(art.height * scale))),
        Image.LANCZOS,
    )

    face = Image.new("RGB", (COIN_DIAMETER, COIN_DIAMETER), "black")
    x = (COIN_DIAMETER - art.width) // 2
    y = (COIN_DIAMETER - art.height) // 2
    face.paste(art, (x, y))

    draw = ImageDraw.Draw(face)
    r = RIM_WIDTH // 2
    draw.ellipse(
        (r, r, COIN_DIAMETER - r - 1, COIN_DIAMETER - r - 1),
        outline="white", width=RIM_WIDTH,
    )


    mask = Image.new("L", (COIN_DIAMETER, COIN_DIAMETER), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, COIN_DIAMETER - 1, COIN_DIAMETER - 1), fill=255)
    black_bg = Image.new("RGB", (COIN_DIAMETER, COIN_DIAMETER), "black")
    return Image.composite(face, black_bg, mask)


def resolve_ui_font_family():
    try:
        out = subprocess.run(
            ["fc-match", "Times New Roman"],
            capture_output=True, text=True, timeout=2,
        )
        name = out.stdout.split('"')[1]
        if name:
            return name
    except Exception:
        pass
    return "Times New Roman"


WINDOW_SIZE = "440x600"
CANVAS_SIZE = (380, 380)


class CoinFlipper(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Coin Flip Simulator")
        self.configure(bg="black")
        self.geometry(WINDOW_SIZE)
        self.resizable(False, False)

        font_name = resolve_ui_font_family()
        self.font_big = tkfont.Font(family=font_name, size=20, weight="bold")
        self.font_med = tkfont.Font(family=font_name, size=15, weight="bold")

        self.canvas_w, self.canvas_h = CANVAS_SIZE
        self.canvas = tk.Canvas(
            self, width=self.canvas_w, height=self.canvas_h,
            bg="black", highlightthickness=0,
        )
        self.canvas.pack(pady=(30, 15))

        self.result_label = tk.Label(
            self, text="PRESS FLIP TO START",
            font=self.font_med, bg="black", fg="white",
        )
        self.result_label.pack(pady=10)

        self.flip_button = tk.Button(
            self, text="FLIP COIN", font=self.font_med,
            bg="black", fg="white",
            activebackground="black", activeforeground="gray70",
            bd=0, highlightthickness=1, highlightbackground="white",
            highlightcolor="white",
            relief="flat", cursor="hand2", padx=20, pady=8,
            command=self.start_flip,
        )
        self.flip_button.pack(pady=15)

        self.is_flipping = False
        self.current_side = "HEADS"
        self.final_result = "HEADS"
        self.tk_image = None

        self.heads_img = None
        self.tails_img = None

        if PIL_OK:
            self.heads_img = bake_coin_face(ASCII_HEADS)
            self.tails_img = bake_coin_face(ASCII_TAILS)
        else:
            self.after(200, lambda: messagebox.showwarning(
                "Pillow required",
                "Install Pillow so the coin art can render:\n\n"
                "    sudo pacman -S python-pillow\n\n"
                "Restart the app afterwards.",
            ))

        self.draw_coin(1.0, self.current_side)


    def draw_coin(self, width_ratio, side, darken=0.0, v_scale=1.0):
        self.canvas.delete("all")

        if not PIL_OK or self.heads_img is None:
            self.canvas.create_text(
                self.canvas_w // 2, self.canvas_h // 2,
                text=side, fill="white", font=self.font_big,
            )
            return

        base = self.heads_img if side == "HEADS" else self.tails_img
        w0, h0 = base.size

        new_w = max(1, int(w0 * abs(width_ratio)))
        new_h = max(1, int(h0 * v_scale))
        frame = base.resize((new_w, new_h), Image.LANCZOS)

        if darken > 0:
            frame = ImageEnhance.Brightness(frame).enhance(max(0.25, 1 - darken))

        canvas_img = Image.new("RGB", (self.canvas_w, self.canvas_h), "black")
        x = (self.canvas_w - new_w) // 2
        y = (self.canvas_h - new_h) // 2
        canvas_img.paste(frame, (x, y))

        self.tk_image = ImageTk.PhotoImage(canvas_img)
        self.canvas.create_image(0, 0, anchor="nw", image=self.tk_image)


    FRAME_MS = 16
    SPIN_MS = 1500

    @staticmethod
    def ease_out_quart(t):
        return 1 - (1 - t) ** 4

    @staticmethod
    def _other(side):
        return "TAILS" if side == "HEADS" else "HEADS"

    def start_flip(self):
        if self.is_flipping:
            return
        self.is_flipping = True
        self.flip_button.config(state="disabled")
        self.result_label.config(text="FLIPPING...")

        self.final_result = random.choice(["HEADS", "TAILS"])
        self.start_side = self.current_side


        half_turns = random.randint(10, 14)
        lands_on_start = (half_turns % 2 == 0)
        wants_start = (self.final_result == self.start_side)
        if lands_on_start != wants_start:
            half_turns += 1
        self.total_theta = half_turns * math.pi

        self.total_frames = self.SPIN_MS // self.FRAME_MS
        self.frame = 0
        self.animate()

    def animate(self):
        if self.frame <= self.total_frames:
            t = self.frame / self.total_frames
            theta = self.total_theta * self.ease_out_quart(t)

            width_ratio = math.cos(theta)
            crossings = math.floor((theta + math.pi / 2) / math.pi)
            side = self.start_side if crossings % 2 == 0 else self._other(self.start_side)
            self.current_side = side

            darken = (1.0 - abs(width_ratio)) * 0.55
            self.draw_coin(width_ratio, side, darken=darken)

            self.frame += 1
            self.after(self.FRAME_MS, self.animate)
        else:
            self.settle_frame = 0
            self.settle_bounce()

    def settle_bounce(self):
        bounces = [0.06, -0.035, 0.018, -0.008, 0.0]
        if self.settle_frame < len(bounces):
            self.draw_coin(1.0, self.final_result, v_scale=1.0 + bounces[self.settle_frame])
            self.settle_frame += 1
            self.after(55, self.settle_bounce)
        else:
            self.draw_coin(1.0, self.final_result)
            self.result_label.config(text=f"IT\'S {self.final_result}!")
            self.is_flipping = False
            self.flip_button.config(state="normal")


if __name__ == "__main__":
    app = CoinFlipper()
    app.mainloop()
