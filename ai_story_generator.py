import random
import tkinter as tk
from tkinter import ttk

# ------------------ DATA ------------------
SENTENCES = [
    "The wind howled through the broken windows, carrying whispers of the past",
    "A shadow crept along the wall, vanishing whenever eyes tried to follow",
    "The candle flickered violently as if something unseen had brushed past",
    "Every step echoed in the hallway, though the floorboards were soft with age",
    "An icy chill filled the air, sinking deep into the bones",
    "The old portrait seemed to watch with eyes that followed every movement",
    "From the attic came a faint dragging sound, slow and deliberate",
    "The silence was broken by a faint knock that came from inside the walls",
    "The air grew heavy, making it hard to breathe as the night deepened",
    "Somewhere in the darkness, a faint laugh echoed, hollow and chilling",
    "Doors slammed shut without warning, trapping the house in an uneasy stillness",
    "The mirror in the corner reflected a figure that wasn’t really there",
    "Long claw marks stretched across the wooden floor as if from another time",
    "The staircase groaned under invisible weight with each passing second",
    "A soft whisper called the name of someone who was long gone"
]

TITLES = [
    "The Whispering Shadows",
    "Echoes of the Forgotten",
    "The Cursed Portrait",
    "Footsteps in the Attic",
    "The Haunting Silence",
    "Shadows of the Old Mansion",
    "The Night of Hollow Laughter",
    "The Watchers in the Dark"
]

# ------------------ LOGIC ------------------
def generate_story(prompt):
    title = random.choice(TITLES)
    chosen = random.sample(SENTENCES, k=10)  # 10 unique sentences
    # Combine all sentences into one paragraph
    story = f"{prompt}. " + ". ".join(chosen) + "."
    return title, story

def display_story(title, story):
    text_box.delete(1.0, tk.END)
    text_box.insert(tk.END, f'\n"{title}"\n\n', "title_center")  # centered title
    text_box.insert(tk.END, story, "story")  # full paragraph

def show_result():
    idea = entry.get().strip()
    if not idea:
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END, "⚠ Please enter a starting line!\n", "warning")
        return

    title, story = generate_story(idea)
    display_story(title, story)

# ------------------ GUI ------------------
root = tk.Tk()
root.title("👻 Ghost Writer Dashboard 👻")
root.geometry("750x800")
root.configure(bg="#1a0d0d")  # dark haunted background

# Header frame
header_frame = tk.Frame(root, bg="#cc0000")  # blood red
header_frame.pack(fill="x")
header_label = tk.Label(header_frame, text="🌙 AI Ghost Writer 🌙",
                        font=("Papyrus", 22, "bold"),
                        fg="#ffcc00", bg="#cc0000", pady=15)
header_label.pack()

# Input frame
input_frame = tk.Frame(root, bg="#262626", pady=10)  # charcoal grey
input_frame.pack(fill="x", padx=10, pady=10)

tk.Label(input_frame, text="Enter one-line idea:",
         font=("Arial", 12, "bold"), fg="#ff7518", bg="#262626").pack(pady=5)

entry = ttk.Entry(input_frame, width=70)
entry.pack(pady=5)

# ---- Improved Spooky Button ----
style = ttk.Style()
style.theme_use("clam")  # better styling

style.configure("Spooky.TButton",
                font=("Papyrus", 14, "bold"),
                padding=10,
                foreground="white",
                background="#ff7518")  # pumpkin orange

style.map("Spooky.TButton",
          background=[("active", "#cc0000")],   # blood red on hover
          foreground=[("active", "#ffffff")])

btn = ttk.Button(input_frame, text="🔮 Summon the Story 🔮",
                 command=show_result, style="Spooky.TButton")
btn.pack(pady=15)

# Story frame
story_frame = tk.Frame(root, bg="#0d0d0d", padx=10, pady=10)  # near black
story_frame.pack(fill="both", expand=True, padx=15, pady=10)

tk.Label(story_frame, text="📖 Your Ghost Story 📖",
         font=("Arial", 14, "bold"), fg="#00e6e6", bg="#0d0d0d").pack()

text_box = tk.Text(story_frame, wrap="word", width=85, height=25,
                   bg="#1a1a1a", fg="white",
                   insertbackground="white", font=("Georgia", 12))
text_box.pack(pady=10)

# Styling text tags
text_box.tag_configure("title_center",
                       foreground="#ffcc00",
                       font=("Georgia", 18, "bold", "italic"),
                       justify="center",
                       spacing1=10, spacing3=10)
text_box.tag_configure("story",
                       foreground="#dcdcdc",
                       font=("Georgia", 12),
                       justify="left")
text_box.tag_configure("warning",
                       foreground="red",
                       font=("Georgia", 12, "bold"))

# Footer frame
footer_frame = tk.Frame(root, bg="#cc0000")
footer_frame.pack(fill="x", side="bottom")
footer_label = tk.Label(footer_frame, text="💀 Dare to Read More? 💀",
                        font=("Papyrus", 12, "bold"),
                        fg="#ff7518", bg="#cc0000", pady=8)
footer_label.pack()

root.mainloop()