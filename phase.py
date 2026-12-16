"""Two equal sine waves and their sum. Run with Python 3 and Tk."""
import math
import tkinter as tk


def waves(x, degrees):
    a = math.sin(x)
    b = math.sin(x + math.radians(degrees))
    return a, b, a + b


def main():
    root = tk.Tk()
    root.title("Mira  /  Phase studies 01")
    bg, ink = "#101b2b", "#f8f3e8"
    colors = ("#65e5ce", "#ffb478", ink)
    canvas = tk.Canvas(root, bg=bg, width=760, height=420, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    angle = tk.IntVar(value=90)

    def draw(_=None):
        w, h = canvas.winfo_width(), canvas.winfo_height()
        if w < 100 or h < 100:
            return
        canvas.delete("all")
        mid, unit = h / 2, (h - 96) / 4
        for k in range(-2, 3):
            y = mid - k * unit
            canvas.create_line(24, y, w-24, y, fill="#496078" if not k else "#24384c")
        for i, label in enumerate(("A", "B", "A + B")):
            canvas.create_text(32 + i*80, 24, text=label, fill=colors[i], anchor="w")
        points = [waves(4*math.pi*j/720, angle.get()) for j in range(721)]
        for i, color in enumerate(colors):
            coords = [(24+j*(w-48)/720, mid-unit*p[i]) for j, p in enumerate(points)]
            canvas.create_line(coords, fill=color, width=3 if i == 2 else 2)
        amplitude = 2*abs(math.cos(math.radians(angle.get())/2))
        canvas.create_text(w-24, 24, text=f"Sum amplitude  {amplitude:.3f}", fill=ink, anchor="e")

    tk.Scale(root, from_=0, to=360, variable=angle, command=draw, orient="horizontal",
             label="Phase of B (degrees)", bg=bg, fg=ink, troughcolor="#30485e",
             highlightthickness=0).pack(fill="x")
    canvas.bind("<Configure>", draw)
    root.mainloop()


if __name__ == "__main__":
    main()
