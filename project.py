import tkinter as tk
from tkinter import messagebox
import csv
import os

# Function to save contact data with headers
def save_contact():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    address = address_entry.get("1.0", tk.END).strip()

    if not (name and email and phone and address):
        messagebox.showerror("Input Error", "All fields are required.")
        return

    file_exists = os.path.isfile('contacts.csv')

    with open('contacts.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            # Write headers only if the file is new
            writer.writerow(['Name', 'Email', 'Phone', 'Address'])
        writer.writerow([name, email, phone, address])

    messagebox.showinfo("Success", "Contact saved successfully!")
    clear_fields()

# Function to clear input fields
def clear_fields():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    address_entry.delete("1.0", tk.END)

# Main window
root = tk.Tk()
root.title("Contact Form")
root.geometry("400x400")
root.resizable(False, False)

# Labels and Entry widgets
tk.Label(root, text="Contact Form", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root, width=50)
name_entry.pack()

tk.Label(root, text="Email").pack()
email_entry = tk.Entry(root, width=50)
email_entry.pack()

tk.Label(root, text="Phone").pack()
phone_entry = tk.Entry(root, width=50)
phone_entry.pack()

tk.Label(root, text="Address").pack()
address_entry = tk.Text(root, width=37, height=5)
address_entry.pack()

# Buttons
tk.Button(root, text="Save Contact", command=save_contact, bg="green", fg="white").pack(pady=10)
tk.Button(root, text="Clear", command=clear_fields, bg="red", fg="white").pack()

# Run the app
root.mainloop()