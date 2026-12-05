import tkinter as tk
import random
import time

# ---------------------------------
# CONFIGURATION
# ---------------------------------

SCAN_SPEED = 750
TOTAL_ROUNDS = 10
ROUND_SECONDS = 20

WORDS = [
    "APPLE", "BRIDGE", "CANDLE", "GARDEN",
    "WINDOW", "PLANET", "RIVER", "BUTTON",
    "ORANGE", "CASTLE"
]

BG = "#111827"
PANEL = "#1f2937"
CENTRE = "#26384d"
TEXT = "#f9fafb"
MUTED = "#9ca3af"
GREEN = "#15803d"
BLUE = "#2563eb"
RED = "#b91c1c"


# ---------------------------------
# GAME
# ---------------------------------

class ReactionTrainer:

    def __init__(self, root):
        self.root = root
        root.title("Visual Response Trainer")
        root.geometry("900x650")
        root.minsize(700, 550)
        root.configure(bg=BG)

        self.round_active = False
        self.round_number = 1
        self.scan_index = 0

        self.scan_after = None
        self.timer_after = None
        self.next_after = None

        self.correct = 0
        self.wrong = 0
        self.missed_rounds = 0
        self.missed_opportunities = 0
        self.response_times = []

        self.target = ""
        self.items = []
        self.target_active_since = None
        self.deadline = 0

        self.build_interface()

        root.bind("<space>", self.select)
        root.bind("<Up>", self.speed_up)
        root.bind("<Down>", self.slow_down)

    def make_label(self, parent, text, size=14,
                   colour=TEXT, bold=False, bg=None):
        return tk.Label(
            parent,
            text=text,
            font=("Arial", size, "bold" if bold else "normal"),
            fg=colour,
            bg=bg or BG,
            wraplength=650,
            justify="center"
        )

    def build_interface(self):

        self.make_label(
            self.root, "VISUAL RESPONSE TRAINER",
            23, TEXT, True
        ).pack(pady=(20, 4))

        self.make_label(
            self.root, "FIXED-FOCUS WORD CHALLENGE",
            12, MUTED
        ).pack(pady=(0, 18))

        # Target

        target_panel = tk.Frame(
            self.root, bg=PANEL, padx=25, pady=15
        )
        target_panel.pack(fill="x", padx=35)

        self.make_label(
            target_panel, "FIND THIS WORD",
            12, MUTED, bg=PANEL
        ).pack()

        self.target_label = self.make_label(
            target_panel, "READY",
            34, TEXT, True, bg=PANEL
        )
        self.target_label.pack(pady=8)

        # Fixed-focus display

        self.make_label(
            self.root, "WATCH THE CENTRAL WORD",
            13, MUTED, True
        ).pack(pady=(24, 12))

        self.display_frame = tk.Frame(
            self.root, bg=BG
        )
        self.display_frame.pack(
            fill="both", expand=True, padx=45
        )

        self.previous_label = self.make_label(
            self.display_frame, "---",
            19, MUTED
        )
        self.previous_label.pack(
            fill="x", pady=(5, 12)
        )

        # This panel never moves or changes colour.
        self.current_panel = tk.Frame(
            self.display_frame,
            bg=CENTRE,
            padx=20,
            pady=28,
            highlightthickness=2,
            highlightbackground="#526780"
        )
        self.current_panel.pack(
            fill="both", expand=True, pady=5
        )

        self.make_label(
            self.current_panel, "CURRENT SELECTION",
            11, MUTED, True, bg=CENTRE
        ).pack(pady=(0, 12))

        self.current_label = self.make_label(
            self.current_panel, "---",
            30, TEXT, True, bg=CENTRE
        )
        self.current_label.pack(
            fill="both", expand=True
        )

        self.next_label = self.make_label(
            self.display_frame, "---",
            19, MUTED
        )
        self.next_label.pack(
            fill="x", pady=(12, 5)
        )

        # Status

        self.status_label = self.make_label(
            self.root, "Press START to begin",
            15, TEXT, True
        )
        self.status_label.pack(pady=12)

        # Statistics

        stats = tk.Frame(self.root, bg=BG)
        stats.pack(pady=5)

        self.round_label = self.make_label(
            stats, "Round: 0 / 10", 12
        )
        self.round_label.pack(side="left", padx=12)

        self.timer_label = self.make_label(
            stats, "Time: 20s", 12, TEXT
        )
        self.timer_label.pack(side="left", padx=12)

        self.score_label = self.make_label(
            stats, "Correct: 0", 12, GREEN
        )
        self.score_label.pack(side="left", padx=12)

        self.wrong_label = self.make_label(
            stats, "Mistakes: 0", 12, RED
        )
        self.wrong_label.pack(side="left", padx=12)

        self.response_label = self.make_label(
            self.root, "Average response: --",
            12, MUTED
        )
        self.response_label.pack(pady=5)

        # Controls

        controls = tk.Frame(self.root, bg=BG)
        controls.pack(pady=8)

        tk.Button(
            controls, text="START / RESTART",
            font=("Arial", 12, "bold"),
            bg=BLUE, fg="white",
            padx=15, pady=8,
            command=self.start_session
        ).pack(side="left", padx=8)

        tk.Button(
            controls, text="SLOWER",
            font=("Arial", 11),
            command=self.slow_down
        ).pack(side="left", padx=5)

        tk.Button(
            controls, text="FASTER",
            font=("Arial", 11),
            command=self.speed_up
        ).pack(side="left", padx=5)

        self.speed_label = self.make_label(
            self.root, "Word change speed: 750 ms",
            11, MUTED
        )
        self.speed_label.pack(pady=3)

        self.make_label(
            self.root,
            "SPACE = Select   |   UP = Faster   |   DOWN = Slower",
            10, MUTED
        ).pack(pady=3)

        self.make_label(
            self.root,
            "Select when the central word matches your target.",
            11, MUTED
        ).pack(pady=(2, 10))

    # ---------------------------------
    # SESSION
    # ---------------------------------

    def cancel_callback(self, callback):
        if callback is not None:
            self.root.after_cancel(callback)

    def start_session(self):

        self.cancel_callback(self.scan_after)
        self.cancel_callback(self.timer_after)
        self.cancel_callback(self.next_after)

        self.scan_after = None
        self.timer_after = None
        self.next_after = None

        self.correct = 0
        self.wrong = 0
        self.missed_rounds = 0
        self.missed_opportunities = 0
        self.response_times = []

        self.round_number = 1
        self.update_statistics()
        self.begin_round()

    def begin_round(self):

        self.round_active = True

        self.target = random.choice(WORDS)

        distractors = random.sample(
            [w for w in WORDS if w != self.target], 5
        )

        self.items = distractors + [self.target]
        random.shuffle(self.items)

        self.scan_index = 0
        self.target_active_since = None

        # Start timing immediately if the first word is the target.
        if self.items[self.scan_index] == self.target:
            self.target_active_since = time.perf_counter()

        self.deadline = time.perf_counter() + ROUND_SECONDS

        self.target_label.config(text=self.target)

        self.round_label.config(
            text=f"Round: {self.round_number} / {TOTAL_ROUNDS}"
        )

        self.status_label.config(
            text="Find the target and press SPACE!",
            fg=TEXT
        )

        self.show_current()

        self.scan_after = self.root.after(
            SCAN_SPEED, self.scan_tick
        )

        self.update_timer()

    # ---------------------------------
    # FIXED-FOCUS WORD DISPLAY
    # ---------------------------------

    def show_current(self):

        previous_index = (
            self.scan_index - 1
        ) % len(self.items)

        next_index = (
            self.scan_index + 1
        ) % len(self.items)

        self.previous_label.config(
            text=self.items[previous_index]
        )

        self.current_label.config(
            text=self.items[self.scan_index]
        )

        self.next_label.config(
            text=self.items[next_index]
        )

    def scan_tick(self):

        if not self.round_active:
            return

        # Count a target that passed without being selected.
        if self.target_active_since is not None:
            self.missed_opportunities += 1

        self.target_active_since = None

        self.scan_index = (
            self.scan_index + 1
        ) % len(self.items)

        self.show_current()

        if self.items[self.scan_index] == self.target:
            self.target_active_since = time.perf_counter()

        self.scan_after = self.root.after(
            SCAN_SPEED, self.scan_tick
        )

    # ---------------------------------
    # SELECTION
    # ---------------------------------

    def select(self, event=None):

        if not self.round_active:
            return "break"

        selected = self.items[self.scan_index]

        if selected == self.target:

            now = time.perf_counter()

            # Safety guard: prevents subtraction from None.
            start_time = (
                self.target_active_since
                if self.target_active_since is not None
                else now
            )

            elapsed = (now - start_time) * 1000

            self.response_times.append(elapsed)
            self.correct += 1

            self.status_label.config(
                text=f"CORRECT! {elapsed:.0f} ms",
                fg=GREEN
            )

            self.update_statistics()
            self.finish_round()

        else:

            self.wrong += 1

            self.status_label.config(
                text="Incorrect selection — keep watching!",
                fg=RED
            )

            self.update_statistics()

        return "break"

    # ---------------------------------
    # TIMING
    # ---------------------------------

    def update_timer(self):

        if not self.round_active:
            return

        remaining = max(
            0, self.deadline - time.perf_counter()
        )

        self.timer_label.config(
            text=f"Time: {remaining:.1f}s"
        )

        if remaining <= 0:
            self.missed_rounds += 1

            self.status_label.config(
                text="TIME UP — next challenge",
                fg=RED
            )

            self.update_statistics()
            self.finish_round()
            return

        self.timer_after = self.root.after(
            100, self.update_timer
        )

    def finish_round(self):

        self.round_active = False

        self.cancel_callback(self.scan_after)
        self.cancel_callback(self.timer_after)

        self.scan_after = None
        self.timer_after = None

        self.next_after = self.root.after(
            800, self.next_round
        )

    def next_round(self):

        self.next_after = None
        self.round_number += 1

        if self.round_number > TOTAL_ROUNDS:
            self.show_results()
        else:
            self.begin_round()

    # ---------------------------------
    # RESULTS
    # ---------------------------------

    def update_statistics(self):

        self.score_label.config(
            text=f"Correct: {self.correct}"
        )

        self.wrong_label.config(
            text=f"Mistakes: {self.wrong}"
        )

        if self.response_times:
            average = (
                sum(self.response_times)
                / len(self.response_times)
            )

            self.response_label.config(
                text=f"Average response: {average:.0f} ms"
            )

    def show_results(self):

        self.round_active = False

        average = (
            sum(self.response_times) / len(self.response_times)
            if self.response_times else 0
        )

        self.target_label.config(text="COMPLETE")

        self.status_label.config(
            text=f"SESSION FINISHED — {self.correct} / {TOTAL_ROUNDS} correct",
            fg=GREEN
        )

        self.timer_label.config(text="Time: Finished")

        self.response_label.config(
            text=f"Average response: {average:.0f} ms"
        )

        self.round_label.config(
            text=f"Missed rounds: {self.missed_rounds}"
        )

    # ---------------------------------
    # SPEED CONTROL
    # ---------------------------------

    def speed_up(self, event=None):

        global SCAN_SPEED

        SCAN_SPEED = max(250, SCAN_SPEED - 50)

        self.update_speed()

    def slow_down(self, event=None):

        global SCAN_SPEED

        SCAN_SPEED = min(1800, SCAN_SPEED + 50)

        self.update_speed()

    def update_speed(self):

        self.speed_label.config(
            text=f"Word change speed: {SCAN_SPEED} ms"
        )


# ---------------------------------
# START APPLICATION
# ---------------------------------

if __name__ == "__main__":

    root = tk.Tk()
    game = ReactionTrainer(root)
    root.mainloop()
