def draw_heap(heap):
    import tkinter as tk
    import math
    n = len(heap)
    if n == 0:
        return

    levels = math.floor(math.log2(n)) + 1

    width = 800
    height = 400
    radius = 20

    root = tk.Tk()
    root.title("Heap vizualizáció")

    canvas = tk.Canvas(root, width=width, height=height, bg="#efdeff")
    canvas.pack()

    positions = {}

    # pozíciók
    for i in range(n):
        level = int(math.log2(i + 1))
        index_in_level = i - (2**level - 1)
        nodes_in_level = 2**level

        x_spacing = width // (nodes_in_level + 1)
        x = (index_in_level + 1) * x_spacing
        y = (level + 1) * (height // (levels + 1))

        positions[i] = (x, y)

    # élek (OKOSAN: kör széléig)
    for i in range(n):
        x, y = positions[i]
        for child in (2*i + 1, 2*i + 2):
            if child < n:
                cx, cy = positions[child]

                dx = cx - x
                dy = cy - y
                dist = math.hypot(dx, dy)

                # normalizálás
                dx /= dist
                dy /= dist

                # pontok a kör szélén
                start_x = x + dx * radius
                start_y = y + dy * radius
                end_x = cx - dx * radius
                end_y = cy - dy * radius

                canvas.create_line(start_x, start_y, end_x, end_y, width=1, fill="#0D3B27")

    # csomópontok
    for i in range(n):
        x, y = positions[i]
        canvas.create_oval(
            x-radius, y-radius, x+radius, y+radius,
            fill="lightblue",
            outline="#0D3B27",
            width=1
        )
        canvas.create_text(x, y+3, text=str(heap[i]), fill="#0D3B27")
        canvas.create_text(x, y-9, text=str(i), fill="#287D58", font=("Arial", 9, "normal"))

    root.mainloop()

import heapq
from random import randint

h = []
for _ in range(15): heapq.heappush(h, randint(1, 99))

draw_heap(h)