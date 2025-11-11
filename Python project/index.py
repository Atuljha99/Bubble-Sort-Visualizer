import tkinter as tk
import random
from tkinter import ttk

# ---------------- Bubble Sort Animation ---------------- #

def bubble_sort(data, draw_bars, speed):
    n = len(data)
    for i in range(n):
        for j in range(n - i - 1):
            # Highlight bars being compared
            draw_bars(data, ['yellow' if x == j or x == j + 1 else 'skyblue' for x in range(n)])
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                draw_bars(data, ['red' if x == j or x == j + 1 else 'skyblue' for x in range(n)])
            window.after(speed)
        draw_bars(data, ['green' if x >= n - i - 1 else 'skyblue' for x in range(n)])
    draw_bars(data, ['green' for _ in range(n)])


# ---------------- GUI Functions ---------------- #

def generate_data():
    global data
    size = int(size_slider.get())
    data = [random.randint(10, 100) for _ in range(size)]
    draw_bars(data, ['skyblue' for _ in range(len(data))])

def draw_bars(data, color_array):
    canvas.delete("all")
    c_height = 380
    c_width = 600
    x_width = c_width / (len(data) + 1)
    offset = 10
    spacing = 5
    normalized_data = [i / max(data) for i in data]

    for i, height in enumerate(normalized_data):
        x0 = i * x_width + offset + spacing
        y0 = c_height - height * 340
        x1 = (i + 1) * x_width + offset
        y1 = c_height
        canvas.create_rectangle(x0, y0, x1, y1, fill=color_array[i])
        canvas.create_text(x0 + 2, y0, anchor=tk.SW, text=str(data[i]), font=("Arial", 8))

    window.update_idletasks()


def start_sorting():
    bubble_sort(data, draw_bars, speed_scale.get())


# ---------------- GUI Setup ---------------- #

window = tk.Tk()
window.title("Bubble Sort Visualizer - DAA Mini Project")
window.maxsize(800, 600)
window.config(bg="black")

data = []

frame = tk.Frame(window, width=700, height=200, bg="grey")
frame.grid(row=0, column=0, padx=10, pady=5)

canvas = tk.Canvas(window, width=700, height=380, bg="white")
canvas.grid(row=1, column=0, padx=10, pady=5)

# --- UI Elements --- #
tk.Label(frame, text="Array Size:", bg="grey").grid(row=0, column=0, padx=5, pady=5)
size_slider = tk.Scale(frame, from_=5, to=30, orient=tk.HORIZONTAL)
size_slider.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Sorting Speed (ms):", bg="grey").grid(row=0, column=2, padx=5, pady=5)
speed_scale = tk.Scale(frame, from_=10, to=500, resolution=10, orient=tk.HORIZONTAL)
speed_scale.grid(row=0, column=3, padx=5, pady=5)

tk.Button(frame, text="Generate Data", command=generate_data, bg="lightgreen").grid(row=1, column=1, padx=5, pady=5)
tk.Button(frame, text="Start Sorting", command=start_sorting, bg="orange").grid(row=1, column=2, padx=5, pady=5)

window.mainloop()