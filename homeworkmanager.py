import tkinter as tk
from tkcalendar import DateEntry
import os

# ─────────────────────────────────────────
#  DATA STORAGE
#  All homework is saved to this text file.
#  It sits in the same folder as the program.
# ─────────────────────────────────────────

DATA_FILE = "homework_data.txt"


# ─────────────────────────────────────────
#  FILE FUNCTIONS
#  These handle reading and writing to the
#  txt file so data is never lost.
# ─────────────────────────────────────────

def load_from_file():
    """Reads homework_data.txt and returns a list
    of dictionaries. If the file doesn't exist yet,
    it returns an empty list."""
    homework = []
    if not os.path.exists(DATA_FILE):
        return homework
    with open(DATA_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if line:
                # Each line is stored as: name|subject|due
                parts = line.split("|")
                if len(parts) == 3:
                    homework.append({
                        "name":    parts[0],
                        "subject": parts[1],
                        "due":     parts[2]
                    })
    return homework


def save_to_file(homework):
    """Writes the entire homework list to
    homework_data.txt, one item per line."""
    with open(DATA_FILE, "w") as f:
        for hw in homework:
            # Format: name|subject|due
            line = f"{hw['name']}|{hw['subject']}|{hw['due']}\n"
            f.write(line)


# ─────────────────────────────────────────
#  LOAD DATA ON STARTUP
#  We load existing homework right away so
#  students see their data when they open
#  the app.
# ─────────────────────────────────────────

homework_list = load_from_file()


# ─────────────────────────────────────────
#  FUNCTIONS
# ─────────────────────────────────────────

def save_homework():
    """Reads the input fields, validates them,
    saves to the list AND the txt file, then
    clears the form."""

    name    = homework_entry.get().strip()
    subject = subject_entry.get().strip()
    due     = duedate_entry.get().strip()

    # Validation: no empty fields allowed
    if not name or not subject or not due:
        status_label.config(
            text="Please fill in all fields!",
            fg="red"
        )
        return

    # Add to our in-memory list
    homework_list.append({
        "name":    name,
        "subject": subject,
        "due":     due
    })

    # Save the updated list to the txt file
    save_to_file(homework_list)

    # Clear the input fields
    homework_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)
    duedate_entry.delete(0, tk.END)

    # Show confirmation
    status_label.config(
        text=f"'{name}' saved successfully!",
        fg="green"
    )


def view_homework():
    """Clears the listbox and fills it with all
    homework from the in-memory list."""

    listbox.delete(0, tk.END)

    if not homework_list:
        listbox.insert(tk.END, "No homework added yet.")
        return

    # Header row
    listbox.insert(tk.END, f"{'HOMEWORK':<25} {'SUBJECT':<15} {'DUE DATE'}")
    listbox.insert(tk.END, "-" * 55)

    for hw in homework_list:
        row = f"{hw['name']:<25} {hw['subject']:<15} {hw['due']}"
        listbox.insert(tk.END, row)

    status_label.config(
        text=f"{len(homework_list)} homework item(s) found.",
        fg="blue"
    )


def delete_selected():
    """Deletes the homework the student has
    clicked on in the listbox, then updates
    the txt file."""

    selected = listbox.curselection()

    # curselection() returns the row index clicked.
    # We subtract 2 to skip the header and divider rows.
    if not selected:
        status_label.config(
            text="Click on a homework item to delete it.",
            fg="orange"
        )
        return

    index = selected[0] - 2  # offset for header + divider

    if index < 0 or index >= len(homework_list):
        status_label.config(
            text="Please select a homework item, not the header.",
            fg="orange"
        )
        return

    removed = homework_list.pop(index)

    # Save the updated list to file
    save_to_file(homework_list)

    # Refresh the view
    view_homework()

    status_label.config(
        text=f"'{removed['name']}' deleted.",
        fg="red"
    )


def clear_view():
    """Clears the listbox display only.
    Data in the list and file is NOT affected."""
    listbox.delete(0, tk.END)
    status_label.config(text="", fg="black")


# ─────────────────────────────────────────
#  WINDOW SETUP
# ─────────────────────────────────────────

window = tk.Tk()
window.title("Homework Manager")
window.geometry("520x620")
window.resizable(False, False)
window.config(bg="#f0f4f8")


# ─────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────

header = tk.Label(
    window,
    text="Homework Manager",
    font=("Arial", 20, "bold"),
    bg="#4a90d9",
    fg="white",
    pady=12
)
header.pack(fill="x")


# ─────────────────────────────────────────
#  INPUT SECTION
# ─────────────────────────────────────────

input_frame = tk.LabelFrame(
    window,
    text="Add New Homework",
    font=("Arial", 11, "bold"),
    bg="#f0f4f8",
    padx=15,
    pady=10
)
input_frame.pack(padx=20, pady=15, fill="x")

# Homework Name
tk.Label(
    input_frame,
    text="Homework Name:",
    font=("Arial", 10),
    bg="#f0f4f8"
).grid(row=0, column=0, sticky="w", pady=5)

homework_entry = tk.Entry(input_frame, width=35, font=("Arial", 10))
homework_entry.grid(row=0, column=1, padx=10, pady=5)

# Subject
tk.Label(
    input_frame,
    text="Subject:",
    font=("Arial", 10),
    bg="#f0f4f8"
).grid(row=1, column=0, sticky="w", pady=5)

subject_entry = tk.Entry(input_frame, width=35, font=("Arial", 10))
subject_entry.grid(row=1, column=1, padx=10, pady=5)

# Due Date
tk.Label(
    input_frame,
    text="Due Date:",
    font=("Arial", 10),
    bg="#f0f4f8"
).grid(row=2, column=0, sticky="w", pady=5)

duedate_entry = DateEntry(
    input_frame,
    width=33,
    font=("Arial", 10),
    date_pattern="yyyy-mm-dd",
    background="#4a90d9",
    foreground="white",
    borderwidth=2
)
duedate_entry.grid(row=2, column=1, padx=10, pady=5)

# Save Button
save_btn = tk.Button(
    input_frame,
    text="Save Homework",
    font=("Arial", 10, "bold"),
    bg="#4a90d9",
    fg="white",
    activebackground="#357abd",
    activeforeground="white",
    padx=10,
    pady=5,
    cursor="hand2",
    command=save_homework
)
save_btn.grid(row=3, column=1, sticky="e", pady=10)


# ─────────────────────────────────────────
#  STATUS MESSAGE
# ─────────────────────────────────────────

status_label = tk.Label(
    window,
    text="",
    font=("Arial", 10, "italic"),
    bg="#f0f4f8"
)
status_label.pack()


# ─────────────────────────────────────────
#  VIEW SECTION
# ─────────────────────────────────────────

view_frame = tk.LabelFrame(
    window,
    text="My Homework",
    font=("Arial", 11, "bold"),
    bg="#f0f4f8",
    padx=15,
    pady=10
)
view_frame.pack(padx=20, pady=10, fill="both", expand=True)

# Buttons row
btn_row = tk.Frame(view_frame, bg="#f0f4f8")
btn_row.pack(fill="x", pady=(0, 8))

view_btn = tk.Button(
    btn_row,
    text="View All Homework",
    font=("Arial", 10, "bold"),
    bg="#5cb85c",
    fg="white",
    activebackground="#449d44",
    activeforeground="white",
    padx=10, pady=4,
    cursor="hand2",
    command=view_homework
)
view_btn.pack(side="left", padx=(0, 8))

delete_btn = tk.Button(
    btn_row,
    text="Delete Selected",
    font=("Arial", 10),
    bg="#f0ad4e",
    fg="white",
    activebackground="#ec971f",
    activeforeground="white",
    padx=10, pady=4,
    cursor="hand2",
    command=delete_selected
)
delete_btn.pack(side="left", padx=(0, 8))

clear_btn = tk.Button(
    btn_row,
    text="Clear View",
    font=("Arial", 10),
    bg="#d9534f",
    fg="white",
    activebackground="#c9302c",
    activeforeground="white",
    padx=10, pady=4,
    cursor="hand2",
    command=clear_view
)
clear_btn.pack(side="left")

# Listbox with scrollbar
list_frame = tk.Frame(view_frame, bg="#f0f4f8")
list_frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side="right", fill="y")

listbox = tk.Listbox(
    list_frame,
    width=60,
    height=8,
    font=("Courier", 10),
    yscrollcommand=scrollbar.set,
    selectbackground="#4a90d9",
    activestyle="none"
)
listbox.pack(side="left", fill="both", expand=True)
scrollbar.config(command=listbox.yview)


# ─────────────────────────────────────────
#  FOOTER
#  Shows where the data file is being saved.
# ─────────────────────────────────────────

footer = tk.Label(
    window,
    text=f"Data saved to: {os.path.abspath(DATA_FILE)}",
    font=("Arial", 8),
    bg="#d0dce8",
    fg="#555555",
    pady=5
)
footer.pack(fill="x", side="bottom")


# ─────────────────────────────────────────
#  AUTO-LOAD: show homework on startup
# ─────────────────────────────────────────

if homework_list:
    view_homework()
    status_label.config(
        text=f"Loaded {len(homework_list)} item(s) from saved data.",
        fg="blue"
    )


# ─────────────────────────────────────────
#  START THE APP
# ─────────────────────────────────────────

window.mainloop()