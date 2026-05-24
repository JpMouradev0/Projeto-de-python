import customtkinter as ctk

def calcular():
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        resultado.configure(text=f"Resultado: {n1 + n2}")
    except ValueError:
        resultado.configure(text="Erro!")

app = ctk.CTk()
app.geometry("300x150")
app.title("Calculadora")

entry1 = ctk.CTkEntry(app, placeholder_text="Número 1")
entry1.pack(pady=2.5)

entry2 = ctk.CTkEntry(app, placeholder_text="Número 2")
entry2.pack(pady=2.5)

botao = ctk.CTkButton(app, text="Somar", command=calcular)
botao.pack(pady=5)

resultado = ctk.CTkLabel(app, text="Resultado :")
resultado.pack()

app.mainloop()
