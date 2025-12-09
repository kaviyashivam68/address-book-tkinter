from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Modern Address Book")
root.geometry("550x470")
root.config(bg="#34495e")

contact_list = []   # Stores (name, phone, favorite)

# ----------- UI Styling ----------
button_color = "#2ecc71"
delete_color = "#e74c3c"
edit_color = "#f1c40f"
exit_color = "#e67e22"
entry_bg = "#ecf0f1"

# -------- Update Listbox --------
def update_listbox(search_text=""):
    listbox.delete(0, END)
    for name, phone, fav in contact_list:
        contact_display = f"{'⭐ ' if fav else ''}{name} - {phone}"
        if search_text.lower() in name.lower():
            listbox.insert(END, contact_display)

# -------- Add Contact --------
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()

    if name == "" or phone == "":
        messagebox.showwarning("Warning", "Enter name & phone!")
        return

    contact_list.append((name, phone, False))
    update_listbox()
    reset_entries()

# -------- Search Contact --------
def search_contact():
    search_text = search_entry.get()
    update_listbox(search_text)

# -------- View Contact --------
def view_contact():
    try:
        index = listbox.curselection()[0]
        name, phone, fav = contact_list[index]
        name_entry.delete(0, END)
        phone_entry.delete(0, END)
        name_entry.insert(END, name)
        phone_entry.insert(END, phone)
    except:
        messagebox.showinfo("Error", "No contact selected!")

# -------- Delete Contact --------
def delete_contact():
    try:
        index = listbox.curselection()[0]
        contact_list.pop(index)
        update_listbox()
        reset_entries()
    except:
        messagebox.showerror("Error", "Select a contact to delete")

# -------- Edit Contact --------
def edit_contact():
    try:
        index = listbox.curselection()[0]
        name = name_entry.get()
        phone = phone_entry.get()
        fav = contact_list[index][2]  # keep favorite flag
        if name == "" or phone == "":
            messagebox.showwarning("Warning", "Enter details!")
            return
        contact_list[index] = (name, phone, fav)
        update_listbox()
        reset_entries()
    except:
        messagebox.showerror("Error", "Select contact to edit!")

# -------- Mark Favorite ⭐ --------
def mark_favorite():
    try:
        index = listbox.curselection()[0]
        name, phone, fav = contact_list[index]
        contact_list[index] = (name, phone, not fav)
        update_listbox()
    except:
        messagebox.showerror("Error", "Select a contact first!")

# -------- Reset --------
def reset_entries():
    name_entry.delete(0, END)
    phone_entry.delete(0, END)
    search_entry.delete(0, END)
    update_listbox()

# -------- Exit --------
def exit_app():
    root.destroy()

# -------- UI Widgets --------
Label(root, text="NAME", font=("Arial", 12, "bold"), bg="#34495e", fg="white").place(x=30, y=20)
name_entry = Entry(root, width=30, bg=entry_bg)
name_entry.place(x=150, y=20)

Label(root, text="PHONE NO.", font=("Arial", 12, "bold"), bg="#34495e", fg="white").place(x=30, y=60)
phone_entry = Entry(root, width=30, bg=entry_bg)
phone_entry.place(x=150, y=60)

Label(root, text="SEARCH", font=("Arial", 12, "bold"), bg="#34495e", fg="white").place(x=30, y=100)
search_entry = Entry(root, width=30, bg=entry_bg)
search_entry.place(x=150, y=100)
Button(root, text="SEARCH", width=12, command=search_contact, bg="#9b59b6", fg="white").place(x=400, y=95)

# Buttons LEFT PANEL
Button(root, text="ADD", width=12, command=add_contact, bg=button_color).place(x=30, y=160)
Button(root, text="VIEW", width=12, command=view_contact, bg=button_color).place(x=30, y=200)
Button(root, text="EDIT", width=12, command=edit_contact, bg=edit_color).place(x=30, y=240)
Button(root, text="DELETE", width=12, command=delete_contact, bg=delete_color, fg="white").place(x=30, y=280)
Button(root, text="FAVORITE ⭐", width=12, command=mark_favorite, bg="#2980b9", fg="white").place(x=30, y=320)
Button(root, text="RESET", width=12, command=reset_entries, bg="#7f8c8d").place(x=30, y=360)
Button(root, text="EXIT", width=12, command=exit_app, bg=exit_color, fg="white").place(x=400, y=400)

# Listbox
scroll = Scrollbar(root)
scroll.place(x=510, y=160, height=230)

listbox = Listbox(root, width=45, height=12, yscrollcommand=scroll.set, bg="#ecf0f1", font=("Arial", 11))
listbox.place(x=180, y=160)
scroll.config(command=listbox.yview)

root.mainloop()