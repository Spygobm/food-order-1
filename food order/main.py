import tkinter as tk

window = tk.Tk()

window.geometry("550x550")

window.title("Food order")
email_label = tk.Label(window,text = "email",font = ("Helvetica",15),fg = "white",bg = "gray")
email_label.place(x = 10,y = 10)
email_entry = tk.Entry(bg = "red")
email_entry.pack()

password_label = tk.Label(window,text = "password",font = ("Helvetica"),bg = "gray")
password_label.pack(pady = 10)
password_entry = tk.Entry(bg = "red")
password_entry.pack()

food_label = tk.Label(window,text = "What food would you like: BLT, Chicken, vegan burger or nothing to eat ?",font = ("Helvetica,20"),bg = "gray")
food_label.pack(pady = 10)
food_entry = tk.Entry(bg = "red")
food_entry.pack()

drink_label = tk.Label(window,text = "what would you like to drink: coca cola, still water, spring water or nothing",bg = "gray")
drink_label.pack(pady = 10)
drink_entry = tk.Entry(bg = "red")
drink_entry.pack()

desert_label = tk.Label(window,text = "what would you like for desert: chocolate cake, icecream, sticky tofee or nothing",bg = "grey")
desert_label.pack(pady = 10)
dessert_entry = tk.Entry(bg = "red")
dessert_entry.pack()

submit_button = tk.Button(window,text = "SUBMIT")
submit_button.pack(side = "bottom",pady = 10)

window.mainloop()