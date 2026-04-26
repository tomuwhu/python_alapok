import tkinter as tk
import time
root = tk.Tk()
root.title("Heap vizualizáció")

canvas = tk.Canvas(root, width=1024, height=768, bg="#ffffff")
canvas.pack()
canvas.create_line(100, 100, 500, 600, width=2, fill="#0D3B27")
canvas.create_oval(
    400, 400, 600, 500,
    fill="lightblue",
    outline="#0D3B27",
    width=2
)
canvas.create_text(400, 700, text='Cica', fill="#0D3B27", font=("Marker Felt", 44, "bold"))
#root.mainloop()
x = 20
y = 20
vx = 2
vy = 2
root.update()
time.sleep(2)
last = None
while 1:
    if x > 1004 or x < 20:
        vx = -vx
    if y > 748 or y < 20:
        vy = -vy
    x += vx
    y += vy
    canvas.delete(last)
    last  = canvas.create_oval(x, y, x+10, y+14, fill="lightblue", outline="#0D3B27", width=2)
    root.update()
    time.sleep(0.01)