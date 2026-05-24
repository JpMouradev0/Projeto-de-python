import customtkinter as ctk

app = ctk.CTk()

frame = ctk.CTkFrame(app)
frame.pack(pady=20, padx=20)

label = ctk.CTkLabel(frame, text="Dentro do Frame")
label.pack()

app.mainloop()
