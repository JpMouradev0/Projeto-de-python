import customtkinter as ctk

app = ctk.CTk()

for i in range(3):
    for j in range(3):
        botao = ctk.CTkButton(app, text=f"{i},{j}")
        botao.grid(row=i, column=j, padx=5, pady=5)

app.mainloop()
