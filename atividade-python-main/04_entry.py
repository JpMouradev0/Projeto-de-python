import customtkinter as ctk

def mostrar():
    print(entry.get())

app = ctk.CTk()

entry = ctk.CTkEntry(app)
entry.pack(pady=10)

botao = ctk.CTkButton(app, text="Mostrar", command=mostrar)
botao.pack(pady=10)

app.mainloop()
