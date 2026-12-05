
import tkinter as tk
import random

# ===== CUSTOMIZATION =====
MINUTES = 1
SECONDS = 30

WINDOW_TITLE = "CHAOS TIMER"
BACKGROUND = "#202020"
TEXT_COLOR = "#00ff00"
WARNING_COLOR = "orange"

FONT_SIZE = 65
HOW_LONG_A_SECOND_IS = 1000
WARNING_AT = 30
# =========================

remaining = MINUTES * 60 + SECONDS
second_length = HOW_LONG_A_SECOND_IS

# ===== MAIN TIMER WINDOW =====
window = tk.Tk()
window.title(WINDOW_TITLE)
window.geometry("450x220")
window.configure(bg=BACKGROUND)
window.resizable(False, False)

timer_label = tk.Label(
    window,
    text="",
    font=("Arial", FONT_SIZE, "bold"),
    fg=TEXT_COLOR,
    bg=BACKGROUND
)
timer_label.pack(expand=True)

status_label = tk.Label(
    window,
    text="CHAOS MODE",
    font=("Arial", 12),
    fg="white",
    bg=BACKGROUND
)
status_label.pack(pady=10)

# ===== SECOND LENGTH WINDOW =====
second_window = tk.Toplevel(window)
second_window.title("SECOND LENGTH")
second_window.geometry("350x150")
second_window.configure(bg="#303030")
second_window.resizable(False, False)

second_label = tk.Label(
    second_window,
    text="",
    font=("Arial", 28, "bold"),
    fg="cyan",
    bg="#303030"
)
second_label.pack(expand=True)


def chance(percent):
    return random.random() < percent / 100


def move_window():
    window.update_idletasks()

    max_x = max(0, window.winfo_screenwidth() - window.winfo_width())
    max_y = max(0, window.winfo_screenheight() - window.winfo_height())

    x = random.randint(0, max_x)
    y = random.randint(0, max_y)

    window.geometry(f"+{x}+{y}")


def update_display():
    minutes, seconds = divmod(max(0, remaining), 60)

    timer_label.config(text=f"{minutes:02}:{seconds:02}")

    if remaining <= WARNING_AT:
        timer_label.config(fg=WARNING_COLOR)
    else:
        timer_label.config(fg=TEXT_COLOR)


def update_second_window():
    seconds = second_length / 1000
    second_label.config(text=f"1 second = {seconds:.2f}s")


def update_timer():
    global remaining, second_length

    events = []

    # 2% - Add 1 second
    if chance(2):
        remaining += 1
        events.append("+1 SECOND")

    # 1% - Swap minutes and seconds
    if chance(1):
        minutes, seconds = divmod(remaining, 60)
        remaining = seconds * 60 + minutes
        events.append("SWAPPED!")

    # 10% - Freeze for 5 x second duration
    if chance(10):
        freeze_time = 5 * second_length
        events.append("FROZEN!")
        status_label.config(text=" | ".join(events))
        update_display()
        update_second_window()
        window.after(freeze_time, update_timer)
        return

    # 2% - Double second length
    if chance(2):
        second_length *= 2
        events.append("SECONDS 2X LONGER!")

    # 2% - Half second length
    if chance(2):
        second_length = max(50, second_length // 2)
        events.append("SECONDS 2X FASTER!")

    # 2% - Add 1 minute
    if chance(2):
        remaining += 60
        events.append("+1 MINUTE")

    # 3% - Half the timer
    if chance(3):
        remaining //= 2
        events.append("TIMER HALVED!")

    # 5% - Move timer
    if chance(5):
        move_window()
        events.append("TELEPORTED!")

    # 1% - DOUBLE THE TIMER
    if chance(1):
        remaining *= 2
        events.append("TIMER DOUBLED!")

    # 5% - TIME REVERSAL
    if chance(5):
        remaining += 10
        events.append("TIME REVERSAL! +10 SECONDS")

    if events:
        status_label.config(text=" | ".join(events))
    else:
        status_label.config(text="Nothing happened...")

    update_second_window()

    if remaining > 0:
        remaining -= 1
        update_display()
        window.after(second_length, update_timer)
    else:
        remaining = 0
        update_display()
        timer_label.config(text="TIME'S UP!")
        status_label.config(text="CHAOS COMPLETE!")


# ===== START =====
update_display()
update_second_window()

window.after(second_length, update_timer)

window.mainloop()
