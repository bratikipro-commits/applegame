import tkinter as tk
import webbrowser
import random
import threading

try:
    import winsound
except ImportError:
    winsound = None

bulo = 5
zyiv = 2
vaga_zagalna_kg = 40000
vaga_fury_kg = 13 * 1000
vaga_yabluka_g = 50

yabluka_v_furi = ((vaga_zagalna_kg - vaga_fury_kg) * 1000) // vaga_yabluka_g
pravylna_vidpovid = bulo - zyiv + yabluka_v_furi

zadacha_text = "Задача: у міши було 5 яблук він з'їв 2 скількі в нього залишилось яблук якшо привезли фуру яблук вагою 40000 кг якшо 1 яблуко вісить 50грам а фура 13 тон"

zapytannya_1 = [
    "Чи точно 1?",
    "Ще раз: точно 1?",
    "Подумай ще: точно 1?",
    "Серйозно 1?",
    "Останній раз питаю: точно 1?"
]

root = tk.Tk()
root.title("Задача про яблука")
root.geometry("780x560")

step_1 = 0
is_exploding = False
is_broken = False
nuke_after_id = None
afk_seconds = 0
afk_active = True
afk_stage = 0
ball_x = 340
ball_y = 95
ball_vx = 7
ball_vy = -5
sim_objects = []
win_hits = 0
last_win_x = None
last_win_y = None
hit_cooldown = False
falling_items = []

top_frame = tk.Frame(root, height=45)
top_frame.pack(pady=8)

nuke_btn = tk.Button(
    top_frame,
    text="☢️ ЧЕРВОНА КНОПКА ☢️",
    bg="red",
    fg="white",
    font=("Arial", 11, "bold")
)

zadacha_label = tk.Label(
    root,
    text=zadacha_text,
    wraplength=720,
    font=("Arial", 12),
    justify="center"
)
zadacha_label.pack(pady=8)

status_label = tk.Label(
    root,
    text="Впишіть вашу відповідь:",
    font=("Courier New", 11, "bold"),
    justify="center"
)
status_label.pack(pady=8)

entry = tk.Entry(root, font=("Arial", 14), width=30, justify="center")
entry.pack(pady=5)

submit_btn = tk.Button(root, text="Відповісти", font=("Arial", 12))
submit_btn.pack(pady=6)

canvas = tk.Canvas(root, width=720, height=195, bg="#e8f4f8", bd=2, relief="ridge")

def play_melody(notes):
    def worker():
        if winsound:
            for freq, dur in notes:
                winsound.Beep(freq, dur)
        else:
            root.bell()
    threading.Thread(target=worker, daemon=True).start()

def reset_afk(event=None):
    global afk_seconds, afk_stage
    if not afk_active or is_exploding or is_broken:
        return
    if afk_stage > 0:
        canvas.pack_forget()
        canvas.delete("all")
        afk_stage = 0
        status_label.config(text="О, ти повернувся! Впишіть вашу відповідь:", fg="black")
    afk_seconds = 0

def on_window_configure(event):
    global win_hits, last_win_x, last_win_y, hit_cooldown, is_broken
    if event.widget is not root or is_broken or is_exploding:
        return
    x = root.winfo_x()
    y = root.winfo_y()
    w = root.winfo_width()
    h = root.winfo_height()
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()

    if last_win_x is None:
        last_win_x, last_win_y = x, y
        return

    speed = abs(x - last_win_x) + abs(y - last_win_y)
    last_win_x, last_win_y = x, y

    at_edge = (x <= 12) or (y <= 12) or (x + w >= sw - 12) or (y + h >= sh - 45)
    if at_edge and speed > 18 and not hit_cooldown:
        hit_cooldown = True
        win_hits += 1
        play_melody([(150 + win_hits * 70, 70)])
        root.after(280, lambda: globals().update(hit_cooldown=False))
        if win_hits == 3:
            status_label.config(text="⚠️ ТРІЩИНА! Не бий вікно об край екрана!", fg="darkorange")
        elif win_hits >= 5:
            break_window()

def break_window():
    global is_broken, afk_active, falling_items, win_hits
    is_broken = True
    afk_active = False
    win_hits = 0
    root.title("💥 ВІКНО ЗЛАМАНО! 💥")
    play_melody([(900, 70), (650, 70), (400, 90), (200, 150), (110, 250)])

    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()

    overlay = tk.Toplevel(root)
    overlay.overrideredirect(True)
    overlay.geometry(f"{sw}x{sh}+0+0")
    overlay.attributes("-topmost", True)
    overlay.config(bg="#010203")
    overlay.attributes("-transparentcolor", "#010203")

    widgets = [
        (top_frame, "☢️ ЧЕРВОНА КНОПКА ☢️", "red", "white", ("Arial", 11, "bold")),
        (zadacha_label, zadacha_text, "#f0f0f0", "black", ("Arial", 12)),
        (status_label, status_label.cget("text"), "#f0f0f0", "red", ("Courier New", 11, "bold")),
        (entry, "1", "white", "black", ("Arial", 14)),
        (submit_btn, "Відповісти", "#e1e1e1", "black", ("Arial", 12))
    ]

    falling_items = []
    for w, txt, bg_c, fg_c, fnt in widgets:
        if w.winfo_ismapped():
            sx = w.winfo_rootx()
            sy = w.winfo_rooty()
            ww = w.winfo_width()
            wh = w.winfo_height()
            w.pack_forget()

            fly = tk.Label(overlay, text=txt, bg=bg_c, fg=fg_c, font=fnt, wraplength=720, bd=3, relief="raised", cursor="fleur")
            fly.place(x=sx, y=sy, width=ww, height=wh)
            item = {
                "widget": fly,
                "x": float(sx),
                "y": float(sy),
                "w": ww,
                "h": wh,
                "vx": random.uniform(-12.0, 12.0),
                "vy": random.uniform(-14.0, -4.0),
                "dragging": False,
                "drag_ox": 0,
                "drag_oy": 0,
                "last_mx": 0,
                "last_my": 0,
                "spin_state": 0
            }

            def start_drag(e, it=item):
                it["dragging"] = True
                it["drag_ox"] = e.x
                it["drag_oy"] = e.y
                it["last_mx"] = e.x_root
                it["last_my"] = e.y_root
                it["vx"] = 0.0
                it["vy"] = 0.0
                it["widget"].lift()

            def on_drag(e, it=item):
                if it["dragging"]:
                    nx = e.x_root - it["drag_ox"]
                    ny = e.y_root - it["drag_oy"]
                    it["vx"] = (e.x_root - it["last_mx"]) * 0.85
                    it["vy"] = (e.y_root - it["last_my"]) * 0.85
                    it["last_mx"] = e.x_root
                    it["last_my"] = e.y_root
                    it["x"] = float(nx)
                    it["y"] = float(ny)
                    it["widget"].place(x=int(nx), y=int(ny))

            def stop_drag(e, it=item):
                it["dragging"] = False

            fly.bind("<ButtonPress-1>", start_drag)
            fly.bind("<B1-Motion>", on_drag)
            fly.bind("<ButtonRelease-1>", stop_drag)
            falling_items.append(item)

    if canvas.winfo_ismapped():
        canvas.pack_forget()

    crack_canvas = tk.Canvas(root, width=780, height=560, highlightthickness=0)
    crack_canvas.place(x=0, y=0)
    crack_canvas.create_line(0, 0, 260, 210, 190, 390, 420, 560, fill="gray", width=3)
    crack_canvas.create_line(780, 0, 510, 180, 610, 360, 390, 560, fill="gray", width=3)
    crack_canvas.create_line(260, 210, 510, 180, fill="darkgray", width=2)
    crack_canvas.create_text(390, 220, text="💥 ТИ ЗЛАМАВ ВІКНО! ВСЕ ВИЛЕТІЛО НА РОБОЧИЙ СТІЛ! 💥", font=("Arial", 13, "bold"), fill="red")
    crack_canvas.create_text(390, 255, text="Хапай уламки мишкою, крути й кидай їх по екрану!", font=("Arial", 11, "bold"), fill="black")

    repair_btn = tk.Button(
        root,
        text="🔧 ПОЧИНИТИ ВІКНО 🔧",
        bg="#2ec4b6",
        fg="white",
        font=("Arial", 13, "bold"),
        padx=18,
        pady=8,
        command=lambda: restore_window(crack_canvas, overlay, repair_btn)
    )
    repair_btn.place(x=280, y=300)

    animate_fall(crack_canvas, overlay, sw, sh)

def animate_fall(crack_canvas, overlay, sw, sh):
    if not is_broken:
        return
    for item in falling_items:
        if not item["dragging"]:
            item["x"] += item["vx"]
            item["y"] += item["vy"]
            item["vy"] += 1.25

            if item["x"] < 0:
                item["x"] = 0.0
                item["vx"] = abs(item["vx"]) * 0.75
            elif item["x"] + item["w"] > sw:
                item["x"] = float(sw - item["w"])
                item["vx"] = -abs(item["vx"]) * 0.75

            if item["y"] < 0:
                item["y"] = 0.0
                item["vy"] = abs(item["vy"]) * 0.75
            elif item["y"] + item["h"] > sh - 45:
                item["y"] = float(sh - 45 - item["h"])
                if abs(item["vy"]) > 4.5:
                    play_melody([(120, 25)])
                item["vy"] = -item["vy"] * 0.55
                item["vx"] *= 0.88

            item["widget"].place(x=int(item["x"]), y=int(item["y"]))

        speed = abs(item["vx"]) + abs(item["vy"])
        if speed > 6.0:
            item["spin_state"] = (item["spin_state"] + 1) % 4
            reliefs = ("raised", "ridge", "sunken", "groove")
            item["widget"].config(relief=reliefs[item["spin_state"]])
        else:
            item["widget"].config(relief="raised")

    root.after(25, animate_fall, crack_canvas, overlay, sw, sh)

def restore_window(crack_canvas, overlay, repair_btn):
    global is_broken
    is_broken = False
    repair_btn.destroy()
    overlay.destroy()
    crack_canvas.destroy()
    root.title("Задача про яблука")
    play_melody([(440, 100), (554, 100), (659, 180)])
    top_frame.pack(pady=8)
    zadacha_label.pack(pady=8)
    status_label.pack(pady=8)
    entry.pack(pady=5)
    submit_btn.pack(pady=6)
    reset_game()
def draw_stickman(x, y, color="black", arm_up=False):
    canvas.create_oval(x - 7, y - 38, x + 7, y - 24, outline=color, width=2)
    canvas.create_line(x, y - 24, x, y - 8, fill=color, width=2)
    canvas.create_line(x, y - 8, x - 7, y + 6, fill=color, width=2)
    canvas.create_line(x, y - 8, x + 7, y + 6, fill=color, width=2)
    if arm_up:
        canvas.create_line(x, y - 20, x - 11, y - 32, fill=color, width=2)
        canvas.create_line(x, y - 20, x + 11, y - 32, fill=color, width=2)
    else:
        canvas.create_line(x, y - 20, x - 10, y - 12, fill=color, width=2)
        canvas.create_line(x, y - 20, x + 10, y - 12, fill=color, width=2)

def setup_afk_stage(stage):
    global sim_objects
    canvas.delete("all")
    sim_objects = []
    canvas.create_rectangle(0, 165, 720, 195, fill="#55a630", outline="")

    if stage == 1:
        status_label.config(text="1 хв тиші: Прийшли 2 стікмена і грають у волейбол!", fg="blue")
        canvas.create_line(360, 115, 360, 165, fill="black", width=3)
        canvas.create_line(355, 115, 365, 115, fill="red", width=3)
    elif stage == 2:
        status_label.config(text="2 хв: Прийшов цілий базар! Почалася жива історія!", fg="darkgreen")
        bazar_coords = (110, 230, 360, 490, 610)
        for x in bazar_coords:
            canvas.create_rectangle(x - 28, 125, x + 28, 165, fill="#d4a373", outline="black")
            canvas.create_polygon(x - 34, 125, x + 34, 125, x + 24, 108, x - 24, 108, fill="#e63946", outline="black")
            canvas.create_text(x, 145, text="🍎 БАЗАР", font=("Arial", 8, "bold"))
        for _ in range(5):
            sim_objects.append({"x": random.randint(40, 680), "dx": random.choice([-3, 3]), "color": random.choice(["blue", "purple", "brown", "black"])})
    elif stage == 3:
        status_label.config(text="3 хв: На місці базару побудували ціле місто!", fg="navy")
        buildings = ((55, 75, "#adb5bd"), (135, 50, "#6c757d"), (215, 85, "#ced4da"), (500, 60, "#8d99ae"), (585, 45, "#495057"), (660, 80, "#adb5bd"))
        for bx, by, col in buildings:
            canvas.create_rectangle(bx - 28, by, bx + 28, 165, fill=col, outline="black")
            for wy in range(by + 10, 155, 18):
                canvas.create_rectangle(bx - 16, wy, bx - 6, wy + 8, fill="yellow", outline="")
                canvas.create_rectangle(bx + 6, wy, bx + 16, wy + 8, fill="yellow", outline="")
        for _ in range(14):
            sim_objects.append({"x": random.randint(40, 680), "dx": random.choice([-4, 4]), "color": random.choice(["navy", "darkgreen", "black"])})
    elif stage == 4:
        status_label.config(text="4 хв: У місті побудували ШКОЛУ №540003!", fg="purple")
        canvas.create_rectangle(50, 75, 130, 165, fill="#adb5bd", outline="black")
        canvas.create_rectangle(590, 70, 670, 165, fill="#8d99ae", outline="black")
        canvas.create_rectangle(240, 55, 480, 165, fill="#ffb703", outline="black", width=2)
        canvas.create_polygon(230, 55, 490, 55, 360, 22, fill="#fb8500", outline="black")
        canvas.create_text(360, 82, text="ШКОЛА №540003", font=("Arial", 13, "bold"), fill="darkred")
        canvas.create_rectangle(342, 125, 378, 165, fill="#6f4e37", outline="black")
        for _ in range(15):
            sim_objects.append({"x": random.randint(40, 680), "dx": random.choice([-4, 4]), "color": random.choice(["blue", "orange", "green"])})
    elif stage == 5:
        status_label.config(text="5 хв: Прийшли інші чуваки і почали ВІЙНУ!", fg="red")
        canvas.create_rectangle(240, 65, 480, 165, fill="#b5838d", outline="black")
        canvas.create_text(360, 85, text="ШКОЛА №540003", font=("Arial", 11, "bold"))
        for _ in range(9):
            sim_objects.append({"x": random.randint(40, 310), "dx": random.choice([2, 3, -2]), "color": "blue", "side": "L"})
            sim_objects.append({"x": random.randint(410, 680), "dx": random.choice([-2, -3, 2]), "color": "red", "side": "R"})
    elif stage == 6:
        status_label.config(text="6 хв: Війна скінчилась, усе зламано... Прийшли 2 чєла грати в волейбол!", fg="darkred")
        ruin_coords = (90, 180, 540, 630)
        for rx in ruin_coords:
            canvas.create_polygon(rx - 25, 165, rx + 25, 165, rx + 10, 135, rx - 15, 145, fill="#6c757d", outline="black")
        canvas.create_line(360, 115, 360, 165, fill="black", width=3)

def animate_afk():
    global ball_x, ball_y, ball_vx, ball_vy, afk_active, afk_stage
    if afk_active and afk_stage > 0 and not is_broken:
        canvas.delete("dyn")
        if afk_stage in (1, 6):
            ball_x += ball_vx
            ball_y += ball_vy
            ball_vy += 0.45
            if ball_y >= 115:
                ball_y = 115
                ball_vy = -7.5
            if ball_x <= 255:
                ball_x = 255
                ball_vx = abs(ball_vx)
            elif ball_x >= 465:
                ball_x = 465
                ball_vx = -abs(ball_vx)
            draw_stickman(260, 159, "blue", arm_up=(ball_x < 360))
            draw_stickman(460, 159, "red", arm_up=(ball_x >= 360))
            canvas.create_oval(ball_x - 8, ball_y - 8, ball_x + 8, ball_y + 8, fill="yellow", outline="black", tags="dyn")
            if afk_stage == 6:
                canvas.create_text(360, 25, text="Чєли: Ой, м'яч полетів на клавіатуру...", font=("Arial", 10, "bold"), fill="darkred", tags="dyn")
        else:
            for obj in sim_objects:
                obj["x"] += obj["dx"]
                if obj["x"] < 25 or obj["x"] > 695:
                    obj["dx"] *= -1
                draw_stickman(obj["x"], 159, obj["color"], arm_up=(afk_stage == 5))
                if afk_stage == 5 and random.random() < 0.25:
                    tx = obj["x"] + (35 if obj["side"] == "L" else -35)
                    canvas.create_line(obj["x"], 142, tx, 142, fill="orange", width=2, tags="dyn")
                    canvas.create_oval(tx - 4, 138, tx + 4, 146, fill="red", outline="", tags="dyn")
    root.after(70, animate_afk)

def afk_timer():
    global afk_seconds, afk_active, afk_stage
    if afk_active and not is_exploding and not is_broken:
        afk_seconds += 1
        new_stage = afk_seconds // 60
        if new_stage > afk_stage and new_stage <= 6:
            afk_stage = new_stage
            if afk_stage == 1:
                canvas.pack(pady=5)
            setup_afk_stage(afk_stage)
            play_melody([(330, 120), (440, 150)])
            if afk_stage == 6:
                root.after(4500, trigger_accidental_nuke)
    root.after(1000, afk_timer)

def trigger_accidental_nuke():
    global afk_active, afk_stage
    if afk_stage == 6 and afk_active and not is_broken:
        afk_active = False
        canvas.create_text(360, 50, text="💥 ВИПАДКОВО НАТИСНУЛИ '1' -> ЯДЄРКА! 💥", font=("Arial", 13, "bold"), fill="red", tags="dyn")
        play_melody([(700, 150), (350, 250)])
        root.after(1500, lambda: (canvas.pack_forget(), start_nuke()))

def reset_game():
    global step_1, is_exploding, nuke_after_id, afk_seconds, afk_active, afk_stage, win_hits
    if nuke_after_id:
        root.after_cancel(nuke_after_id)
        nuke_after_id = None
    step_1 = 0
    is_exploding = False
    afk_seconds = 0
    afk_stage = 0
    win_hits = 0
    afk_active = True
    canvas.pack_forget()
    canvas.delete("all")
    nuke_btn.pack_forget()
    zadacha_label.config(text=zadacha_text, fg="black", font=("Arial", 12))
    status_label.config(text="Впишіть вашу відповідь:", fg="black")
    entry.config(state="normal")
    submit_btn.config(state="normal")
    entry.delete(0, tk.END)
    entry.focus()

def open_google_tabs(count=10):
    if count > 0:
        url = "https://google.com((40000-13000)*1000)%2F50"
        webbrowser.open(url)
        root.after(200, open_google_tabs, count - 1)

def show_67_art(lines, idx=0, current=""):
    if idx < len(lines):
        current += lines[idx] + "\n"
        status_label.config(text=current)
        root.after(300, show_67_art, lines, idx + 1, current)
def open_msm_parody():
    global afk_active
    afk_active = False
    msm_win = tk.Toplevel(root)
    msm_win.title("MY SINGING MONSTERS: APPLE & CODE EDITION")
    msm_win.geometry("760x540")
    msm_win.configure(bg="#162b16")

    choir_state = {"active": False}

    def on_close():
        choir_state["active"] = False
        msm_win.destroy()
        reset_game()

    msm_win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Label(msm_win, text="🎶 MY SINGING MONSTERS: ОСТРІВ ЯБЛУК І КОДУ 🎶", bg="#162b16", fg="#7CFC00", font=("Arial", 15, "bold")).pack(pady=10)
    tk.Label(msm_win, text="Натискай на монстрів, щоб вони співали зі звуком, або увімкни хор!", bg="#162b16", fg="white", font=("Arial", 10)).pack()

    lyrics_label = tk.Label(msm_win, text="♪ ... ♪", bg="#0d1a0d", fg="#00FF66", font=("Courier New", 14, "bold"), width=48, height=2)
    lyrics_label.pack(pady=10)

    monsters_data = [
        {"name": "Мамут-Яблуко", "art": "  ( 🍎 )\n [ 0 1 ]\n /| A |\\\n  d   b ", "sound": "БАМ! БА-БАМ! 🍎01", "color": "#ff4d4d", "notes": [(130, 170), (130, 170), (165, 250)]},
        {"name": "Барабамінь-Код", "art": "  { #7 }\n ( 🍎🍎 )\n /| Z 9 |\\\n  |   | ", "sound": "ТУМ-ТУМ-ТУРУМ! #7Z", "color": "#ffa64d", "notes": [(196, 110), (147, 110), (196, 110), (220, 180)]},
        {"name": "Палезатор-Біт", "art": "   /1\\ \n  ( 🍎 )\n <| X 0 |>\n  /   \\ ", "sound": "ДУ-ДУ-ДУ-ВАУ! 1X0", "color": "#ffff4d", "notes": [(330, 140), (392, 140), (440, 140), (523, 220)]},
        {"name": "Лягашка-Глітч", "art": "  @🍎@ \n ( Q_W )\n /| 5 4 |\\\n  ^   ^ ", "sound": "ЛА-ЛА-ЛА-ЛА-ЛА! QW54", "color": "#4dff4d", "notes": [(440, 120), (494, 120), (523, 120), (494, 120), (440, 180)]},
        {"name": "Кучеряв-Ядро", "art": " ~🍎🍎~\n ( E 8 )\n /| 1 0 |\\\n  L   J ", "sound": "ШУ-БІ-ДУ-БА! E810", "color": "#4dd2ff", "notes": [(587, 130), (659, 130), (587, 130), (784, 220)]},
        {"name": "Коробас-40000", "art": " [☢️🍎☢️]\n | 540 |\n | 003 |\n  d===b ", "sound": "ДАБСТЕП-ЯБЛУКО-БАС! 540003", "color": "#d24dff", "notes": [(880, 90), (440, 90), (220, 110), (110, 280)]}
    ]

    grid_frame = tk.Frame(msm_win, bg="#162b16")
    grid_frame.pack(pady=5)
    cards = []

    def sing(idx):
        m = monsters_data[idx]
        lyrics_label.config(text=f"🎤 {m['name']}: {m['sound']}", fg=m["color"])
        cards[idx].config(bg="#335c33", relief="sunken")
        play_melody(m["notes"])
        if msm_win.winfo_exists():
            msm_win.after(450, lambda: cards[idx].config(bg="#223d22", relief="raised") if msm_win.winfo_exists() else None)

    for i, m in enumerate(monsters_data):
        card = tk.Frame(grid_frame, bg="#223d22", bd=3, relief="raised", padx=12, pady=8)
        card.grid(row=i // 3, column=i % 3, padx=10, pady=10)
        cards.append(card)
        tk.Label(card, text=m["art"], bg="#223d22", fg=m["color"], font=("Courier New", 11, "bold")).pack()
        tk.Label(card, text=m["name"], bg="#223d22", fg="white", font=("Arial", 10, "bold")).pack(pady=4)
        tk.Button(card, text="Співати 🎵", bg=m["color"], fg="black", font=("Arial", 9, "bold"), command=lambda idx=i: sing(idx)).pack()

    def choir_loop():
        if choir_state["active"] and msm_win.winfo_exists():
            sing(random.randint(0, len(monsters_data) - 1))
            msm_win.after(750, choir_loop)

    def toggle_choir():
        choir_state["active"] = not choir_state["active"]
        if choir_state["active"]:
            choir_btn.config(text="⏹ Зупинити хор", bg="orange")
            choir_loop()
        else:
            choir_btn.config(text="▶️ Увімкнути хор усіх монстрів", bg="#7CFC00")

    controls = tk.Frame(msm_win, bg="#162b16")
    controls.pack(pady=10)
    choir_btn = tk.Button(controls, text="▶️ Увімкнути хор усіх монстрів", bg="#7CFC00", fg="black", font=("Arial", 11, "bold"), command=toggle_choir)
    choir_btn.pack(side="left", padx=10)
    tk.Button(controls, text="Повернутися до задачі", bg="white", fg="black", font=("Arial", 11), command=on_close).pack(side="left", padx=10)
def start_nuke():
    global nuke_after_id, afk_active
    afk_active = False
    canvas.pack_forget()
    nuke_btn.pack_forget()
    entry.config(state="disabled")
    submit_btn.config(state="disabled")
    status_label.config(text="")
    zadacha_label.config(text="Автор: ЩО ТИ НАРОБИВ?!", fg="red", font=("Arial", 14, "bold"))
    play_melody([(600, 150), (450, 150), (300, 250)])
    nuke_after_id = root.after(1300, nuke_step_2)

def nuke_step_2():
    global nuke_after_id
    zadacha_label.config(text="Автор: ТИ ЗАПУСТИВ ЯДЄРКУ! ☢️💥")
    play_melody([(800, 200), (400, 200), (800, 200)])
    nuke_after_id = root.after(1500, nuke_step_3)

def nuke_step_3():
    global is_exploding, nuke_after_id
    is_exploding = True
    entry.config(state="normal")
    submit_btn.config(state="normal")
    entry.delete(0, tk.END)
    entry.focus()
    zadacha_label.config(text="Автор: ТІКАЙ, ЗАРАЗ БУДЕ ВИБУХ З ЦИФЕР!")
    status_label.config(text="💥 ВИБУХ! Встигни щось ввести! 💥", fg="red")
    play_melody([(250, 120), (180, 120), (120, 150), (90, 300)])
    nuke_after_id = root.after(1000, explosion_anim, 0)

def explosion_anim(frame):
    global is_exploding, nuke_after_id
    if frame < 28:
        rows = []
        width = 12 + (frame % 15) * 3
        height = 5 + (frame % 8)
        for _ in range(height):
            row = "".join(random.choice("0123456789 ") for _ in range(width))
            rows.append(row)
        zadacha_label.config(text="\n".join(rows), fg="darkorange", font=("Courier New", 10, "bold"))
        nuke_after_id = root.after(150, explosion_anim, frame + 1)
    else:
        is_exploding = False
        entry.config(state="disabled")
        submit_btn.config(state="disabled")
        binary_anim(0)

def binary_anim(frame):
    global nuke_after_id
    full_binary = " ".join(format(b, "08b") for b in zadacha_text.encode("utf-8"))
    if frame < 12:
        chunk = full_binary[: 40 + frame * 35]
        zadacha_label.config(text=chunk, fg="green", font=("Courier New", 10, "bold"))
        status_label.config(text="Цифри складаються у бінарний код...", fg="green")
        nuke_after_id = root.after(180, binary_anim, frame + 1)
    else:
        decode_anim(0, full_binary)

def decode_anim(step, full_binary):
    global nuke_after_id
    total_steps = 15
    if step <= total_steps:
        cut = int(len(zadacha_text) * (step / total_steps))
        decoded_part = zadacha_text[:cut]
        rem_len = max(0, len(zadacha_text) - cut)
        binary_tail = full_binary[cut * 4 : cut * 4 + rem_len * 3]
        zadacha_label.config(text=decoded_part + binary_tail, fg="darkgreen", font=("Courier New", 11, "bold"))
        status_label.config(text="Бінарний код перетворюється на задачу...", fg="darkgreen")
        nuke_after_id = root.after(180, decode_anim, step + 1, full_binary)
    else:
        status_label.config(text="Все почалося заново!", fg="blue")
        nuke_after_id = root.after(1200, reset_game)

nuke_btn.config(command=start_nuke)

def check_answer(event=None):
    global step_1, is_exploding, nuke_after_id, afk_seconds
    if is_broken:
        return
    reset_afk()
    afk_seconds = 0
    vidpovid = entry.get().strip().lower()
    entry.delete(0, tk.END)

    if not vidpovid:
        return

    if is_exploding:
        if vidpovid == "1":
            if nuke_after_id:
                root.after_cancel(nuke_after_id)
                nuke_after_id = None
            is_exploding = False
            entry.config(state="disabled")
            submit_btn.config(state="disabled")
            zadacha_label.config(text="ГЛІТЧ ВИБУХУ! Завантаження секретного світу...", fg="purple", font=("Arial", 13, "bold"))
            status_label.config(text="Відкриваємо My Singing Monsters: Apple Edition!", fg="green")
            play_melody([(330, 100), (440, 100), (554, 100), (659, 250)])
            root.after(800, open_msm_parody)
        return

    if step_1 > 0:
        if vidpovid == "1":
            if step_1 < len(zapytannya_1):
                status_label.config(text=zapytannya_1[step_1], fg="black")
                step_1 += 1
            elif step_1 == len(zapytannya_1):
                status_label.config(text=f"Подумай довше! Ось перші 2 цифри відповіді: {str(pravylna_vidpovid)[:2]}\nВпишіть вашу відповідь:", fg="black")
                step_1 += 1
            elif step_1 == len(zapytannya_1) + 1:
                status_label.config(text=f"Напиши правильну відповідь! Ось вона: {pravylna_vidpovid}\nВпишіть вашу відповідь:", fg="black")
                step_1 += 1
            else:
                status_label.config(text="Для таких умів тільки в це іграть!", fg="red")
                webbrowser.open("https://roblox.com")
                step_1 = 0
        elif vidpovid == str(pravylna_vidpovid):
            status_label.config(text="Нарешті! Правильно!", fg="green")
            play_melody([(523, 150), (659, 150), (784, 300)])
            step_1 = 0
        else:
            status_label.config(text=f"Неправильно. Правильна відповідь: {pravylna_vidpovid}", fg="red")
            step_1 = 0
        return

    if vidpovid == "незнаю" or vidpovid == "не знаю":
        status_label.config(text="Не знаєш? Зараз порахуємо разом!", fg="blue")
        open_google_tabs(10)

    elif vidpovid == "67":
        malyunok_67 = [
            "Ви відкрили секретну кінцівку 67!\n",
            " 🍎🍎🍎    🍎🍎🍎🍎🍎 ",
            "🍎             🍎 ",
            "🍎            🍎  ",
            "🍎🍎🍎🍎      🍎   ",
            "🍎    🍎    🍎    ",
            "🍎    🍎   🍎     ",
            " 🍎🍎🍎    🍎      "
        ]
        play_melody([(392, 150), (523, 150), (659, 150), (784, 300)])
        show_67_art(malyunok_67)

    elif vidpovid == "1":
        nuke_btn.pack()
        first_q = zapytannya_1.pop(0)
        zapytannya_1.insert(0, first_q)
        status_label.config(text=first_q, fg="black")
        step_1 = 1

    elif vidpovid == str(pravylna_vidpovid):
        status_label.config(text="Правильно! Молодець!", fg="green")
        play_melody([(523, 150), (659, 150), (784, 300)])

    else:
        status_label.config(text=f"Неправильно. Правильна відповідь: {pravylna_vidpovid}", fg="red")

submit_btn.config(command=check_answer)
entry.bind("<Return>", check_answer)
entry.bind("<Key>", reset_afk)
root.bind("<Configure>", on_window_configure)
entry.focus()

afk_timer()
animate_afk()

root.mainloop()
