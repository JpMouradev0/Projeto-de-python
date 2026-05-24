import customtkinter as ctk

def clique():
    print("Botão clicado!")

app = ctk.CTk()

botao = ctk.CTkButton(app, text="Clique aqui", command=clique)
botao.pack(pady=20)

app.mainloop()
