import customtkinter as ctk

def valor(v):
    label.configure(text=f"Valor: {int(v)}")

app = ctk.CTk()

slider = ctk.CTkSlider(app, from_=0, to=100, command=valor)
slider.pack(pady=20)

label = ctk.CTkLabel(app, text="Valor: 0")
label.pack()

app.mainloop()
