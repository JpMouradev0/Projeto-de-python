import customtkinter as ctk

def verificar():
    print(checkbox.get())

app = ctk.CTk()
app.geometry("250x150")
app.title("Checkbox")

checkbox = ctk.CTkCheckBox(app, text="Aceito os termos")
checkbox.pack(pady=20)

botao = ctk.CTkButton(app, text="Verificar", command=verificar)
botao.pack()

app.mainloop()
