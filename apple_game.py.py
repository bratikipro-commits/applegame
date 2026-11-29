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
root.geometry("760x480")

step_1 = 0
is_exploding = False
nuke_after_id = None

top_frame = tk.Frame(root, height=45)
top_frame.pack(pady=10)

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
    wraplength=700,
    font=("Arial", 12),
    justify="center"
)
zadacha_label.pack(pady=10)

status_label = tk.Label(
    root,
    text="Впишіть вашу відповідь:",
    font=("Courier New", 12, "bold"),
    justify="center"
)
status_label.pack(pady=15)

entry = tk.Entry(root, font=("Arial", 14), width=30, justify="center")
entry.pack(pady=5)

submit_btn = tk.Button(root, text="Відповісти", font=("Arial", 12))
submit_btn.pack(pady=10)

def play_melody(notes):
    def worker():
        if winsound:
            for freq, dur in notes:
                winsound.Beep(freq, dur)
        else:
            root.bell()
    threading.Thread(target=worker, daemon=True).start()

def reset_game():
    global step_1, is_exploding, nuke_after_id
    if nuke_after_id:
        root.after_cancel(nuke_after_id)
        nuke_after_id = None
    step_1 = 0
    is_exploding = False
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
    msm_win = tk.Toplevel(root)
    msm_win.title("MY SINGING MONSTERS: APPLE & CODE EDITION")
    msm_win.geometry("760x540")
    msm_win.configure(bg="#162b16")

    choir_active = [False]

    def on_close():
        choir_active[0] = False
        msm_win.destroy()
        reset_game()

    msm_win.protocol("WM_DELETE_WINDOW", on_close)

    tk.Label(
        msm_win,
        text="🎶 MY SINGING MONSTERS: ОСТРІВ ЯБЛУК І КОДУ 🎶",
        bg="#162b16",
        fg="#7CFC00",
        font=("Arial", 15, "bold")
    ).pack(pady=10)

    tk.Label(
        msm_win,
        text="Натискай на монстрів, щоб вони співали зі звуком, або увімкни хор!",
        bg="#162b16",
        fg="white",
        font=("Arial", 10)
    ).pack()

    lyrics_label = tk.Label(
        msm_win,
        text="♪ ... ♪",
        bg="#0d1a0d",
        fg="#00FF66",
        font=("Courier New", 14, "bold"),
        width=48,
        height=2
    )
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

        art_lbl = tk.Label(card, text=m["art"], bg="#223d22", fg=m["color"], font=("Courier New", 11, "bold"))
        art_lbl.pack()

        name_lbl = tk.Label(card, text=m["name"], bg="#223d22", fg="white", font=("Arial", 10, "bold"))
        name_lbl.pack(pady=4)

        btn = tk.Button(card, text="Співати 🎵", bg=m["color"], fg="black", font=("Arial", 9, "bold"), command=lambda idx=i: sing(idx))
        btn.pack()

    def choir_loop():
        if choir_active[0] and msm_win.winfo_exists():
            sing(random.randint(0, len(monsters_data) - 1))
            msm_win.after(750, choir_loop)

    def toggle_choir():
        choir_active[0] = not choir_active[0]
        if choir_active[0]:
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
    global nuke_after_id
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
    global step_1, is_exploding, nuke_after_id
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
        status_label.config(text=zapytannya_1[0], fg="black")
        step_1 = 1

    elif vidpovid == str(pravylna_vidpovid):
        status_label.config(text="Правильно! Молодець!", fg="green")
        play_melody([(523, 150), (659, 150), (784, 300)])

    else:
        status_label.config(text=f"Неправильно. Правильна відповідь: {pravylna_vidpovid}", fg="red")

submit_btn.config(command=check_answer)
entry.bind("<Return>", check_answer)
entry.focus()

root.mainloop()
