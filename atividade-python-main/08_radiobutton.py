import customtkinter as ctk

app = ctk.CTk()

var = ctk.StringVar(value="A")

radio1 = ctk.CTkRadioButton(app, text="Opção A", variable=var, value="A")
radio2 = ctk.CTkRadioButton(app, text="Opção B", variable=var, value="B")

radio1.pack()
radio2.pack()

app.mainloop()
