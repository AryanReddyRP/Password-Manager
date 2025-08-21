import json
import string
from tkinter import *
from tkinter import messagebox
import random
# import pyperclip

#-------------------------------------- Search Password -------------------------------#
def search_function():
    website = website_entry.get()
    try:
        with open('data.json', 'r') as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Oops...!", message="No data file found")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Oops...!", message=f"There is no website with name {website} saved.")

# -------------------------------------- Generate Password -------------------------------#
def generate_password():
    lower_case = [letter for letter in string.ascii_lowercase]
    symbols = ['!', '@', '#', '$', '%', '&', '*']
    numbers = ['0','1', '2', '3', '4', '5', '6' , '7' , '8', '9']

    nr_letters = random.randint(8,10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    gen_password = []

    for i in range(nr_letters):
        gen_password.append(random.choice(lower_case))

    for i in range(nr_symbols):
        gen_password.append(random.choice(symbols))

    for i in range(nr_numbers):
        gen_password.append(random.choice(numbers))

    random.shuffle(gen_password)

    new_password = "".join(gen_password)
    # for char in gen_password:
    #     new_password += char

    password_entry.insert(0, new_password)
    #pyperclip.copy(new_password)

#-------------------------------------- Save Password -----------------------------------#

def add_password():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {website: {
        'email' : email,
        'password' : password,
    }}

    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops..!", message="Please do not leave any field empty")

    #output is boolean value
    else:
        is_ok = messagebox.askokcancel(title=website_entry.get(), message=f"These are the details entered: \n"
                                                              f"Email: {email}\n"
                                                              f"Password: {password}\n"
                                                              f" Is it ok to save?")
        # if is_ok:
        #     with open("password_manager.txt", "a") as file:
        #         file.write(f"{website} | {email} | {password} \n")
        if is_ok:
            try:
                with open("data.json", "r") as data_file:
                    data = json.load(data_file)
            except FileNotFoundError:
                with open("data.json", "w") as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:
                data.update(new_data)
                with open("data.json", 'w') as data_file:
                    json.dump(data, data_file, indent=4)
            finally:
                website_entry.delete(0, END)
                password_entry.delete(0, END)
                website_entry.focus()
# ----------------------------------------UI SETUP --------------------------------------------- #
window1 = Tk()
window1.title("Password manager")
window1.config(padx=50, pady=50)

canvas = Canvas(height=200, width=200)
photo_image = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=photo_image)
canvas.grid(row=0, column=1)

website_label = Label(text="Website:")
website_label.config(padx=10, pady=10)
website_label.grid(row=1, column=0)
email_label = Label(text="Email/Username:")
email_label.config(padx=10, pady=10)
email_label.grid(row=2, column=0)
password_label = Label(text="Password:")
password_label.config(padx=10, pady=10)
password_label.grid(row=3, column=0)

website_entry = Entry(width=21)
website_entry.grid(row=1, column=1)
website_entry.focus()
email_entry = Entry(width=35)
email_entry.insert(0, "aryapasupulate@gmail.com")
email_entry.grid(row=2, column=1, columnspan=2)
password_entry = Entry(width=21)
password_entry.grid(row=3, column=1)

search_button = Button(text="Search", width=13, command=search_function)
search_button.grid(row=1, column=2)
generate_password_button = Button(text="Generate Password", command=generate_password)
generate_password_button.grid(row=3,column=2)
add_button = Button(text="Add Password", width=26)
add_button.config(padx=10, pady=10,width=30, command=add_password)
add_button.grid(row=4,column=1,columnspan=2)


window1.mainloop()