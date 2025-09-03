from tkinter import *
from tkinter import messagebox
from random import randint,choice,shuffle
import pyperclip
import json

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def password_generator():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    word_list = [choice(letters) for char in range(randint(8, 10))]

    sym_list = [choice(symbols) for sym in range(randint(2, 4))]

    num_list = [choice(numbers) for num in range(randint(2, 4))]

    password_list = word_list + sym_list + num_list + num_list

    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, f"{password}")
    pyperclip.copy(password)
    # password_entry.delete(0, END)
# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    new_data = {
        website: {
            "email": email,
            'password': password,
        }
    }

    if password == "":
        messagebox.showerror("Error", "Please enter a password")
    if email == "":
        messagebox.showerror("Error", "Please enter a email")
    if website == "":
        messagebox.showerror("Error", "Please enter a website address")
    else:
        try:
            with open('Data.json', 'r') as file:
                data = json.load(file)

        except FileNotFoundError:
            with open('Data.json', 'w') as data_file:
                json.dump(new_data, data_file, indent=4)

            print("File not found")

        else:
            data.update(new_data)
            with open('Data.json', 'w') as file:
                json.dump(data, file, indent=4)

        finally:
            website_entry.delete(0, END)
            email_entry.delete(0, END)
            password_entry.delete(0, END)
            messagebox.showinfo("Success", "Password has been saved")


# ---------------------------- Find Password ------------------------------- #

def find_password():
    website = website_entry.get()
    if website == "":
        messagebox.showerror("Error", "Please enter a website to search")
        return

    try:
        with open('Data.json', 'r') as file:
            data = json.load(file)


    except FileNotFoundError:
        save()
        messagebox.showerror("Error", "No Data File Found")

    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(website, f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showerror("Error", f"No details for '{website}' exists")


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

# ---------- Logo ----------
canvas = Canvas(width=200, height=200)
img = PhotoImage(file='logo.png')
canvas.create_image(100, 100, image=img)
canvas.grid(row=0, column=1)

# ---------- Labels ----------
website_label = Label(text="Website:")
website_label.grid(row=1, column=0, sticky="e", padx=(0, 10), pady=5)

email_label = Label(text="Email/Username:")
email_label.grid(row=2, column=0, sticky="e", padx=(0, 10), pady=5)

password_label = Label(text="Password:")
password_label.grid(row=3, column=0, sticky="e", padx=(0, 10), pady=5)

# ---------- Entries ----------
website_entry = Entry(width=21)
website_entry.grid(row=1, column=1, pady=5, sticky="ew")
website_entry.focus()

email_entry = Entry(width=35)
# email_entry.insert(END, "@gmail.com")
email_entry.insert(0, "Mamad.f@gmail.com")
email_entry.grid(row=2, column=1, columnspan=2, pady=5, sticky="ew")

password_entry = Entry(width=21)
password_entry.grid(row=3, column=1, pady=5, sticky="ew")

# ---------- Buttons ----------
search_button = Button(text="Search",command=find_password,width= 13)
search_button.grid(row=1, column=2, columnspan=2, pady=5, sticky="ew")

generate_password_button = Button(text='Generate Password',command=password_generator)
generate_password_button.grid(row=3, column=2, pady=5, padx=(5, 0), sticky="w")

add_button = Button(text='Add', width=36,command=save)
add_button.grid(row=4, column=1, columnspan=2, pady=5, sticky="ew")

window.columnconfigure(1, weight=1)

window.mainloop()