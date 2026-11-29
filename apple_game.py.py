import tkinter as tk
import webbrowser
import random
import threading
import math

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

lang = "uk"

TEXTS = {
    "uk": {
        "title": "Задача про яблука (Ultimate Edition)",
        "lang_btn": "🌐 Мова: УКР",
        "gople_btn": "🔍 Gople",
        "task": "Задача: у міши було 5 яблук він з'їв 2 скількі в нього залишилось яблук якшо привезли фуру яблук вагою 40000 кг якшо 1 яблуко вісить 50грам а фура 13 тон",
        "prompt": "Впишіть вашу відповідь:",
        "submit": "Відповісти",
        "correct": "Правильно! Молодець! 🎉",
        "finally_correct": "Нарешті! Правильно! 🎉",
        "wrong": f"Неправильно. Правильна відповідь: {pravylna_vidpovid}",
        "q1": ["Чи точно 1?", "Ще раз: точно 1?", "Подумай ще: точно 1?", "Серйозно 1?", "Останній раз питаю: точно 1?"],
        "think": f"Подумай довше! Ось перші 2 цифри відповіді: {str(pravylna_vidpovid)[:2]}\nВпишіть вашу відповідь:",
        "write_right": f"Напиши правильну відповідь! Ось вона: {pravylna_vidpovid}\nВпишіть вашу відповідь:",
        "roblox": "Для таких умів тільки в це іграть!",
        "art67": "Ви відкрили секретну кінцівку 67!\n",
        "crack_warn": "⚠️ ТРІЩИНА! Не бий вікно об край екрана!",
        "broken_title": "💥 ВІКНО ЗЛАМАНО! 💥",
        "broken_msg": "💥 ТИ ЗЛАМАВ ВІКНО! ВСЕ ВИЛЕТІЛО НА РОБОЧИЙ СТІЛ! 💥",
        "broken_sub": "Хапай уламки мишкою, крути й кидай їх по екрану!",
        "repair": "🔧 ПОЧИНИТИ ВІКНО 🔧",
        "back_prompt": "О, ти повернувся! Впишіть вашу відповідь:",
        "nuke1": "Автор: ЩО ТИ НАРОБИВ?!",
        "nuke2": "Автор: ТИ ЗАПУСТИВ ЯДЄРКУ! ☢️💥",
        "nuke3": "Автор: ТІКАЙ, ЗАРАЗ БУДЕ ВИБУХ З ЦИФЕР!",
        "nuke_boom": "💥 ВИБУХ! Встигни щось ввести! 💥",
        "nuke_bin": "Цифри складаються у бінарний код...",
        "nuke_dec": "Бінарний код перетворюється на задачу...",
        "nuke_reset": "Все почалося заново!",
        "glitch": "ГЛІТЧ ВИБУХУ! Завантаження секретного світу...",
        "msm_open": "Відкриваємо My Singing Apples: Code Edition!",
        "msm_title": "🎶 MY SINGING APPLES: ОСТРІВ ЯБЛУК І КОДУ 🎶",
        "msm_sub": "Натискай на монстрів, щоб вони співали зі звуком, або увімкни хор!",
        "sing_btn": "Співати 🎵",
        "choir_on": "▶️ Увімкнути хор усіх монстрів",
        "choir_off": "⏹ Зупинити хор",
        "back_task": "Повернутися до задачі",
        "bh_msg": "🌌 ТИ СТВОРИВ ЧОРНУ ДІРУ! ВОНА ЗАТЯГУЄ ВСЕ! 🌌",
        "hack_msg": "💻 ЗЛОМ СИСТЕМИ... ПІДБИРАЄМО ВІДПОВІДЬ... 💻",
        "misha_msg": "🤢 МІША З'ЇВ УСІ 540 003 ЯБЛУКА І ЛОПНУВ! 🤢",
        "rain_msg": "🍎🌧️ ОБЕРЕЖНО! ЯБЛУЧНИЙ ДОЩ! 🌧️🍎"
    },
    "en": {
        "title": "Apple Math Problem (Ultimate Edition)",
        "lang_btn": "🌐 Lang: ENG",
        "gople_btn": "🔍 Gople",
        "task": "Problem: Misha had 5 apples, he ate 2. How many apples are left if a truck arrived weighing 40000 kg, 1 apple weighs 50g and the truck weighs 13 tons?",
        "prompt": "Enter your answer:",
        "submit": "Submit",
        "correct": "Correct! Well done! 🎉",
        "finally_correct": "Finally! Correct! 🎉",
        "wrong": f"Wrong. The correct answer is: {pravylna_vidpovid}",
        "q1": ["Are you sure it's 1?", "Again: really 1?", "Think more: is it 1?", "Seriously 1?", "Last time asking: is it 1?"],
        "think": f"Think longer! Here are the first 2 digits: {str(pravylna_vidpovid)[:2]}\nEnter your answer:",
        "write_right": f"Write the correct answer! Here it is: {pravylna_vidpovid}\nEnter your answer:",
        "roblox": "For minds like yours, only this game fits!",
        "art67": "You unlocked secret ending 67!\n",
        "crack_warn": "⚠️ CRACK! Stop hitting the window against the screen edge!",
        "broken_title": "💥 WINDOW BROKEN! 💥",
        "broken_msg": "💥 YOU BROKE THE WINDOW! EVERYTHING FLEW TO THE DESKTOP! 💥",
        "broken_sub": "Grab the shards with your mouse, spin and throw them!",
        "repair": "🔧 REPAIR WINDOW 🔧",
        "back_prompt": "Oh, you're back! Enter your answer:",
        "nuke1": "Author: WHAT HAVE YOU DONE?!",
        "nuke2": "Author: YOU LAUNCHED A NUKE! ☢️💥",
        "nuke3": "Author: RUN, NUMBER EXPLOSION INCOMING!",
        "nuke_boom": "💥 EXPLOSION! Type something fast! 💥",
        "nuke_bin": "Numbers are forming binary code...",
        "nuke_dec": "Binary code is decoding back into the task...",
        "nuke_reset": "Everything started over!",
        "glitch": "EXPLOSION GLITCH! Loading secret world...",
        "msm_open": "Opening My Singing Apples: Code Edition!",
        "msm_title": "🎶 MY SINGING APPLES: APPLE & CODE ISLAND 🎶",
        "msm_sub": "Click on monsters to make them sing with sound, or start the choir!",
        "sing_btn": "Sing 🎵",
        "choir_on": "▶️ Start Full Monster Choir",
        "choir_off": "⏹ Stop Choir",
        "back_task": "Back to Task",
        "bh_msg": "🌌 YOU CREATED A BLACK HOLE! IT SUCKS EVERYTHING IN! 🌌",
        "hack_msg": "💻 HACKING SYSTEM... BRUTEFORCING ANSWER... 💻",
        "misha_msg": "🤢 MISHA ATE ALL 540,003 APPLES AND EXPLODED! 🤢",
        "rain_msg": "🍎🌧️ WATCH OUT! APPLE RAIN! 🌧️🍎"
    }
}

def t(key):
    return TEXTS[lang][key]

root = tk.Tk()
root.title(t("title"))
root.geometry("800x580")

step_1 = 0
is_exploding = False
is_broken = False
is_special_anim = False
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

top_bar = tk.Frame(root)
top_bar.pack(fill="x", padx=12, pady=6)

gople_open_btn = tk.Button(top_bar, text=t("gople_btn"), bg="#4285F4", fg="white", font=("Arial", 10, "bold"))
gople_open_btn.pack(side="left")

lang_btn = tk.Button(top_bar, text=t("lang_btn"), bg="#eeeeee", fg="black", font=("Arial", 10, "bold"))
lang_btn.pack(side="right")

top_frame = tk.Frame(root, height=42)
top_frame.pack(pady=4)

nuke_btn = tk.Button(
    top_frame,
    text="☢️ ЧЕРВОНА КНОПКА ☢️",
    bg="red",
    fg="white",
    font=("Arial", 11, "bold")
)

zadacha_label = tk.Label(
    root,
    text=t("task"),
    wraplength=730,
    font=("Arial", 12),
    justify="center"
)
zadacha_label.pack(pady=8)

status_label = tk.Label(
    root,
    text=t("prompt"),
    font=("Courier New", 11, "bold"),
    justify="center"
)
status_label.pack(pady=8)

entry = tk.Entry(root, font=("Arial", 14), width=30, justify="center")
entry.pack(pady=5)

submit_btn = tk.Button(root, text=t("submit"), font=("Arial", 12))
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

def toggle_language():
    global lang
    if is_broken or is_exploding or is_special_anim:
        return
    lang = "en" if lang == "uk" else "uk"
    root.title(t("title"))
    lang_btn.config(text=t("lang_btn"))
    gople_open_btn.config(text=t("gople_btn"))
    zadacha_label.config(text=t("task"))
    status_label.config(text=t("prompt"), fg="black")
    submit_btn.config(text=t("submit"))
    nuke_btn.config(text="☢️ ЧЕРВОНА КНОПКА ☢️" if lang == "uk" else "☢️ RED BUTTON ☢️")

lang_btn.config(command=toggle_language)
def open_gople():
    g_win = tk.Toplevel(root)
    g_win.title("Gople Search & Calculator")
    g_win.geometry("680x520")
    g_win.configure(bg="white")

    header = tk.Frame(g_win, bg="white")
    header.pack(pady=10)

    logo_colors = (("#4285F4", "G"), ("#EA4335", "o"), ("#FBBC05", "p"), ("#4285F4", "l"), ("#34A853", "e"))
    for col, ch in logo_colors:
        tk.Label(header, text=ch, fg=col, bg="white", font=("Arial", 28, "bold")).pack(side="left")

    search_frame = tk.Frame(g_win, bg="white")
    search_frame.pack(pady=5)

    s_entry = tk.Entry(search_frame, font=("Arial", 13), width=36, bd=2, relief="groove")
    s_entry.pack(side="left", padx=6, ipady=4)

    result_box = tk.Label(
        g_win,
        text="Введи запит у Gople або користуйся калькулятором нижче!" if lang == "uk" else "Search anything in Gople or use the calculator below!",
        bg="#f8f9fa",
        fg="#202124",
        font=("Arial", 10),
        wraplength=620,
        justify="left",
        bd=1,
        relief="solid",
        padx=10,
        pady=8
    )
    result_box.pack(pady=8, fill="x", padx=25)

    def do_search(event=None):
        q = s_entry.get().strip().lower()
        play_melody([(520, 60)])
        if not q:
            return
        if "калькулятор" in q or "calc" in q:
            result_box.config(text="🧮 Калькулятор вже відкрито прямо під пошуком! Рахуй: (40000 - 13000) * 1000 / 50 + 5 - 2" if lang == "uk" else "🧮 Calculator is right below! Calculate: (40000 - 13000) * 1000 / 50 + 5 - 2")
        elif "яблук" in q or "apple" in q or "задач" in q or "відповід" in q or "answer" in q:
            result_box.config(text="🔍 Gople Знайшов: У фурі 27 000 кг чистих яблук = 540 000 шт. Плюс 5 було, мінус 2 з'їв = 540 003 яблук!" if lang == "uk" else "🔍 Gople Found: 27,000 kg pure apples = 540,000 pcs. Plus 5 had, minus 2 eaten = 540,003 apples!")
        elif "міша" in q or "misha" in q:
            result_box.config(text="🔍 Досьє на Мішу: Любить фури по 40 тонн. Спробуй ввести слово 'міша' у головному вікні гри!" if lang == "uk" else "🔍 Misha Dossier: Loves 40-ton apple trucks. Try typing 'misha' in the main game!")
        elif "67" in q:
            result_box.config(text="🔍 Секрет 67: Магічне яблучне число. Введи 67 у відповідь!" if lang == "uk" else "🔍 Secret 67: Magic apple number. Enter 67 as an answer!")
        elif "секрет" in q or "кінцівк" in q or "secret" in q or "ending" in q:
            result_box.config(text="🕵️ Підказки Gople: спробуй ввести 1, 67, 0, незнаю, взлом, міша, спам, або стукни вікном 5 разів об край екрана!" if lang == "uk" else "🕵️ Gople Hints: try typing 1, 67, 0, idk, hack, misha, spam, or slam the window 5 times against the screen edge!")
        elif "ядер" in q or "nuke" in q:
            result_box.config(text="☢️ Обережно! Червона кнопка з'являється після введення цифри 1." if lang == "uk" else "☢️ Careful! The red button appears after typing 1.")
        else:
            try:
                allowed = set("0123456789+-*/(). ")
                if all(c in allowed for c in q):
                    ans = eval(q)
                    result_box.config(text=f"🧮 Gople Калькулятор: {q} = {ans}")
                else:
                    result_box.config(text=f"🔍 Gople Пошук за запитом '{q}': Знайдено 540 003 результати про яблука Міші!" if lang == "uk" else f"🔍 Gople Search for '{q}': Found 540,003 results about Misha's apples!")
            except Exception:
                result_box.config(text="🔍 Gople Пошук: Нічого не знайдено, крім 540 003 яблук.")

    def lucky_search():
        facts = [
            "🍀 Мені пощастить: Фура важить 13 000 кг, а яблука — 27 000 кг!",
            "🍀 Мені пощастить: Якщо нічого не натискати 1 хвилину, прийдуть стікмени!",
            "🍀 Мені пощастить: Під час ядерного вибуху встигни вписати 1!",
            "🍀 Мені пощастить: Спробуй ввести 0 у головному вікні!"
        ]
        result_box.config(text=random.choice(facts))
        play_melody([(600, 80), (750, 100)])

    tk.Button(search_frame, text="Пошук Gople" if lang == "uk" else "Gople Search", bg="#4285F4", fg="white", font=("Arial", 10, "bold"), command=do_search).pack(side="left", padx=4, ipady=3)
    tk.Button(search_frame, text="Мені пощастить" if lang == "uk" else "I'm Feeling Lucky", bg="#f1f3f4", fg="black", font=("Arial", 10), command=lucky_search).pack(side="left", padx=4, ipady=3)
    s_entry.bind("<Return>", do_search)

    calc_frame = tk.Frame(g_win, bg="#e8eaed", bd=2, relief="ridge", padx=12, pady=10)
    calc_frame.pack(pady=8)

    tk.Label(calc_frame, text="🧮 Gople Calculator", bg="#e8eaed", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=4, pady=4)

    calc_disp = tk.Entry(calc_frame, font=("Courier New", 16, "bold"), width=22, justify="right", bd=2, relief="sunken")
    calc_disp.grid(row=1, column=0, columnspan=4, pady=6)

    def calc_press(val):
        play_melody([(400, 30)])
        if val == "C":
            calc_disp.delete(0, tk.END)
        elif val == "=":
            try:
                expr = calc_disp.get()
                res = eval(expr)
                if isinstance(res, float) and res.is_integer():
                    res = int(res)
                calc_disp.delete(0, tk.END)
                calc_disp.insert(0, str(res))
            except Exception:
                calc_disp.delete(0, tk.END)
                calc_disp.insert(0, "Error")
        else:
            calc_disp.insert(tk.END, val)

    buttons = (
        ("7", "8", "9", "/"),
        ("4", "5", "6", "*"),
        ("1", "2", "3", "-"),
        ("C", "0", "=", "+")
    )

    for r_idx, row in enumerate(buttons):
        for c_idx, b_txt in enumerate(row):
            bg_b = "#4285F4" if b_txt == "=" else ("#ea4335" if b_txt == "C" else "white")
            fg_b = "white" if b_txt in ("=", "C") else "black"
            tk.Button(
                calc_frame,
                text=b_txt,
                width=5,
                height=1,
                bg=bg_b,
                fg=fg_b,
                font=("Arial", 12, "bold"),
                command=lambda v=b_txt: calc_press(v)
            ).grid(row=r_idx + 2, column=c_idx, padx=3, pady=3)

gople_open_btn.config(command=open_gople)
def reset_afk(event=None):
    global afk_seconds, afk_stage
    if not afk_active or is_exploding or is_broken or is_special_anim:
        return
    if afk_stage > 0:
        canvas.pack_forget()
        canvas.delete("all")
        afk_stage = 0
        status_label.config(text=t("back_prompt"), fg="black")
    afk_seconds = 0

def on_window_configure(event):
    global win_hits, last_win_x, last_win_y, hit_cooldown, is_broken
    if event.widget is not root or is_broken or is_exploding or is_special_anim:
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
            status_label.config(text=t("crack_warn"), fg="darkorange")
        elif win_hits >= 5:
            break_window()

def break_window():
    global is_broken, afk_active, falling_items, win_hits
    is_broken = True
    afk_active = False
    win_hits = 0
    root.title(t("broken_title"))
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
        (zadacha_label, t("task"), "#f0f0f0", "black", ("Arial", 12)),
        (status_label, status_label.cget("text"), "#f0f0f0", "red", ("Courier New", 11, "bold")),
        (entry, "1", "white", "black", ("Arial", 14)),
        (submit_btn, t("submit"), "#e1e1e1", "black", ("Arial", 12))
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

    crack_canvas = tk.Canvas(root, width=800, height=540, highlightthickness=0)
    crack_canvas.place(x=0, y=40)
    crack_canvas.create_line(0, 0, 260, 210, 190, 390, 420, 540, fill="gray", width=3)
    crack_canvas.create_line(800, 0, 510, 180, 610, 360, 390, 540, fill="gray", width=3)
    crack_canvas.create_line(260, 210, 510, 180, fill="darkgray", width=2)
    crack_canvas.create_text(400, 190, text=t("broken_msg"), font=("Arial", 12, "bold"), fill="red")
    crack_canvas.create_text(400, 225, text=t("broken_sub"), font=("Arial", 11, "bold"), fill="black")

    repair_btn = tk.Button(
        root,
        text=t("repair"),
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
    root.title(t("title"))
    play_melody([(440, 100), (554, 100), (659, 180)])
    top_frame.pack(pady=4)
    zadacha_label.pack(pady=8)
    status_label.pack(pady=8)
    entry.pack(pady=5)
    submit_btn.pack(pady=6)
    reset_game()
def start_black_hole():
    global is_special_anim, afk_active
    is_special_anim = True
    afk_active = False
    canvas.pack_forget()
    nuke_btn.pack_forget()
    entry.config(state="disabled")
    submit_btn.config(state="disabled")
    status_label.config(text=t("bh_msg"), fg="purple")
    play_melody([(500, 100), (400, 100), (300, 100), (200, 150), (100, 300)])

    bh_canvas = tk.Canvas(root, width=800, height=540, bg="#0b090a", highlightthickness=0)
    bh_canvas.place(x=0, y=40)

    items = [
        {"txt": "Задача: 5 яблук...", "angle": 0.0, "dist": 260.0, "color": "white"},
        {"txt": "40000 кг фура", "angle": 1.2, "dist": 240.0, "color": "#4cc9f0"},
        {"txt": "13 тон", "angle": 2.4, "dist": 220.0, "color": "#f72585"},
        {"txt": "50 грам", "angle": 3.6, "dist": 250.0, "color": "#fee440"},
        {"txt": "[ Відповісти ]", "angle": 4.8, "dist": 230.0, "color": "#80ed99"},
        {"txt": "🍎 🍎 🍎", "angle": 5.5, "dist": 270.0, "color": "#ff4d4d"}
    ]

    def anim_bh(step):
        global is_special_anim
        if step < 85:
            bh_canvas.delete("all")
            r_hole = 18 + int(math.sin(step * 0.3) * 4)
            bh_canvas.create_oval(400 - r_hole - 12, 250 - r_hole - 12, 400 + r_hole + 12, 250 + r_hole + 12, outline="#7209b7", width=4)
            bh_canvas.create_oval(400 - r_hole, 250 - r_hole, 400 + r_hole, 250 + r_hole, fill="black", outline="#f72585", width=2)
            bh_canvas.create_text(400, 40, text=t("bh_msg"), fill="#e0aaff", font=("Arial", 12, "bold"))

            for it in items:
                it["angle"] += 0.18
                it["dist"] = max(0.0, it["dist"] - 3.1)
                px = 400 + math.cos(it["angle"]) * it["dist"]
                py = 250 + math.sin(it["angle"]) * it["dist"]
                if it["dist"] > 12:
                    bh_canvas.create_text(px, py, text=it["txt"], fill=it["color"], font=("Courier New", 11, "bold"))

            root.after(35, anim_bh, step + 1)
        else:
            bh_canvas.destroy()
            is_special_anim = False
            reset_game()

    anim_bh(0)

def start_hacker_ending():
    global is_special_anim, afk_active
    is_special_anim = True
    afk_active = False
    root.configure(bg="black")
    top_bar.configure(bg="black")
    top_frame.configure(bg="black")
    zadacha_label.configure(bg="black", fg="#00ff00")
    status_label.configure(bg="black", fg="#00ff00", text=t("hack_msg"))
    entry.config(state="disabled")
    submit_btn.config(state="disabled")
    play_melody([(800, 70), (1200, 70), (600, 70), (1400, 90)])

    def hack_step(cnt):
        global is_special_anim
        if cnt < 22:
            fake_code = "".join(random.choice("01ABCDEF#$@%&") for _ in range(55))
            zadacha_label.config(text=f"ACCESSING APPLE MAINFRAME...\n{fake_code}\nBYPASSING MISHA FIREWALL...")
            if cnt % 4 == 0:
                play_melody([(random.randint(500, 1300), 40)])
            root.after(110, hack_step, cnt + 1)
        else:
            root.configure(bg="#f0f0f0")
            top_bar.configure(bg="#f0f0f0")
            top_frame.configure(bg="#f0f0f0")
            zadacha_label.configure(bg="#f0f0f0", fg="black", text=t("task"))
            status_label.configure(bg="#f0f0f0", fg="green", text="✅ SYSTEM HACKED! ANSWER INJECTED!")
            entry.config(state="normal")
            submit_btn.config(state="normal")
            entry.delete(0, tk.END)
            entry.insert(0, str(pravylna_vidpovid))
            play_melody([(523, 120), (659, 120), (784, 250)])
            is_special_anim = False
            afk_active = True

    hack_step(0)

def start_misha_boss():
    global is_special_anim, afk_active
    is_special_anim = True
    afk_active = False
    entry.config(state="disabled")
    submit_btn.config(state="disabled")
    status_label.config(text=t("misha_msg"), fg="darkred")

    m_canvas = tk.Canvas(root, width=800, height=540, bg="#fff3b0", highlightthickness=0)
    m_canvas.place(x=0, y=40)

    def grow_misha(size):
        global is_special_anim
        if size < 210:
            m_canvas.delete("all")
            m_canvas.create_text(400, 35, text=t("misha_msg"), font=("Arial", 12, "bold"), fill="darkred")
            m_canvas.create_oval(400 - size, 270 - size, 400 + size, 270 + size, fill="#ffb5a7", outline="black", width=3)
            m_canvas.create_oval(400 - size // 2 - 15, 240 - size // 4, 400 - size // 2 + 15, 240 - size // 4 + 25, fill="white", outline="black")
            m_canvas.create_oval(400 + size // 2 - 15, 240 - size // 4, 400 + size // 2 + 15, 240 - size // 4 + 25, fill="white", outline="black")
            m_canvas.create_oval(400 - size // 2 - 5, 240 - size // 4 + 5, 400 - size // 2 + 5, 240 - size // 4 + 15, fill="black")
            m_canvas.create_oval(400 + size // 2 - 5, 240 - size // 4 + 5, 400 + size // 2 + 5, 240 - size // 4 + 15, fill="black")
            m_canvas.create_arc(400 - size // 2, 270, 400 + size // 2, 270 + size // 2, start=0, extent=180, fill="red")
            m_canvas.create_text(400, 270 + size // 3, text="🍎 540 003 🍎", font=("Arial", 12, "bold"))
            if size % 25 == 0:
                play_melody([(150 + size, 45)])
            root.after(45, grow_misha, size + 5)
        else:
            m_canvas.delete("all")
            m_canvas.create_text(400, 260, text="💥 БУМ! МІША ЛОПНУВ ВІД ЯБЛУК! 💥", font=("Arial", 20, "bold"), fill="red")
            play_melody([(120, 350)])
            root.after(1600, lambda: (m_canvas.destroy(), globals().update(is_special_anim=False), reset_game()))

    grow_misha(25)

def start_apple_rain():
    global is_special_anim, afk_active
    is_special_anim = True
    afk_active = False
    entry.config(state="disabled")
    submit_btn.config(state="disabled")
    status_label.config(text=t("rain_msg"), fg="red")
    play_melody([(523, 100), (659, 100), (784, 100), (1046, 200)])

    r_canvas = tk.Canvas(root, width=800, height=540, bg="#caf0f8", highlightthickness=0)
    r_canvas.place(x=0, y=40)

    drops = [{"x": random.randint(20, 780), "y": random.randint(-500, 0), "vy": random.randint(7, 15)} for _ in range(65)]

    def anim_rain(step):
        global is_special_anim
        if step < 95:
            r_canvas.delete("all")
            r_canvas.create_text(400, 30, text=t("rain_msg"), font=("Arial", 14, "bold"), fill="darkred")
            for d in drops:
                d["y"] += d["vy"]
                if d["y"] > 550:
                    d["y"] = random.randint(-120, -10)
                    d["x"] = random.randint(20, 780)
                r_canvas.create_text(d["x"], d["y"], text="🍎", font=("Arial", 20))
            root.after(30, anim_rain, step + 1)
        else:
            r_canvas.destroy()
            is_special_anim = False
            reset_game()

    anim_rain(0)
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
        status_label.config(text="1 хв тиші: Прийшли 2 стікмена і грають у волейбол!" if lang == "uk" else "1 min AFK: 2 stickmen came to play volleyball!", fg="blue")
        canvas.create_line(360, 115, 360, 165, fill="black", width=3)
        canvas.create_line(355, 115, 365, 115, fill="red", width=3)
    elif stage == 2:
        status_label.config(text="2 хв: Прийшов цілий базар! Почалася жива історія!" if lang == "uk" else "2 min: An apple market arrived! Living history begins!", fg="darkgreen")
        bazar_coords = (110, 230, 360, 490, 610)
        for x in bazar_coords:
            canvas.create_rectangle(x - 28, 125, x + 28, 165, fill="#d4a373", outline="black")
            canvas.create_polygon(x - 34, 125, x + 34, 125, x + 24, 108, x - 24, 108, fill="#e63946", outline="black")
            canvas.create_text(x, 145, text="🍎 БАЗАР", font=("Arial", 8, "bold"))
        for _ in range(5):
            sim_objects.append({"x": random.randint(40, 680), "dx": random.choice([-3, 3]), "color": random.choice(["blue", "purple", "brown", "black"])})
    elif stage == 3:
        status_label.config(text="3 хв: На місці базару побудували ціле місто!" if lang == "uk" else "3 min: A whole city was built on the market place!", fg="navy")
        buildings = ((55, 75, "#adb5bd"), (135, 50, "#6c757d"), (215, 85, "#ced4da"), (500, 60, "#8d99ae"), (585, 45, "#495057"), (660, 80, "#adb5bd"))
        for bx, by, col in buildings:
            canvas.create_rectangle(bx - 28, by, bx + 28, 165, fill=col, outline="black")
            for wy in range(by + 10, 155, 18):
                canvas.create_rectangle(bx - 16, wy, bx - 6, wy + 8, fill="yellow", outline="")
                canvas.create_rectangle(bx + 6, wy, bx + 16, wy + 8, fill="yellow", outline="")
        for _ in range(12):
            sim_objects.append({"x": random.randint(40, 680), "dx": random.choice([-4, 4]), "color": random.choice(["navy", "darkgreen", "black"])})
    elif stage == 4:
        status_label.config(text="4 хв: У місті побудували ШКОЛУ №540003!" if lang == "uk" else "4 min: SCHOOL #540003 was built in the city!", fg="purple")
        canvas.create_rectangle(50, 75, 130, 165, fill="#adb5bd", outline="black")
        canvas.create_rectangle(590, 70, 670, 165, fill="#8d99ae", outline="black")
        canvas.create_rectangle(240, 55, 480, 165, fill="#ffb703", outline="black", width=2)
        canvas.create_polygon(230, 55, 490, 55, 360, 22, fill="#fb8500", outline="black")
        canvas.create_text(360, 82, text="ШКОЛА №540003", font=("Arial", 13, "bold"), fill="darkred")
        canvas.create_rectangle(342, 125, 378, 165, fill="#6f4e37", outline="black")
        for _ in range(12):
            sim_objects.append({"x": random.randint(40, 680), "dx": random.choice([-4, 4]), "color": random.choice(["blue", "orange", "green"])})
    elif stage == 5:
        status_label.config(text="5 хв: Прийшли інші чуваки і почали ВІЙНУ!" if lang == "uk" else "5 min: Other guys came and started a WAR!", fg="red")
        canvas.create_rectangle(240, 65, 480, 165, fill="#b5838d", outline="black")
        canvas.create_text(360, 85, text="ШКОЛА №540003", font=("Arial", 11, "bold"))
        for _ in range(8):
            sim_objects.append({"x": random.randint(40, 310), "dx": random.choice([2, 3, -2]), "color": "blue", "side": "L"})
            sim_objects.append({"x": random.randint(410, 680), "dx": random.choice([-2, -3, 2]), "color": "red", "side": "R"})
    elif stage == 6:
        status_label.config(text="6 хв: Війна скінчилась, усе зламано... Прийшли 2 чєла грати в волейбол!" if lang == "uk" else "6 min: War ended, all ruined... 2 guys came to play volleyball!", fg="darkred")
        ruin_coords = (90, 180, 540, 630)
        for rx in ruin_coords:
            canvas.create_polygon(rx - 25, 165, rx + 25, 165, rx + 10, 135, rx - 15, 145, fill="#6c757d", outline="black")
        canvas.create_line(360, 115, 360, 165, fill="black", width=3)

def animate_afk():
    global ball_x, ball_y, ball_vx, ball_vy, afk_active, afk_stage
    if afk_active and afk_stage > 0 and not is_broken and not is_special_anim:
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
    if afk_active and not is_exploding and not is_broken and not is_special_anim:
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
    if afk_stage == 6 and afk_active and not is_broken and not is_special_anim:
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
    zadacha_label.config(text=t("task"), fg="black", font=("Arial", 12))
    status_label.config(text=t("prompt"), fg="black")
    submit_btn.config(text=t("submit"))
    entry.config(state="normal")
    submit_btn.config(state="normal")
    entry.delete(0, tk.END)
    entry.focus()

def show_67_art(lines, idx=0, current=""):
    if idx < len(lines):
        current += lines[idx] + "\n"
        status_label.config(text=current)
        root.after(300, show_67_art, lines, idx + 1, current)
def open_msm_parody():
    global afk_active
    afk_active = False
    msm_win = tk.Toplevel(root)
    msm_win.title("MY SINGING APPLES: CODE EDITION")
    msm_win.geometry("760x540")
    msm_win.configure(bg="#162b16")

    choir_state = {"active": False}

    def on_close():
        choir_state["active"] = False
        msm_win.destroy()
        reset_game()

    msm_win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Label(msm_win, text=t("msm_title"), bg="#162b16", fg="#7CFC00", font=("Arial", 15, "bold")).pack(pady=10)
    tk.Label(msm_win, text=t("msm_sub"), bg="#162b16", fg="white", font=("Arial", 10)).pack()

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
        tk.Button(card, text=t("sing_btn"), bg=m["color"], fg="black", font=("Arial", 9, "bold"), command=lambda idx=i: sing(idx)).pack()

    def choir_loop():
        if choir_state["active"] and msm_win.winfo_exists():
            sing(random.randint(0, len(monsters_data) - 1))
            msm_win.after(750, choir_loop)

    def toggle_choir():
        choir_state["active"] = not choir_state["active"]
        if choir_state["active"]:
            choir_btn.config(text=t("choir_off"), bg="orange")
            choir_loop()
        else:
            choir_btn.config(text=t("choir_on"), bg="#7CFC00")

    controls = tk.Frame(msm_win, bg="#162b16")
    controls.pack(pady=10)
    choir_btn = tk.Button(controls, text=t("choir_on"), bg="#7CFC00", fg="black", font=("Arial", 11, "bold"), command=toggle_choir)
    choir_btn.pack(side="left", padx=10)
    tk.Button(controls, text=t("back_task"), bg="white", fg="black", font=("Arial", 11), command=on_close).pack(side="left", padx=10)

def start_nuke():
    global nuke_after_id, afk_active
    afk_active = False
    canvas.pack_forget()
    nuke_btn.pack_forget()
    entry.config(state="disabled")
    submit_btn.config(state="disabled")
    status_label.config(text="")
    zadacha_label.config(text=t("nuke1"), fg="red", font=("Arial", 14, "bold"))
    play_melody([(600, 150), (450, 150), (300, 250)])
    nuke_after_id = root.after(1300, nuke_step_2)

def nuke_step_2():
    global nuke_after_id
    zadacha_label.config(text=t("nuke2"))
    play_melody([(800, 200), (400, 200), (800, 200)])
    nuke_after_id = root.after(1500, nuke_step_3)

def nuke_step_3():
    global is_exploding, nuke_after_id
    is_exploding = True
    entry.config(state="normal")
    submit_btn.config(state="normal")
    entry.delete(0, tk.END)
    entry.focus()
    zadacha_label.config(text=t("nuke3"))
    status_label.config(text=t("nuke_boom"), fg="red")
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
    full_binary = " ".join(format(b, "08b") for b in t("task").encode("utf-8"))
    if frame < 12:
        chunk = full_binary[: 40 + frame * 35]
        zadacha_label.config(text=chunk, fg="green", font=("Courier New", 10, "bold"))
        status_label.config(text=t("nuke_bin"), fg="green")
        nuke_after_id = root.after(180, binary_anim, frame + 1)
    else:
        decode_anim(0, full_binary)
def decode_anim(step, full_binary):
    global nuke_after_id
    total_steps = 15
    cur_task = t("task")
    if step <= total_steps:
        cut = int(len(cur_task) * (step / total_steps))
        decoded_part = cur_task[:cut]
        rem_len = max(0, len(cur_task) - cut)
        binary_tail = full_binary[cut * 4 : cut * 4 + rem_len * 3]
        zadacha_label.config(text=decoded_part + binary_tail, fg="darkgreen", font=("Courier New", 11, "bold"))
        status_label.config(text=t("nuke_dec"), fg="darkgreen")
        nuke_after_id = root.after(180, decode_anim, step + 1, full_binary)
    else:
        status_label.config(text=t("nuke_reset"), fg="blue")
        nuke_after_id = root.after(1200, reset_game)

nuke_btn.config(command=start_nuke)

def check_answer(event=None):
    global step_1, is_exploding, nuke_after_id, afk_seconds
    if is_broken or is_special_anim:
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
            zadacha_label.config(text=t("glitch"), fg="purple", font=("Arial", 13, "bold"))
            status_label.config(text=t("msm_open"), fg="green")
            play_melody([(330, 100), (440, 100), (554, 100), (659, 250)])
            root.after(800, open_msm_parody)
        return

    q_list = t("q1")
    if step_1 > 0:
        if vidpovid == "1":
            if step_1 < len(q_list):
                status_label.config(text=q_list[step_1], fg="black")
                step_1 += 1
            elif step_1 == len(q_list):
                status_label.config(text=t("think"), fg="black")
                step_1 += 1
            elif step_1 == len(q_list) + 1:
                status_label.config(text=t("write_right"), fg="black")
                step_1 += 1
            else:
                status_label.config(text=t("roblox"), fg="red")
                webbrowser.open("https://roblox.com")
                step_1 = 0
        elif vidpovid == str(pravylna_vidpovid):
            status_label.config(text=t("finally_correct"), fg="green")
            play_melody([(523, 150), (659, 150), (784, 300)])
            step_1 = 0
        else:
            status_label.config(text=t("wrong"), fg="red")
            step_1 = 0
        return

    if vidpovid in ("незнаю", "не знаю", "idk", "gople", "google", "калькулятор", "calc"):
        open_gople()

    elif vidpovid in ("0", "-540003"):
        start_black_hole()

    elif vidpovid in ("взлом", "hack"):
        start_hacker_ending()

    elif vidpovid in ("міша", "misha"):
        start_misha_boss()

    elif vidpovid in ("спам", "spam", "дощ", "rain"):
        start_apple_rain()

    elif vidpovid == "67":
        malyunok_67 = [
            t("art67"),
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
        first_q = q_list.pop(0)
        q_list.insert(0, first_q)
        status_label.config(text=first_q, fg="black")
        step_1 = 1

    elif vidpovid == str(pravylna_vidpovid):
        status_label.config(text=t("correct"), fg="green")
        play_melody([(523, 150), (659, 150), (784, 300)])

    else:
        status_label.config(text=t("wrong"), fg="red")

submit_btn.config(command=check_answer)
entry.bind("<Return>", check_answer)
entry.bind("<Key>", reset_afk)
root.bind("<Configure>", on_window_configure)
entry.focus()

afk_timer()
animate_afk()

root.mainloop()
