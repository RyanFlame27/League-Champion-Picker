import customtkinter as ctk
from helpers import all_champions
from data import load_pool, toggle_champion, is_selected
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

LEAGUE_GOLD = "#C89B3C"
LEAGUE_GOLD_HOVER = "#D4AF37"
LEAGUE_PANEL = "#1B2631"

app = ctk.CTk()
app.title("League Champion Picker")
app.after(0, lambda: app.wm_state("zoomed"))

pool = load_pool()
editing = False
last_roll = None

title = ctk.CTkLabel(
    app,
    text="⚔ League Champion Picker",
    font=("Segoe UI", 34, "bold"),
    text_color=LEAGUE_GOLD
)
title.pack(pady=20)

tabs = ctk.CTkTabview(app)
tabs.pack(fill="both", expand=True, padx=20, pady=20)

tabs.configure(
    segmented_button_selected_color=LEAGUE_GOLD,
    segmented_button_selected_hover_color=LEAGUE_GOLD_HOVER,
    segmented_button_unselected_color="#2A3542",
    segmented_button_fg_color=LEAGUE_PANEL,
    text_color="black"
)

roll_tab = tabs.add("🎲 Roll")
pool_tab = tabs.add("⚙ Manage Pool")


# ---------------- Roll Functions ---------------- #

def update_pool_size(role):
    pool_size_label.configure(text=f"Pool Size: {len(pool.get(role, []))}")


def champion_clicked(role, champion):
    toggle_champion(pool, role, champion)
    update_pool_size(role_var.get())


def roll_champion():
    global last_roll

    role = role_var.get()
    champions = pool.get(role, [])

    if not champions:
        result_label.configure(text="No champions selected!")
        return

    if len(champions) == 1:
        champion = champions[0]
    else:
        available = champions.copy()
        if last_roll in available:
            available.remove(last_roll)
        champion = random.choice(available)

    result_label.configure(text=champion)
    last_label.configure(text=f"Last Roll: {last_roll if last_roll else '-'}")
    last_roll = champion


# ---------------- Pool Functions ---------------- #

def toggle_editing():
    global editing

    editing = not editing

    state = "normal" if editing else "disabled"
    lock_button.configure(
        text="🔓 Lock Editing" if editing else "🔒 Unlock Editing"
    )

    for widget in checkbox_frame.winfo_children():
        if isinstance(widget, ctk.CTkCheckBox):
            widget.configure(state=state)


def load_champions(role):
    for widget in checkbox_frame.winfo_children():
        widget.destroy()

    search = search_var.get().lower().strip()

    for champion in all_champions():

        if search and search not in champion.lower():
            continue

        var = ctk.BooleanVar(
            value=is_selected(pool, role, champion)
        )

        checkbox = ctk.CTkCheckBox(
            checkbox_frame,
            text=champion,
            variable=var,
            command=lambda c=champion, r=role: champion_clicked(r, c)
        )

        checkbox.pack(anchor="w", padx=10, pady=2)

        checkbox.configure(
            state="normal" if editing else "disabled"
        )


# ---------------- Roll Tab ---------------- #

role_var = ctk.StringVar(value="Top")

role_label = ctk.CTkLabel(
    roll_tab,
    text="Role",
    font=("Segoe UI", 16)
)
role_label.pack(pady=(20, 5))

role_dropdown = ctk.CTkComboBox(
    roll_tab,
    values=["Top", "Jungle", "Mid", "ADC", "Support"],
    variable=role_var,
    command=update_pool_size,
    width=260,
    height=40,
    font=("Segoe UI",16),
    button_color=LEAGUE_GOLD,
    button_hover_color=LEAGUE_GOLD_HOVER
)
role_dropdown.pack()

pool_size_label = ctk.CTkLabel(
    roll_tab,
    text="Pool Size: 0",
    font=("Segoe UI", 14)
)
pool_size_label.pack(pady=15)

roll_button = ctk.CTkButton(
    roll_tab,
    text="🎲 Roll Champion",
    command=roll_champion,
    width=220,
    height=48,
    corner_radius=10,
    fg_color=LEAGUE_GOLD,
    hover_color=LEAGUE_GOLD_HOVER,
    text_color="black",
    font=("Segoe UI",16,"bold")
)
roll_button.pack(pady=10)

result_frame = ctk.CTkFrame(
    roll_tab,
    width=520,
    height=170,
    corner_radius=15,
    border_width=2,
    border_color=LEAGUE_GOLD
)
result_frame.pack(pady=35)
result_frame.pack_propagate(False)

result_label = ctk.CTkLabel(
    result_frame,
    text="Press Roll",
    font=("Segoe UI",36,"bold")
)
result_label.place(relx=0.5,rely=0.5,anchor="center")

last_label = ctk.CTkLabel(
    roll_tab,
    text="Last Roll: -",
    font=("Segoe UI", 14)
)
last_label.pack()


# ---------------- Pool Tab ---------------- #

pool_title = ctk.CTkLabel(
    pool_tab,
    text="Manage Champion Pool",
    font=("Segoe UI",28,"bold"),
    text_color=LEAGUE_GOLD
)
pool_title.pack(pady=(20, 10))

pool_role_var = ctk.StringVar(value="Top")

pool_role_dropdown = ctk.CTkComboBox(
    pool_tab,
    values=["Top", "Jungle", "Mid", "ADC", "Support"],
    variable=pool_role_var,
    command=load_champions,
    width=260,
    height=40,
    font=("Segoe UI",16),
    button_color=LEAGUE_GOLD,
    button_hover_color=LEAGUE_GOLD_HOVER
)
pool_role_dropdown.pack()

search_var = ctk.StringVar()
search_var.trace_add(
    "write",
    lambda *args: load_champions(pool_role_var.get())
)

search_entry = ctk.CTkEntry(
    pool_tab,
    placeholder_text="Search champion...",
    textvariable=search_var,
    width=350,
    height=40,
    font=("Segoe UI",15)
)
search_entry.pack(pady=15)

lock_button = ctk.CTkButton(
    pool_tab,
    text="🔒 Unlock Editing",
    command=toggle_editing,
    width=220,
    height=42,
    corner_radius=10,
    fg_color=LEAGUE_GOLD,
    hover_color=LEAGUE_GOLD_HOVER,
    text_color="black",
    font=("Segoe UI",15,"bold")
)
lock_button.pack(pady=10)

checkbox_frame = ctk.CTkScrollableFrame(
    pool_tab,
    width=700,
    height=600
)
checkbox_frame.pack(fill="both", expand=True, padx=20, pady=20)

load_champions(pool_role_var.get())
update_pool_size(role_var.get())

app.bind(
    "<space>",
    lambda event: roll_champion()
)

app.mainloop()
