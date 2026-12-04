import tkinter as tk
import string

# -----------------------
# CONFIGURATION
# -----------------------

SCAN_INTERVAL_MS = 150

WORDS = [
    "the quick brown fox",
    "jumps over the lazy dog",
    "hello world",
    "this is a test",
    "python programming is fun",
    "scanning keyboard prototype",
    "open source electronics",
    "predictive text selection",
    "artificial intelligence",
    "one handed typing"
]

LETTERS = list(string.ascii_lowercase) + [" "]

FUNCTION_KEYS = [
    "F1","F2","F3","F4","F5","F6","F7","F8","F9","F10","F11","F12",
    "Enter","Backspace","Tab","Esc"
]

MODIFIERS = ["Shift", "Ctrl", "Alt"]

# -----------------------
# STATE
# -----------------------

scan_index = 0
output_text = ""
mode = "word"      # "word", "letter", "function"
pulse_state = True
active_modifiers = []
paused = False

# -----------------------
# UI SETUP
# -----------------------

root = tk.Tk()
root.title("Scanning Keyboard Prototype")
root.geometry("650x600")

status_label = tk.Label(root, text=f"MODE: {mode.upper()} SCAN", font=("Arial", 12))
status_label.pack(pady=5)

modifier_label = tk.Label(root, text=f"Modifiers: {', '.join(active_modifiers) or 'None'}", font=("Arial", 12), fg="green")
modifier_label.pack(pady=5)

display_frame = tk.Frame(root)
display_frame.pack(pady=40)

prev_label = tk.Label(display_frame, text="", font=("Arial", 16), fg="gray")
prev_label.pack()

current_label = tk.Label(display_frame, text="", font=("Arial", 28, "bold"), fg="black", bg="yellow")
current_label.pack(pady=15)

next_label = tk.Label(display_frame, text="", font=("Arial", 32), fg="blue")
next_label.pack()

output_label = tk.Label(root, text="", font=("Arial", 14), wraplength=600, justify="left")
output_label.pack(pady=20)

speed_label = tk.Label(root, text=f"Scan speed: {SCAN_INTERVAL_MS} ms")
speed_label.pack()

# -----------------------
# SCANNING LOGIC
# -----------------------

def get_current_set():
    if mode == "word":
        return WORDS
    elif mode == "letter":
        if "Shift" in active_modifiers:
            return [l.upper() for l in LETTERS]
        return LETTERS
    elif mode == "function":
        return FUNCTION_KEYS + MODIFIERS

def update_scan():
    global scan_index, pulse_state
    if not paused:
        current_set = get_current_set()

        prev_item = current_set[scan_index - 1] if scan_index > 0 else current_set[-1]
        current_item = current_set[scan_index]
        next_item = current_set[(scan_index + 1) % len(current_set)]

        prev_label.config(text=prev_item)
        current_label.config(text=current_item)
        next_label.config(text=next_item)

        # Pulse effect
        if pulse_state:
            next_label.config(font=("Arial", 34))
        else:
            next_label.config(font=("Arial", 32))
        pulse_state = not pulse_state

        scan_index = (scan_index + 1) % len(current_set)

    root.after(SCAN_INTERVAL_MS, update_scan)

# -----------------------
# INPUT HANDLERS
# -----------------------

def select_item(event=None):
    global output_text
    current_set = get_current_set()
    selected = current_set[scan_index - 1]

    if mode == "word":
        output_text += selected + " "
    elif mode == "letter":
        output_text += selected
    elif mode == "function":
        if selected in MODIFIERS:
            if selected in active_modifiers:
                active_modifiers.remove(selected)
            else:
                active_modifiers.append(selected)
            modifier_label.config(text=f"Modifiers: {', '.join(active_modifiers) or 'None'}")
            return
        output_text += f"[{selected}] "

    output_label.config(text=output_text)

def speed_up(event=None):
    global SCAN_INTERVAL_MS
    SCAN_INTERVAL_MS = max(50, SCAN_INTERVAL_MS - 20)
    speed_label.config(text=f"Scan speed: {SCAN_INTERVAL_MS} ms")

def slow_down(event=None):
    global SCAN_INTERVAL_MS
    SCAN_INTERVAL_MS += 20
    speed_label.config(text=f"Scan speed: {SCAN_INTERVAL_MS} ms")

def toggle_mode(event=None):
    global mode, scan_index
    if mode == "word":
        mode = "letter"
    elif mode == "letter":
        mode = "function"
    else:
        mode = "word"
    scan_index = 0
    status_label.config(text=f"MODE: {mode.upper()} SCAN")

def toggle_pause(event=None):
    global paused
    paused = not paused
    status = "PAUSED" if paused else f"MODE: {mode.upper()} SCAN"
    status_label.config(text=status)

# -----------------------
# KEY BINDINGS
# -----------------------

root.bind("<space>", select_item)
root.bind("<Up>", speed_up)
root.bind("<Down>", slow_down)
root.bind("<m>", toggle_mode)  # cycle modes
root.bind("<p>", toggle_pause)  # pause/resume scanning

# -----------------------
# START
# -----------------------

update_scan()
root.mainloop()
