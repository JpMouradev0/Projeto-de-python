import customtkinter as ctk

def saudar():
    nome = entrada.get()
    label.configure(text=f"Olá, {nome}!")

app = ctk.CTk()

entrada = ctk.CTkEntry(app, placeholder_text="Digite seu nome")
entrada.pack(pady=10)

botao = ctk.CTkButton(app, text="Saudar", command=saudar)
botao.pack(pady=10)

label = ctk.CTkLabel(app, text="")
label.pack(pady=10)

app.mainloop()
